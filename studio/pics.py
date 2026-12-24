"""ช่องห้องเล็กเป๊ะ: ฉากจากรูปหน้าสินค้า (shot='r_pic') ใช้รูปจริงของร้านตามเดิม ไม่วาดหรือแต่งสินค้าเพิ่ม
scene: img = เลขรูป (1..)  lay = hero|zoom|pair|list|buy  img2 = รูปที่สองของ pair  at = [x,y] จุดที่ซูม 0..1  list = ข้อความสั้น 1-3 ข้อ  card/price/cta = ป้าย"""
import glob,math,os
import numpy as np,cv2
import motion as M,fish
from motion import put,T,ease,D
PAL=[('#d6ece4','#bfe0d5','#0d4a43'),('#ffe680','#ffdb52','#4a3500'),('#ffd9c7','#ffc7ad','#5a2410')]
class Im:                                                   # ชิ้นภาพแบบเดียวกับ M.Sp แต่มาจากรูปถ่าย
    def __init__(s,im,x,y): s.im=im;s.x=int(x);s.y=int(y)
def load(n):
    d=os.environ.get('FOOT_DIR','');L=sorted(glob.glob(os.path.join(glob.escape(d),'p[0-9]*.jpg')),key=lambda f:int(''.join(c for c in os.path.basename(f) if c.isdigit()) or 0)) if d else []
    if not L:
        import real;L=[f for f in real.files(d) if f.lower().endswith(real.IMG)]
    if not L: raise RuntimeError('ยังไม่มีรูปของสินค้านี้')
    p=next((f for f in L if os.path.basename(f)==f'p{n}.jpg'),L[(int(n)-1)%len(L)])
    from PIL import Image,ImageOps
    a=np.asarray(ImageOps.exif_transpose(Image.open(p)).convert('RGB'))[...,::-1].copy()
    for _ in range(2):                                      # ตัดขอบสีเดียวที่กินที่ออกข้างละไม่เกิน 12%
        h,w=a.shape[:2];q=a.astype(np.int16);fl=lambda s:np.ptp(s.reshape(-1,3),axis=0).max()<10;t=b=l=r=0
        while t<h*.12 and fl(q[t:t+1]): t+=1
        while b<h*.12 and fl(q[h-1-b:h-b]): b+=1
        while l<w*.12 and fl(q[:,l:l+1]): l+=1
        while r<w*.12 and fl(q[:,w-1-r:w-r]): r+=1
        m=min(t,b),min(l,r);a=a[m[0]:h-m[0],m[1]:w-m[1]]
    return a
def card(a,cx,cy,bw,bh,bd=14,rad=34):
    """รูปในกรอบขาว มุมมน มีเงา ไม่ครอบตัด ไม่ยืด"""
    h,w=a.shape[:2];k=min(bw/w,bh/h);w,h=max(2,round(w*k)),max(2,round(h*k));p=60;W,H=w+2*bd+2*p,h+2*bd+2*p
    b=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    def rr(x0,y0,x1,y1,r):
        m=np.zeros((H,W),np.uint8);cv2.rectangle(m,(x0+r,y0),(x1-r,y1),255,-1);cv2.rectangle(m,(x0,y0+r),(x1,y1-r),255,-1)
        for c in((x0+r,y0+r),(x1-r,y0+r),(x0+r,y1-r),(x1-r,y1-r)): cv2.circle(m,c,r,255,-1,cv2.LINE_AA)
        return m
    out=rr(p,p,W-p-1,H-p-1,rad);inn=rr(p+bd,p+bd,W-p-bd-1,H-p-bd-1,max(4,rad-bd));sh=cv2.GaussianBlur(np.roll(out,16,0),(0,0),18)
    col=np.full((H,W,3),255,np.uint8);col[p+bd:p+bd+h,p+bd:p+bd+w]=b;i=inn[...,None]/255.;fr=col*i+255*(1-i);o=out[...,None]/255.;al=np.maximum(out,(sh*.34)).astype(np.uint8)
    return Im(np.dstack([(fr*o).astype(np.uint8),al]),cx-W/2,cy-H/2)
