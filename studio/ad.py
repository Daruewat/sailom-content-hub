"""ช่องห้องเล็กเป๊ะ: คลิปสินค้าแบบภาพจริงเต็มจอ (shot='r_ad') ใช้รูปของร้านล้วน ตัดสลับเร็ว กล้องเหมือนถือถ่าย
scene: cuts = [{'img':เลขรูป,'box':[x0,y0,x1,y1] กรอบที่ใช้ 0..1,'at':[x,y] จุดเด่น,'move':in|out|left|right|up}] 1-3 ช็อตต่อฉาก
big = ตัวหนังสือใหญ่ 1-2 บรรทัด  key = คำในซับที่ทำสีเหลือง  list = ข้อสั้น 2-3 ข้อ  circle = วงชี้จุดเด่นของช็อตสุดท้าย  cta = ปุ่มท้ายคลิป"""
import math
from html import escape
import numpy as np,cv2
import motion as M,fish
from motion import put,T,ease,D
def grade(a):
    """คมขึ้นเล็กน้อย คอนทราสต์ขึ้นนิดเดียว สีสินค้าไม่เพี้ยน"""
    b=cv2.GaussianBlur(a,(0,0),2.2);a=cv2.addWeighted(a,1.55,b,-.55,0);return cv2.convertScaleAbs(a,alpha=1.05,beta=-4)