def s_pic(w,sc,dur):
    W,H=D(w);lay=sc.get('lay','hero');n=int(sc.get('img',1) or 1);A=load(n);ca,cb,ink=PAL[(int(sc.get('pal',0) or 0))%3];O=[]
    import real;pill=real.pill
    def add(k,x,y,z,bg,fg,at,bob=0):
        if sc.get(k): O.append((pill(sc[k],W,H,x,y,z,bg,fg),x,y,at,bob))
    if lay=='zoom':                                          # เต็มจอ ค่อยๆ เข้าใกล้จุดที่พูดถึง
        at=sc.get('at') or [.5,.5];fx,fy=[min(1,max(0,float(v))) for v in at];h,q=A.shape[:2];k=max(W/q,H/h)*1.02
        full=min(W/q,H/h);k=min(k,full*2.1);im=cv2.resize(A,(round(q*k),round(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);ih,iw=im.shape[:2]
        g=cv2.resize(A,(W//8,H//8));bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g,(0,0),9),(W,H)),alpha=.62)
        add('card',W/2,150 if w else 330,62 if w else 66,'#0d4a43','#ffffff',.1);add('price',W*(.84 if w else .5),330 if w else 560,104 if w else 124,'#ff5a2c','#ffffff',.35);add('cta',W/2,860 if w else 1290,54 if w else 58,'#ffe11a','#10131c',.5,7)
        def draw(F,t,talk):
            u=ease(min(1,t/dur));z=1.+.22*u;px,py=fx*iw,fy*ih
            def off(L,S,p,c):                                # เลื่อนให้จุดสนใจเข้ากลางจอ แต่ไม่ให้เห็นขอบรูป
                o=c-p*z if L*z>S else (S-L*z)/2;return min(0,max(S-L*z,o)) if L*z>S else o
            s0=off(iw,W,iw/2+(px-iw/2)*u,W/2);s1=off(ih,H,ih/2+(py-ih/2)*u,H*.42)
            F[:]=bg;cv2.warpAffine(im,np.array([[z,0,s0],[0,z,s1]],np.float32),(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_TRANSPARENT);tags(F,t)
    else:
        dots=''.join(f'<circle cx="{x}" cy="{y}" r="9"/>' for x in range(40,W+200,120) for y in range(40+(x//120%2)*60,H+200,120))
        bk=fish.S_(f'<rect width="{W}" height="{H}" fill="{ca}"/><path d="M0 {H*.62} L{W} {H*.44} V{H} H0Z" fill="{cb}"/>',W,H);dt=fish.S_(f'<g fill="{cb}" opacity=".75">{dots}</g>',W+240,H+240)
        L=[str(x)[:34] for x in (sc.get('list') or [])][:3] if lay=='list' else [];C=[]
        if lay=='pair':
            B=load(int(sc.get('img2',n+1) or n+1))
            C=[(card(A,W*.27,440,800,640),W*.27,440,-1,-3),(card(B,W*.73,440,800,640),W*.73,440,1,3)] if w else [(card(A,W*.44,610,760,560),W*.44,610,-1,-3),(card(B,W*.56,1080,760,560),W*.56,1080,1,3)]
        else:
            cx,cy,bw,bh=(W*.32,460,980,740) if w and L else (W/2,505,1240,690) if w else (W/2,660,900,640) if L else (W/2,840,940,860);C=[(card(A,cx,cy,bw,bh),cx,cy,0,-1.5)]
        if lay=='pair' or not L:
            add('card',W/2,110 if w else 300,58 if w else 64,'#0d4a43','#ffffff',.1)
        else: add('card',W*.76 if w else W/2,200 if w else 290,54 if w else 62,'#0d4a43','#ffffff',.1)
        add('price',W*(.85 if w else .72),700 if w else 1210,100 if w else 118,'#ff5a2c','#ffffff',.4);add('cta',W/2,900 if w else 1345,54 if w else 58,'#ffe11a','#10131c',.6,7)
        R=[]
        for i,x in enumerate(L):
            from html import escape
            from cover import tw
            z=54;bw_=tw(x,z)+150;mx=(W*.36 if w else W-150);z*=min(1,mx*1.0/bw_) if bw_>mx else 1;bw_=tw(x,z)+150;x0=W*.60 if w else (W-bw_)/2;y0=(330 if w else 1040)+i*(130 if w else 112)
            R.append((fish.S_(f'<rect x="{x0:.0f}" y="{y0}" width="{bw_:.0f}" height="96" rx="48" fill="#fff" stroke="{ink}" stroke-width="5"/><circle cx="{x0+50:.0f}" cy="{y0+48}" r="29" fill="#12a07f"/><path d="M{x0+36:.0f} {y0+49} l10 11 l19 -22" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/><text x="{x0+96:.0f}" y="{y0+66}" font-size="{z:.0f}" font-family="Kanit" font-weight="700" fill="{ink}">{escape(x)}</text>',W,H),x0+bw_/2,y0+48,.35+i*min(.9,dur*.22)))
        def draw(F,t,talk):
            put(F,bk);put(F,dt,T(0,0,-(t*14)%120-120,-(t*7)%120-120))
            for j,(c,x,y,sd,rot) in enumerate(C):
                u=min(1,max(0,(t-j*.18)/.5));e=1-(1-u)**3;fl=math.sin(t*1.25+j*2);put(F,c,T(x,y,sd*(1-e)*W*.8,(0 if sd else (1-e)*H*.25)+9*fl,rot*(1.+.35*fl)+sd*(1-e)*14,(.86+.14*e)*(1+.035*ease(t/dur))),min(1,u*2.5))
            for sp,x,y,a in R:
                u=min(1,max(0,(t-a)/.3))
                if u: put(F,sp,T(x,y,(1-ease(u))*60,0,0,.85+.15*ease(u)+.05*math.sin(math.pi*u)),ease(u*1.6))
            tags(F,t)
    def tags(F,t):
        for sp,x,y,a,bob in O:
            u=min(1,max(0,(t-a)/.28))
            if u: put(F,sp,T(x,y,0,bob*math.sin(t*6),0,.7+.3*ease(u)+.1*math.sin(math.pi*u)),ease(u*1.5))
    draw.push=.012;return draw
SHOTS={'r_pic':s_pic}