class Cut:
    def __init__(s,W,H,w,c,dur,i):
        import pics
        a=pics.load(int(c.get('img',1) or 1));h,q=a.shape[:2];x0,y0,x1,y1=[min(1,max(0,float(v))) for v in (c.get('box') or [.045,.045,.955,.955])]
        if x1-x0<.2 or y1-y0<.2: x0,y0,x1,y1=.045,.045,.955,.955
        a=a[int(y0*h):int(y1*h),int(x0*q):int(x1*q)];h,q=a.shape[:2];at=c.get('at') or [.5,.5]
        fx,fy=min(.92,max(.08,(float(at[0])-x0)/(x1-x0))),min(.92,max(.08,(float(at[1])-y0)/(y1-y0)))
        full,fit=max(W/q,H/h),min(W/q,H/h);k=min(full,fit*(1.04 if c.get('whole') else min(1.5 if w else 1.62,1.62*(h/q)**.45 if not w else 1.5)*(1.28 if c.get('tight') else 1)));s.W,s.H,s.dur,s.i=W,H,dur,i;s.mv=c.get('move') or('in','left','out','right')[i%4]
        s.im=grade(cv2.resize(a,(round(q*k),round(h*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_LANCZOS4));ih,iw=s.im.shape[:2]
        g=cv2.resize(a,(W//8,H//8));s.bg=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g,(0,0),11),(W,H)),alpha=.55)
        m=np.full((ih,iw),255,np.uint8);f=int(min(ih,iw)*.09)
        r=np.minimum(1,np.arange(f)/f);r=(r*r*(3-2*r))
        if ih<H*1.03: m[:f]=(m[:f]*r[:,None]).astype(np.uint8);m[-f:]=(m[-f:]*r[::-1][:,None]).astype(np.uint8)
        if iw<W*1.03: m[:,:f]=(m[:,:f]*r).astype(np.uint8);m[:,-f:]=(m[:,-f:]*r[::-1]).astype(np.uint8)
        s.m=m if m.min()<255 else None;s.fx,s.fy=fx*iw,fy*ih;s.cy=H*(.5 if w else .47 if c.get('whole') else .43);s.last=(1,0,0);s.whole=bool(c.get('whole'))
    def at(s,t):
        """zoom กับตำแหน่ง ณ เวลา t ของช็อต: กระแทกเข้าตอนเปิดช็อต แล้วไหลช้าๆ มือสั่นนิดๆ"""
        u=min(1,t/max(.4,s.dur));p=.13*math.exp(-t*9);z={'in':1.03+.15*u,'out':1.18-.13*u}.get(s.mv,1.10)+p;ih,iw=s.im.shape[:2];S=s.i*2.7
        if s.whole: z=.94+.05*u;return z,(s.W-iw*z)/2,s.cy-ih*z/2       # รูปบอกขนาด ต้องเห็นตัวเลขครบ
        jx=(math.sin(t*2.1+S)+.6*math.sin(t*4.7+S*2))*5;jy=(math.sin(t*1.7+S*1.3)+.6*math.sin(t*5.3+S))*5;w={'in':.75,'out':.6}.get(s.mv,.45)
        dx={'left':-1,'right':1}.get(s.mv,0)*(u-.5)*s.W*.10;dy=(-(u-.5)*s.H*.07 if s.mv=='up' else 0)
        def pos(L,S_,f,c,d):
            if L*z<=S_: return c-L*z/2+d*.3 if S_==s.H else (S_-L*z)/2+d*.3
            o=S_/2 if S_==s.W else c;v=o-(L/2+(f-L/2)*w)*z+d;return min(0,max(S_-L*z,v))
        return z,pos(iw,s.W,s.fx,s.W/2,dx+jx),pos(ih,s.H,s.fy,s.cy,dy+jy)
    def draw(s,F,t,sx=0):
        z,x,y=s.last=s.at(t);x+=sx;A=np.array([[z,0,x],[0,z,y]],np.float32);W,H=s.W,s.H
        if s.m is None and not sx: cv2.warpAffine(s.im,A,(W,H),dst=F,flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return
        F[:]=s.bg;g=cv2.warpAffine(s.im,A,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if s.m is None: F[:]=g;return
        m=cv2.warpAffine(s.m,A,(W,H),flags=cv2.INTER_LINEAR);m=cv2.merge([m,m,m]);F[:]=cv2.add(cv2.multiply(g,m,scale=1/255.),cv2.multiply(F,cv2.bitwise_not(m),scale=1/255.))
    def spot(s): z,x,y=s.last;return s.fx*z+x,s.fy*z+y
def words(L,W,H,cx,y,z,cols,k=.2):
    """ตัวหนังสือหนา ขอบดำ มีเงา คืนชิ้นละบรรทัด"""
    from cover import tw
    o=[]
    for i,t in enumerate(L):
        q=min(z,W*.90/max(.1,tw(t,1)));c=cols[min(i,len(cols)-1)];y+=q*(1.12 if i else 0);a=f'x="{cx:.0f}" text-anchor="middle" font-size="{q:.0f}" font-family="Kanit" font-weight="900" stroke-linejoin="round"';t=escape(t)
        o.append((fish.S_(f'<text {a} y="{y+q*.07:.0f}" fill="#000" stroke="#000" stroke-width="{q*k:.0f}" opacity=".45">{t}</text><text {a} y="{y:.0f}" fill="#000" stroke="#000" stroke-width="{q*k:.0f}">{t}</text><text {a} y="{y:.0f}" fill="{c}">{t}</text>',W,H),y-q*.35))
    return o
def sub(lines,key,w):
    """ซับของคลิปสินค้า: ใหญ่ อ่านทัน คำสำคัญสีเหลือง อยู่เหนือแถบปุ่มของแอป"""
    from cover import tw
    W,H=D(w);z=min(66 if w else 74,min((W*.90)/max(.1,tw(l,1)) for l in lines));by=(985 if w else 1400);n=len(lines);o=''
    for i,l in enumerate(lines):
        y=by-(n-1-i)*z*1.28;a=f'y="{y:.0f}" font-size="{z:.0f}" font-family="Kanit" font-weight="900" stroke-linejoin="round"';x=W/2-tw(l,z)/2;j=l.find(key) if key else -1
        P=[(l,'#fff')] if j<0 else [(l[:j],'#fff'),(key,'#ffe11a'),(l[j+len(key):],'#fff')];span=''.join(f'<tspan fill="{c}">{escape(p)}</tspan>' for p,c in P if p)
        o+=f'<text {a} x="{W/2}" text-anchor="middle" fill="#000" stroke="#000" stroke-width="{z*.21:.0f}" xml:space="preserve">{escape(l)}</text><text {a} x="{W/2}" text-anchor="middle" xml:space="preserve">{span}</text>'
    return M.Sp(o,W,H)
def s_ad(w,sc,dur):
    W,H=D(w);C=[c for c in (sc.get('cuts') or [{}]) if isinstance(c,dict)][:3] or [{}];n=len(C)
    if n==1 and dur>2.3 and not C[0].get('whole'): C=[C[0],{**C[0],'tight':1,'move':'out' if C[0].get('move')=='in' else 'in'}];n=2     # ไม่ให้ภาพค้างนาน
    if dur<1.15*n: n=max(1,int(dur/1.1));C=C[:n]
    seg=dur/n;K=[Cut(W,H,w,c,seg,i+int(sc.get('n',0) or 0)) for i,c in enumerate(C)];sh=fish.S_(f'<defs><linearGradient id="a" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="{.5 if sc.get("big") else .15}"/><stop offset=".3" stop-color="#000" stop-opacity="0"/><stop offset=".62" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#a)"/>',W,H)
    B=words([str(x)[:26] for x in sc.get('big') or []][:2],W,H,W/2,210 if w else 330,118 if w else 138,['#ffffff','#ffe11a']);R=[]
    L=[str(x)[:30] for x in sc.get('list') or []][:3]
    if L:
        from cover import tw
        z=56 if w else 56;z=min([z]+[(W*(.42 if w else .80)-110)/max(.1,tw(x,1)) for x in L])
        for i,x in enumerate(L):
            b=tw(x,z)+z*2.1;x0=70 if w else 60;y0=(300 if w else 170)+i*z*1.85
            R.append((fish.S_(f'<rect x="{x0}" y="{y0:.0f}" width="{b:.0f}" height="{z*1.6:.0f}" rx="{z*.34:.0f}" fill="#fff" stroke="#111" stroke-width="5"/><circle cx="{x0+z*.82:.0f}" cy="{y0+z*.8:.0f}" r="{z*.48:.0f}" fill="#0fa968"/><path d="M{x0+z*.58:.0f} {y0+z*.82:.0f} l{z*.18:.0f} {z*.2:.0f} l{z*.34:.0f} -{z*.4:.0f}" fill="none" stroke="#fff" stroke-width="{z*.15:.0f}" stroke-linecap="round" stroke-linejoin="round"/><text x="{x0+z*1.5:.0f}" y="{y0+z*1.14:.0f}" font-size="{z:.0f}" font-family="Kanit" font-weight="700" fill="#111">{escape(x)}</text>',W,H),x0,y0+z*.8,.12+i*min(.75,dur*.24)))
    ct=None
    if sc.get('cta'):
        import real;ct=real.pill(sc['cta'],W,H,W/2,(200 if w else 430),76 if w else 88,'#ee4d2d','#ffffff')
    def draw(F,t,talk):
        i=min(n-1,int(t/seg));c=K[i];u=t-i*seg;c.draw(F,u)
        if u<.17 and (i or sc.get('n')):                                          # ปาดเร็วเข้าช็อตใหม่
            q=1-u/.17;b=int(150*q)|1;F[:]=cv2.blur(F,(b,1)) if (i+int(sc.get('n',0) or 0))%2 else cv2.blur(F,(1,b))
        put(F,sh)
        if sc.get('circle') and i==n-1 and u>.35:
            x,y=c.spot();p=ease((u-.35)/.45);r=(W*.17 if w else W*.27);pts=np.array([[x+r*(1+.02*k/36)*math.cos(math.radians(-110+k*10.6)),y+r*.80*(1+.02*k/36)*math.sin(math.radians(-110+k*10.6))] for k in range(max(2,int(37*p)))]);pts=[np.round(pts*16).astype(np.int32)]
            cv2.polylines(F,pts,False,(20,20,20),24,cv2.LINE_AA,4);cv2.polylines(F,pts,False,(40,60,255),14,cv2.LINE_AA,4)
        for j,(sp,y) in enumerate(B):
            v=min(1,max(0,(t+(.22 if not sc.get('n') else 0)-j*.16)/.2));
            if v: put(F,sp,T(W/2,y,0,0,(-1.5 if j%2==0 else 1)*(1-v),1.35-.35*ease(v)+.012*math.sin(t*3+j)),ease(v*1.8))
        for sp,x,y,a in R:
            v=min(1,max(0,(t-a)/.22))
            if v: put(F,sp,T(x,y,-(1-ease(v))*160),ease(v*1.6))
        if ct is not None: v=min(1,max(0,(t-.15)/.25));v and put(F,ct,T(W/2,(180 if w else 405),0,0,0,.6+.4*ease(v)+.035*math.sin(t*7)),ease(v*1.6))
    draw.push=0;return draw
SHOTS={'r_ad':s_ad}
