"""ทำให้ฉากมีชีวิต: แยกตัวละครและฉากเป็นชิ้น แล้วขยับทีละชิ้นทุกเฟรม (24 fps)
กะพริบตา กลอกตา หายใจ หัวโยก ผมไหว ขยับปากตามเสียงเฉพาะประโยคที่ตัวละครพูด รถวิ่ง ล้อหมุน ถนนไหล หมอกลอย เทียนวูบ
ค่าเพิ่มใน scene: say={"who":"hero|lady|boy|jae","text":"คำพูด"} driver,passenger ให้บอย/แพรอยู่ในรถ  go="leave" รถออกตัวหนี
stall รถค่อยๆ ดับ  dies ไฟดับกลางฉาก  starts ไฟติดกลางฉาก  appear ผีค่อยๆ ปรากฏ  focus="garland" กล้องเข้าหาพวงมาลัย"""
import math,os,random,subprocess,sys
import numpy as np
try: import cv2
except ImportError:                      # เครื่องที่ติดตั้งไว้ก่อนมีระบบขยับ
    _r=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));_u=os.path.join(_r,'tools','uv.exe')        # ชุดบนคอมสร้างด้วย uv ไม่มี pip ข้างใน
    subprocess.run([_u,'pip','install','-q','--no-deps','--python',sys.executable,'opencv-python-headless'] if os.path.exists(_u) else [sys.executable,'-m','pip','install','-q','--no-deps','opencv-python-headless'],check=True,env={**os.environ,'UV_LINK_MODE':'copy','UV_CACHE_DIR':os.path.join(_r,'tools','cache')});import cv2
import cine as C,thai,people
from cine import D,L_,GM,HM,FAR,MID,NEAR,OL,F
from thai import yang,bamboo,banana,tan,grass,guide,kmstone,pole,shrine,bigtree
FPS=24;TAU=2*math.pi
DEF=None
def raster(inner,W,H):
    import resvg_py
    global DEF
    if DEF is None: DEF=C.DEFS+C._old()
    b=bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEF}{inner}</svg>',skip_system_fonts=True,font_dirs=[C_FONT],font_family='Kanit'))
    a=cv2.imdecode(np.frombuffer(b,np.uint8),cv2.IMREAD_UNCHANGED);return a
C_FONT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'fonts')
class Sp:
    """ชิ้นภาพ พร้อมช่องใส (คูณ alpha ไว้แล้ว ขอบไม่ดำตอนหมุน)"""
    def __init__(s,inner,W,H,ox=0,oy=0):
        a=raster(f'<g transform="translate({-ox},{-oy})">{inner}</g>',W,H);al=a[...,3]
        ys=np.flatnonzero(al.max(1));xs=np.flatnonzero(al.max(0))
        if not len(ys): s.im=None;return
        y0,y1,x0,x1=max(0,ys[0]-1),min(H,ys[-1]+2),max(0,xs[0]-1),min(W,xs[-1]+2);a=a[y0:y1,x0:x1];al=a[...,3:4]
        s.solid=bool((al==255).all());s.im=a if s.solid else np.dstack([(a[...,:3].astype(np.uint16)*al//255).astype(np.uint8),al]);s.x,s.y=x0+ox,y0+oy
def blend(F_,p,x,y,op=1.):
    h,w=p.shape[:2];H,W=F_.shape[:2];x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x0>=x1 or y0>=y1 or op<=.004: return
    q=p[y0-y:y1-y,x0-x:x1-x]
    if op<.996: q=cv2.convertScaleAbs(q,alpha=op)
    d=F_[y0:y1,x0:x1];a=cv2.cvtColor(255-q[...,3],cv2.COLOR_GRAY2BGR);F_[y0:y1,x0:x1]=cv2.add(cv2.multiply(d,a,scale=1/255.),q[...,:3])
def put(F_,sp,M=None,op=1.):
    """M = เมทริกซ์ 2x3 บนพิกัดจอ; None = วางตรงที่เดิม"""
    if sp is None or sp.im is None or op<=.004: return
    if M is None: return blend(F_,sp.im,sp.x,sp.y,op)
    h,w=sp.im.shape[:2];c=np.array([[sp.x,sp.y,1],[sp.x+w,sp.y,1],[sp.x,sp.y+h,1],[sp.x+w,sp.y+h,1]],float)@M.T;H,W=F_.shape[:2]
    x0,y0=np.maximum(np.floor(c.min(0)).astype(int)-1,0);x1,y1=np.minimum(np.ceil(c.max(0)).astype(int)+2,(W,H))
    if x0>=x1 or y0>=y1: return
    A=M.copy();A[:,2]+=A[:,:2]@(sp.x,sp.y)-(x0,y0);blend(F_,cv2.warpAffine(sp.im,A,(int(x1-x0),int(y1-y0)),flags=cv2.INTER_LINEAR),int(x0),int(y0),op)
def T(px,py,dx=0,dy=0,rot=0,sx=1,sy=None,sh=0):
    """หมุน(องศา)/ย่อ/เฉือน รอบจุด px,py แล้วเลื่อน"""
    sy=sx if sy is None else sy;a=math.radians(rot);c,s=math.cos(a),math.sin(a);A=np.array([[c*sx,-s*sy+sh],[s*sx,c*sy]]);return np.column_stack([A,np.array([px+dx,py+dy])-A@(px,py)])
def mul(A,B): return np.column_stack([A[:,:2]@B[:,:2],A[:,:2]@B[:,2]+A[:,2]])
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def flick(t,d):
    """ไฟค่อยๆ อ่อนแล้ววูบ ไม่เกิน 3 ครั้งต่อวินาที และเปลี่ยนนุ่มๆ (ปลอดภัยกับคนไวต่อแสงกระพริบ)"""
    u=min(1,max(0,t/d));return max(0,min(1,(1-u)+.28*math.sin(t*TAU*2.2)*(1-u)))
def wob(t,seed,f=1.): return (math.sin(t*TAU*.23*f+seed)+.6*math.sin(t*TAU*.41*f+seed*2.3)+.35*math.sin(t*TAU*.71*f+seed*4.1))/1.6

class Who:
    """ตัวละครหนึ่งตัวที่ขยับเองได้ พิกัด x,y = กลางหน้า"""
    def __init__(s,kind,x,y,k,W,H,mood,full=False,who='hero',pose='',look=0,seed=1,sway=1.,shake=0.):
        P=people.GHOSTS.get(who,people.ghost_parts)(mood,4,full) if kind=='ghost' else people.man_parts(mood,who,pose,full,look)
        s.P={q:Sp(f'<g transform="translate({x:.1f},{y:.1f}) scale({k})">{v}</g>',W,H) for q,v in P.items() if v}
        s.kind,s.x,s.y,s.k,s.mood,s.sway,s.shake,s.seed=kind,x,y,k,mood,sway,shake,seed;r=random.Random(seed*7+len(mood));s.bl=[];t=r.uniform(.5,1.6)
        while t<40: s.bl.append(t);t+=r.uniform(2.1,4.4)*(1.25 if mood in('shock','grin') else 1);  # คนตกใจกะพริบตาน้อย
        s.look=[];t=0
        while t<40: s.look.append((t,r.choice((-1,0,0,1,1 if look>0 else -1))*r.uniform(.5,1),r.uniform(-.5,.4)));t+=r.uniform(.9,2.1)
    def gaze(s,t):
        i=max(j for j,q in enumerate(s.look) if q[0]<=t);a=s.look[i];b=s.look[i-1] if i else a;u=ease((t-a[0])/.09);return b[1]+(a[1]-b[1])*u,b[2]+(a[2]-b[2])*u
    def draw(s,F_,t,talk=0.,M0=None,op=1.,bow=0.):
        """bow 0..1 = ก้มหน้า"""
        k=s.k;x,y=s.x,s.y;S=s.seed;fr=math.sin(t*TAU*13)*s.shake;br=math.sin(t*TAU/3.3+S)
        I=T(0,0) if M0 is None else M0;g=s.kind=='ghost'
        B=mul(I,T(x,y+640*k,fr*.6,0,wob(t,S)*.35*s.sway,1,1+.0055*br))                                  # ลำตัวหายใจ
        hd=mul(B,T(x,y+175*k,wob(t,S+1)*2.2*k*s.sway+fr,-2.6*br*k,wob(t,S+2)*(1.9 if g else 1.5)*s.sway+talk*.5*math.sin(t*9)))   # หัวหมุนรอบคอ
        lag=wob(t-.28,S+2)*(1.9 if g else 1.5)*s.sway
        if bow: hd=mul(hd,T(x,y+175*k,0,30*k*bow,0,1,1-.10*bow))
        fc=mul(hd,T(x,y,0,26*k*bow)) if bow else hd
        def p(n,M,o=1.): put(F_,s.P.get(n),M,o*op)
        if g: p('back',mul(hd,T(x,y-230*k,0,0,0,1,1,.018*wob(t-.2,S+3)*s.sway)))
        p('legs',I);p('arms',mul(B,T(x,y+400*k,0,0,wob(t-.1,S+4)*.35)));p('body',B)
        p('pray',mul(B,T(x,y+520*k,0,-1.5*br*k,wob(t,S+5,2)*.5)));p('head',hd);p('face',hd)
        cl=bow>.45 or any(0<=t-b<.14 for b in s.bl)
        if cl: p('lids',fc)
        else:
            p('eyes',fc);gx,gy=s.gaze(t);A=9 if s.mood=='shock' else 7;p('pupils',mul(hd,T(x,y,gx*A*k+fr*.8,gy*A*.7*k)));p('upper',hd)
        m='mouth2' if talk>.52 else 'mouth1' if talk>.16 else 'mouth0';p(m,fc)
        if 'sweat' in s.P: u=(t*.42+S*.31)%1;p('sweat',mul(hd,T(x,y,0,u*26*k)),1-ease((u-.72)/.28))
        p('hair',hd);p('brows',mul(hd,T(x,y,0,(-5*talk-2*abs(wob(t,S+6,1.6)))*k)))
        if g: p('front',mul(hd,T(x,y-230*k,0,0,0,1,1,.024*wob(t-.3,S+3)*s.sway)))

def poly(F_,pts,col,a=1.):
    q=np.round(np.array(pts)*16).astype(np.int32)
    if a>=.99: cv2.fillPoly(F_,[q],col,cv2.LINE_AA,4);return
    x0,y0=np.floor(np.min(pts,0)).astype(int)-1;x1,y1=np.ceil(np.max(pts,0)).astype(int)+2;H,W=F_.shape[:2];x0,y0=max(0,x0),max(0,y0);x1,y1=min(W,x1),min(H,y1)
    if x0>=x1 or y0>=y1: return
    r=F_[y0:y1,x0:x1];c=r.copy();cv2.fillPoly(c,[q-np.array([x0,y0])*16],col,cv2.LINE_AA,4);cv2.addWeighted(c,a,r,1-a,0,r)
def tint(F_,op,col=(28,16,2)):
    if op>.004: F_[:]=cv2.addWeighted(F_,1-op,np.full_like(F_,col),op,0)

class Forest:
    """ป่าสามชั้น เลื่อนคนละความเร็ว gap=(กลาง,ครึ่งกว้าง) เว้นช่องให้ถนน"""
    def __init__(s,W,H,hy,seed=3,moon=.78,gap=None,near=True,vx=(0,0),dur=6.,tall=None):
        r=random.Random(seed);tall=tall or min(hy,W*.62 if W>H else 640);s.vx=vx;s.m=[int(abs(v)*dur)+60 for v in vx]
        o=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'+''.join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,int(hy*.6))}" r="{r.choice([1.6,2.2,3])}" fill="#d9fbff" opacity="{r.uniform(.25,.8):.2f}"/>' for _ in range(int(W/20)))
        if moon: o+=f'<circle cx="{W*moon:.0f}" cy="{max(120,hy-tall*1.35):.0f}" r="190" fill="url(#moon)"/>'
        s.sky=Sp(o+f'<ellipse cx="{gap[0] if gap else W/2:.0f}" cy="{hy:.0f}" rx="{W*.62:.0f}" ry="{tall*.7:.0f}" fill="url(#teal)" opacity=".8"/>',W,H)
        def row(m,step,fn):
            o='';x=-60;i=0
            while x<W+m+60: o+=fn(x,i);x+=r.randint(*step);i+=1
            return Sp(o,W+m+160,H,-80)
        s.far=row(s.m[0],(58,115),lambda x,i:yang(x,hy+6,tall*r.uniform(.5,.74),FAR,r) if r.random()<.72 else tan(x,hy+6,tall*r.uniform(.42,.56),FAR))
        def mid(x,i):
            if gap and abs(x-gap[0])<gap[1]*.8: return ''
            return (yang(x,hy+14,tall*r.uniform(.78,1.02),MID,r),bamboo(x,hy+14,tall*.5,MID,r),banana(x,hy+14,tall*.34,MID,'#1b5266'))[i%3]
        s.mid=row(s.m[1],(120,200),mid)
        s.mist=Sp(''.join(f'<ellipse cx="{x}" cy="{hy-tall*q:.0f}" rx="{rx}" ry="{tall*.13:.0f}" fill="#5cc0d0" opacity=".17" filter="url(#b22)"/>' for x,q,rx in((W*.1,.2,W*.34),(W*.55,.32,W*.4),(W*1.05,.18,W*.36),(W*1.5,.27,W*.36))),int(W*2),H,-int(W*.25))
        o=''
        if near:
            for sd in(0,1):
                for q in range(2): x=(W*(.01+q*.09)) if not sd else W*(.99-q*.09);w_=(30-q*9);o+=f'<path d="M{x-w_:.0f} {H} L{x-w_*.5:.0f} 0 L{x+w_*.5:.0f} 0 L{x+w_:.0f} {H}Z" fill="{NEAR}"/>'
                for q in range(3): x=0 if not sd else W;s_=1 if not sd else -1;y=hy*(.12+q*.2);o+=f'<path d="M{x} {y+70:.0f} q{s_*110} -10 {s_*W*.13:.0f} -90 M{x+s_*W*.07:.0f} {y+30:.0f} q{s_*30} 20 {s_*80} 0" fill="none" stroke="{NEAR}" stroke-width="11" stroke-linecap="round"/>'
        s.near=Sp(o,W,H) if o else None;s.W,s.hy=W,hy
    def draw(s,F_,t,grow=0.,x0=0.):
        z=lambda k:T(s.W/2,s.hy,x0*k,0,0,1+grow*k)
        put(F_,s.sky);put(F_,s.far,mul(z(.35),T(0,0,-s.vx[0]*t)) if s.vx[0] or grow or x0 else None);put(F_,s.mist,T(0,0,-26*t-20));put(F_,s.mid,mul(z(1),T(0,0,-s.vx[1]*t)) if s.vx[1] or grow or x0 else None)
        put(F_,s.mist,T(0,0,14*t-s.W*.35,40),.7);put(F_,s.near,z(1.6) if grow else None)

class RoadAhead:
    """ถนนลู่เข้าจุดรวมสายตา เส้นกลาง เสา และพงข้างทางวิ่งเข้าหาคนดูตามความลึกจริง (z)"""
    def __init__(s,W,H,hy,cx,kl,kc,kr,light=True,posts=True):
        s.posts=posts;s.W,s.H,s.hy,s.cx,s.kl,s.kc,s.kr=W,H,hy,cx,kl,kc,kr;B=s.B=H-hy;X=lambda k,t:cx+k*t
        o=f'<rect y="{hy}" width="{W}" height="{B}" fill="url(#soil)"/><path d="M{X(-kl,0)-5:.0f} {hy} L{X(kr,0)+5:.0f} {hy} L{X(kr,B)+B*.1:.0f} {H} L{X(-kl,B)-B*.1:.0f} {H}Z" fill="#2a2420"/><path d="M{cx-3} {hy} L{cx+3} {hy} L{X(kr,B):.0f} {H} L{X(-kl,B):.0f} {H}Z" fill="url(#road)"/>'
        for k in(-kl+.07,kr-.07): o+=f'<path d="M{cx} {hy} L{X(k+.024,B):.0f} {H} L{X(k-.024,B):.0f} {H}Z" fill="#e8efe9" opacity=".7"/>'
        s.base=Sp(o,W,H);s.lit=Sp(f'<ellipse cx="{X((kc-kl)/2,B*.4):.0f}" cy="{hy+B*.36:.0f}" rx="{B*.85:.0f}" ry="{B*.4:.0f}" fill="url(#warm)" opacity=".55"/>',W,H) if light else None
        s.mist=Sp(f'<rect y="{hy-B*.1:.0f}" width="{W}" height="{B*.3:.0f}" fill="url(#mist)" opacity=".9"/>',W,H);r=random.Random(5)
        s.pole=Sp(pole(300,900,780,'#0a222e'),600,1000);s.guide=Sp(guide(100,300,2.2),200,400);s.bush=[Sp(banana(300,600,420,'#0b2f3b','#1d5d6f'),600,700),Sp(bamboo(300,600,440,'#08222d',r),600,700),Sp(grass(120,480,600,120,'#0b2f3b',r),600,700)]
    def draw(s,F_,dist,lit=1.):
        put(F_,s.base);put(F_,s.lit,None,lit);B,cx,hy=s.B,s.cx,s.hy;P,L=1.15,.42;ph=dist%P;z=s.B
        for i in range(26,-2,-1):                                                        # เส้นประเหลืองกลางถนน
            a,b=i*P-ph+.62,i*P-ph+L+.62
            if b<=.62: continue
            t1,t0=B/max(a,.6),B/b;f=min(1,.25+t0/60);e=.026;poly(F_,[(cx+(s.kc-e)*t0,hy+t0),(cx+(s.kc+e)*t0,hy+t0),(cx+(s.kc+e)*t1,hy+t1),(cx+(s.kc-e)*t1,hy+t1)],(46,198,255),f)
        it=[]
        for per,off,kind in((5.2,0,'p'),(2.6,1.3,'g'),(1.7,.4,'L'),(1.9,1.1,'R')):
            n0=int(dist/per)
            for i in range(n0,n0+int(20/per)+2):
                zz=i*per+off-dist
                if .5<zz<19 and (s.posts or kind!='g'): it.append((zz,kind,i))
        for zz,kind,i in sorted(it,reverse=True):                                         # ไกลไปใกล้
            t=B/zz;op=ease((19-zz)/5)
            def at(sp,ax,ay,x,sc): put(F_,sp,np.array([[sc,0,x-ax*sc],[0,sc,hy+t-ay*sc]],float),op)
            if kind=='p': at(s.pole,300,900,cx-s.kl*t-t*1.05-8,(t*5.2+30)/780)
            elif kind=='g': at(s.guide,100,300,cx-s.kl*t-t*.16,t/140/2.2)
            else:
                sd=-1 if kind=='L' else 1;k=s.kl if sd<0 else s.kr;at(s.bush[i%3],300,600,cx+sd*(k*t+t*(.75+.35*((i*7)%5)/5)),t/(330 if i%3<2 else 260))
        put(F_,s.mist)

def carparts(who='hero',mood='tired',lights=True,passenger=None):
    g=C.shade(thai.car_side(0,0,1,False,False,not lights));i=g.index('<circle cx="-158" cy="-28" r="46"');body=g[:i].replace('<g transform="translate(0,0) scale(1)">','')
    wheel=f'<circle r="46" fill="#0d0c16" stroke="{OL}" stroke-width="6"/><circle r="26" fill="#8f97ab"/><circle r="26" fill="none" stroke="#c9d2e2" stroke-width="3" opacity=".6"/>'+''.join(f'<path d="M0 0 L{23*math.cos(a*TAU/5):.1f} {23*math.sin(a*TAU/5):.1f}" stroke="#3d4352" stroke-width="7"/>' for a in range(5))+'<circle r="8" fill="#2a2e3a"/>'
    d='<clipPath id="cw"><path d="M4 -204 L4 -148 L144 -148 L90 -204Z"/></clipPath><g clip-path="url(#cw)">'+(people.ghost(104,-172,.15,passenger) if passenger else '')+people.man(36 if passenger else 48,-172,.16 if passenger else .17,1,mood,who)+'</g><path d="M4 -204 L4 -148 L144 -148 L90 -204Z" fill="url(#glass)" opacity=".22"/>'+('' if passenger else '<path d="M96 -170 L88 -148" stroke="#0c0d14" stroke-width="6" stroke-linecap="round"/>')
    return body,wheel,d
class Car:
    """รถมองด้านข้าง ตัวถังเด้ง ล้อหมุนตามระยะทางจริง"""
    def __init__(s,x,y,k,lights=True,driver=True,who='hero',mood='tired',passenger=None):
        s.x,s.y,s.k=x,y,k;b,w,d=carparts(who,mood,lights,passenger);pad=int(560*k);G=lambda q,h=340:Sp(f'<g transform="translate({pad},{int(300*k)}) scale({k})">{q}</g>',pad*2,int(h*k))
        s.pad,s.top=pad,int(300*k);s.body=G(b+(d if driver else ''));s.wheel=Sp(f'<g transform="translate({60*k:.1f},{60*k:.1f}) scale({k})">{w}</g>',int(120*k)+1,int(120*k)+1)
        s.beam=Sp(f'<path d="M{250*k:.0f} {196*k:.0f} L{1250*k:.0f} {60*k:.0f} L{1250*k:.0f} {350*k:.0f} L{250*k:.0f} {224*k:.0f}Z" fill="url(#beam)" filter="url(#b6)"/>'+C.glow(250*k,205*k,95*k,'warm'),int(1300*k),int(420*k)) if lights else None
        s.tail=Sp(C.glow(80*k,80*k,80*k),int(160*k),int(160*k)) if lights else None
    def draw(s,F_,t,x=None,dist=0.,bounce=1.):
        x=s.x if x is None else x;k=s.k;by=(math.sin(t*TAU*2.3)*1.3+math.sin(t*TAU*3.7+1)*.8)*k*bounce;rt=math.sin(t*TAU*1.15)*.22*bounce
        put(F_,s.beam,T(0,0,x,s.y-300*k+by),.93+.07*math.sin(t*31)) ;put(F_,s.tail,T(0,0,x-330*k,s.y-177*k+by))
        put(F_,s.body,T(s.pad,s.top,x-s.pad,s.y-s.top+by,rt))
        a=math.degrees(dist/(46*k))
        for cx in(-158,158): put(F_,s.wheel,T(60*k,60*k,x+cx*k-60*k,s.y-28*k-60*k,a))

class Side:
    """ถนนขนานหน้าจอ รถไปทางขวา vx=ความเร็วกล้องตามรถ (0=กล้องนิ่ง)"""
    def __init__(s,w,seed,moon,vx,dur,gap=None):
        s.W,s.H=W,H=D(w);s.rt,s.rb=rt,rb=(690,985) if w else (1160,1540);s.vx=vx;r=random.Random(seed);s.f=Forest(W,H,rt-26,seed,moon,gap,False,(vx*.03,vx*.09),dur,None)
        s.road=Sp(f'<rect y="{rt-16}" width="{W}" height="20" fill="#2a2420"/><rect y="{rt}" width="{W}" height="{rb-rt}" fill="url(#road)"/><rect y="{rt+12}" width="{W}" height="8" fill="#e8efe9" opacity=".6"/><rect y="{rb-26}" width="{W}" height="9" fill="#e8efe9" opacity=".6"/><rect y="{rb}" width="{W}" height="{H-rb}" fill="#050d12"/>',W,H)
        s.g1=Sp(grass(0,W,rt-12,40,'#0b2b34',r),W,H);s.mist=Sp(f'<rect y="{rt-130}" width="{W}" height="190" fill="url(#mist)" opacity=".9"/>',W,H);s.per=1500 if w else 1250
        s.pole=Sp(pole(200,rt-10,480 if w else 620,'#0a2532')+(kmstone(700,rt-4,1.05))+guide(1010,rt-4,1.3),1300,H)
        q=(banana(340,H+70,520,'#0a2a35','#164a5a')+banana(1060,H+90,440,'#0a2a35','#164a5a') if not w else '')+grass(0,1400,H+8,150 if not w else 60,'#04141a',r)+grass(0,1400,rb+44,34,'#071a20',r);s.g2=Sp(q,1500,H,-50);s.w=w
    def back(s,F_,t,dist):
        W=s.W;s.f.draw(F_,t);tile(F_,s.g1,W,dist);tile(F_,s.pole,s.per,dist*1.,W);put(F_,s.road);y=s.rt+(s.rb-s.rt)*.6
        for i in range(-1,W//270+2): x=i*270-(dist*1.12)%270;poly(F_,[(x,y),(x+130,y),(x+126,y+12),(x-4,y+12)],(46,198,255))
    def front(s,F_,dist): put(F_,s.mist);tile(F_,s.g2,1400,dist*1.35,s.W)
def tile(F_,sp,per,d,W=None):
    W=W or per;x=-(d%per)
    while x<W: put(F_,sp,T(0,0,x));x+=per
def swing(F_,sp,x,y,t,a=1.,M0=None):
    m=T(x,y,0,0,(3.2*math.sin(t*TAU*.62)+1.1*math.sin(t*TAU*1.03+1))*a);put(F_,sp,m if M0 is None else mul(M0,m))
def G(x,y,r,c='red',a=1): return C.glow(x,y,r,c,a)

# ---------- ฉาก: คืนฟังก์ชัน draw(F,t,talk) ----------
def s_drive(w,sc,dur):
    W,H=D(w);hy=470 if w else 860;k=1.5 if w else .95;cx=W/2;B=H-hy;f=Forest(W,H,hy,3,.74,(cx,190));rd=RoadAhead(W,H,hy,cx,k,0,k);y=930 if w else 1375;t0=y-hy;s=k*t0*.8/310;x=cx-k*t0*.5
    car=Sp(C.shade(thai.car_rear(x,y,s)),W,H);off=Sp(C.shade(thai.car_rear(x,y,s,False)),W,H) if sc.get('stall') else None;gl=Sp(G(x-126*s,y-104*s,170*s,a=.8)+G(x+126*s,y-104*s,170*s,a=.8)+f'<ellipse cx="{x:.0f}" cy="{y+16*s:.0f}" rx="{190*s:.0f}" ry="{26*s:.0f}" fill="url(#red)" opacity=".55"/>',W,H)
    st=sc.get('stall');V=2.3
    def dist(t):
        if not st: return V*t
        a,b=dur*.42,dur*.8;u=min(max((t-a)/(b-a),0),1);return V*(min(t,a)+(b-a)*(u-u*u/2))
    def draw(F_,t,talk):
        d=dist(t);v=1 if not st else 1-ease((t-dur*.42)/(dur*.38));on=1 if not st or t<dur*.5 else (0 if t>dur*.82 else flick(t-dur*.5,dur*.32))
        f.draw(F_,t,grow=.012*min(d,9));rd.draw(F_,d,.15+.85*on);by=(math.sin(t*TAU*2.4)*1.6+math.sin(t*TAU*3.9))*v;m=T(x,y,math.sin(t*TAU*.31)*5*v,by,math.sin(t*TAU*.31+1)*.25*v)
        put(F_,gl,m,on*(.92+.08*math.sin(t*23)));put(F_,off if off else car,m);put(F_,car,m,on) if off else None;tint(F_,.34*(1-on))
    return draw
def s_pass(w,sc,dur):
    V=560 if w else 470;sd=Side(w,8,.8,V,dur);W,H=sd.W,sd.H;on=sc.get('lights',True);y=sd.rt+(sd.rb-sd.rt)*.46;c=Car(W*.42,y,1.75 if w else 1.42,on,True,sc.get('driver','hero'),HM.get(sc.get('hero'),'tired'),sc.get('passenger'))
    def draw(F_,t,talk): d=V*t;sd.back(F_,t,d);c.draw(F_,t,W*.42+math.sin(t*TAU*.17)*16,d);sd.front(F_,d);on or tint(F_,.4)
    return draw
def s_shrine(w,sc,dur):
    sd=Side(w,9,.14 if w else .2,0,dur);W,H=sd.W,sd.H;rt=sd.rt;car=sc.get('car',True);L=L_(sc)
    tx=W*(.8 if w else .78);sx=W*(.53 if w else .38);s=(1.22 if w else 1.28) if car else (1.42 if w else 1.62)   # มีรถเข้าฉาก = ศาลสูงราว 1.7 เมตร เทียบหลังคารถ
    if L: sx-=W*(.06 if w else .12)
    rec=lambda q:q.replace("#33262a","#3c2a24").replace("#211820","#1a1113").replace("#0d1322","#0b2f3c").replace("#101728","#0f3b49").replace("#0b101d","#07222d").replace("#0f1626","#0d3340").replace("#0c1220","#082833")
    q=rec(bigtree(tx,rt-2,880 if w else 1080));tree=Sp(q,W+400,H,-200)
    lamp=Sp(G(sx,rt-250*s,330*s,'warm',.8),W,H);sh=Sp(shrine(sx,rt-2,s),W,H);fl=Sp(G(sx,rt-240*s,70*s,'warm',.9)+G(sx+78*s,rt-250*s,40*s,'warm',.9),W,H);puff=Sp(f'<circle cx="60" cy="60" r="34" fill="#cfe6ea" opacity=".5" filter="url(#b22)"/>',120,120)
    k=1.75 if w else 1.5;c=Car(0,rt+(sd.rb-rt)*.52,k,True,True,sc.get('driver','hero'),'tired',sc.get('passenger')) if car else None;leave=sc.get('go')=='leave'
    p=None
    if L: gs=228*(1.75 if w else 1.5)*1.16/1460;px=sx+(270 if w else 215);p=Who('ghost',px,rt+20-1190*gs,gs,W,H,'alive' if L.get('face')=='alive' else GM.get(L.get('face'),'grin'),True,seed=5,who=L.get('who',''))
    def cx(t):
        if leave: return W*.3+max(0,t-dur*.25)**2*W*.16*(4/max(dur-1,2))
        a,b=-260*k,W*.46;return a+(b-a)*(1-(1-min(1,t/(dur*1.25)))**1.5)
    def draw(F_,t,talk):
        sd.back(F_,t,0);fk=.86+.1*math.sin(t*17)+.06*math.sin(t*29+1);put(F_,tree,T(tx,rt,0,0,0,1,1,-.004*math.sin(t*TAU*.21)));put(F_,lamp,None,fk);put(F_,sh);put(F_,fl,None,fk)
        for i in range(5): u=(t*.22+i/5)%1;put(F_,puff,T(60,60,sx+78*s-60+math.sin(u*5+i)*14*s,rt-262*s-60-u*190*s,0,.35+u),.55*(1-u)*ease(u*6))   # ควันธูป
        if p: p.draw(F_,t,talk if sc.get('say',{}).get('who')=='lady' else 0)
        put(F_,sd.mist)
        if c: x=cx(t);c.draw(F_,t,x,x)
        tile(F_,sd.g2,1400,0,W)
    return draw
def s_pov(w,sc,dur):
    W,H=D(w);hy=430 if w else 800;k=.95;lit=sc.get('lights',True);starts=sc.get('starts');L=L_(sc);cx=W*(.52 if w else .57 if L else .5);f=Forest(W,H,hy,11,.86,(cx,150));rd=RoadAhead(W,H,hy,cx,k,k,k*3,True,not L)
    B=H-hy;moving=lit and not starts;gz=None;p=None
    if L:
        nr=L.get('near');t1=(385 if w else 425) if nr else (280 if w else 310);z1=B/t1;z0=z1*(1.55 if nr else 2.1);h=t1*1.9*(1 if L.get('who')!='ngao' else .64 if w else .84);gs=h/1460;gx,gy=cx-t1*.93,hy+t1;V=(z0-z1)/dur
        p=Who('ghost',gx,gy-1190*gs,gs,W,H,GM.get(L.get('face'),'grin'),True,seed=3,who=L.get('who',''),sway=.8);gl=Sp(G(gx,gy-h*.5,h*.62,'warm',.6)+f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{h*.2:.0f}" ry="{h*.025:.0f}" fill="#000" opacity=".5"/>',W,H)
    else: V=1.9
    dy=800 if w else 1370;wx,wy,wr=(1390,1080,290) if w else (720,1660,290)
    o=f'<path d="M0 {dy+60} Q{W/2} {dy-50} {W} {dy+40} L{W} {H+40} L0 {H+40}Z" fill="url(#dash)" stroke="{OL}" stroke-width="8"/><path d="M-40 -40 L{W*.07:.0f} -40 L-40 {H*.4:.0f}Z M{W+40} -40 L{W*.93:.0f} -40 L{W+40} {H*.4:.0f}Z" fill="#0b0e14"/><rect x="-40" y="-40" width="{W+80}" height="70" fill="#0b0e14"/><path d="M{wx-190} {dy+50} Q{wx} {dy-80} {wx+190} {dy+50}Z" fill="#171c26" stroke="{OL}" stroke-width="6"/>'
    dash=Sp(o,W+80,H+80,-40,-40);ga=Sp(''.join(G(wx+q*66,dy+8,70,'teal',.8)+f'<circle cx="{wx+q*66}" cy="{dy+8}" r="30" fill="#07161c" stroke="#7fe6ee" stroke-width="4"/><path d="M{wx+q*66} {dy+8} l{14*q} -18" stroke="#ff7a4d" stroke-width="5" stroke-linecap="round"/>' for q in(-1,1)),W,H)
    o=f'<circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="{OL}" stroke-width="62"/><circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="#2f3746" stroke-width="46"/><path d="M{wx-wr*.8:.0f} {wy-wr*.6:.0f} A{wr} {wr} 0 0 1 {wx+wr*.8:.0f} {wy-wr*.6:.0f}" fill="none" stroke="#5b6b82" stroke-width="7" opacity=".7"/>'+''.join(C.hand(wx+q*wr*.78,wy-wr*.62,1.15,q) for q in(-1,1))
    wh=Sp(o,W+400,H+500,-200,0);mx=W/2;my=74 if w else 160
    mi=Sp(f'<rect x="{mx-9}" y="-40" width="18" height="{my+40}" fill="#0b0e14"/><rect x="{mx-190}" y="{my-52}" width="380" height="104" rx="40" fill="#0d2632" stroke="#0b0e14" stroke-width="16"/><rect x="{mx-190}" y="{my-52}" width="380" height="104" rx="40" fill="none" stroke="#5a6780" stroke-width="3"/><path d="M{mx-140} {my+26} L{mx-70} {my-34}" stroke="#4d8da0" stroke-width="12" stroke-linecap="round" opacity=".5"/>',W,H);gar=Sp(C.garland(mx,my+30,.8),W,H)
    def draw(F_,t,talk):
        on=1. if lit else 0.
        if starts: a=dur*.3;on=0 if t<a else flick(.9-(t-a),.9) if t<a+.9 else 1
        d=V*t if moving else 0;f.draw(F_,t,grow=.013*min(d,9));rd.draw(F_,d,on)
        if p: z=z0-V*t;t_=B/z;q=t_/t1;M=np.array([[q,0,cx-cx*q],[0,q,hy-hy*q]]);put(F_,gl,M);p.draw(F_,t,talk,M)
        tint(F_,.52*(1-on));vb=(math.sin(t*TAU*2.6)*1.6+math.sin(t*TAU*4.1)) if moving else 0
        put(F_,dash,T(0,0,0,vb));put(F_,ga,T(0,0,0,vb),on);r=(2.6*wob(t,2) if moving else (1.2*math.sin(t*TAU*7) if starts and t<dur*.3 else .3*wob(t,2)));put(F_,wh,T(wx,wy,0,vb,r));sc.get('gar') is False or swing(F_,gar,mx,my+30,t,1.3 if moving else .5);put(F_,mi)
        if sc.get('fade'): tint(F_,ease((t-dur*.62)/(dur*.34)),(0,0,0))
    return draw
def s_cabin(w,sc,dur):
    W,H=D(w);lit=sc.get('lights',True);dies=sc.get('dies');L=L_(sc);mood=HM.get(sc.get('hero'),'tired');z=len(sc.get('narration',''))%3;move=lit
    mx,my,ms=(640,455,1.12) if w else (400,1010,1.34);gx,gy,gs=(1240,400,.98) if w else (770,640,1.12)
    if not L: mx,ms=(760,1.18) if w else (520,1.5)
    if z==1 and not L: ms*=1.12;my+=20
    top=70 if w else 300;rw=(int(W*.2),top+40,int(W*.6),300) if w else (int(W*.12),top+60,int(W*.76),400);fo=Forest(rw[2],rw[3]+60,rw[3]-20,5,0,None,False,(0,0),dur,rw[3]*1.15)
    msk=Sp(f'<rect width="{rw[2]}" height="{rw[3]}" rx="70" fill="#fff"/>',rw[2],rw[3]).im[...,3:4].astype(np.float32)/255 if 1 else None
    if msk.shape[0]!=rw[3]: m=np.zeros((rw[3],rw[2],1),np.float32);m[:msk.shape[0],:msk.shape[1]]=msk;msk=m
    o=f'<rect width="{W}" height="{H}" fill="#0a1017"/>';b0=Sp(o,W,H)
    o=f'<rect x="{rw[0]}" y="{rw[1]}" width="{rw[2]}" height="{rw[3]}" rx="70" fill="none" stroke="#1d2430" stroke-width="26"/><rect x="{rw[0]}" y="{rw[1]}" width="{rw[2]}" height="{rw[3]}" rx="70" fill="none" stroke="#46556a" stroke-width="4"/><path d="M-20 -20 L{W*.1:.0f} -20 L{W*.05:.0f} {H*.62:.0f} L-20 {H*.7:.0f}Z M{W+20} -20 L{W*.9:.0f} -20 L{W*.95:.0f} {H*.62:.0f} L{W+20} {H*.7:.0f}Z" fill="#141a24" stroke="{OL}" stroke-width="6"/>'
    by=rw[1]+rw[3]+20;o+=f'<rect x="{W*.08:.0f}" y="{by}" width="{W*.84:.0f}" height="{H}" rx="70" fill="#1b2230" stroke="{OL}" stroke-width="8"/><path d="M{W*.1:.0f} {by+16} H{W*.9:.0f}" stroke="#3a485e" stroke-width="5" opacity=".7"/>'
    if not L: o+=f'<rect x="{W*.69:.0f}" y="{my-90:.0f}" width="250" height="150" rx="46" fill="#222b3a" stroke="{OL}" stroke-width="8"/><rect x="{W*.69-90:.0f}" y="{my+80:.0f}" width="430" height="{H}" rx="80" fill="#222b3a" stroke="{OL}" stroke-width="8"/>'
    b1=Sp(o,W,H);seat=Sp(f'<rect x="{mx-265*ms:.0f}" y="{my+130*ms:.0f}" width="{530*ms:.0f}" height="{H}" rx="80" fill="#222b3a" stroke="{OL}" stroke-width="8"/><rect x="{mx-125*ms:.0f}" y="{my-240*ms:.0f}" width="{250*ms:.0f}" height="{300*ms:.0f}" rx="60" fill="#222b3a" stroke="{OL}" stroke-width="8"/>',W,H)
    gw,gt=[Sp(f'<ellipse cx="{mx}" cy="{my+300*ms:.0f}" rx="{560*ms:.0f}" ry="{430*ms:.0f}" fill="url(#{c})" opacity="{a}"/>',W,H) for c,a in(('warm',.42),('teal',.55))]
    m=Who('man',mx,my,ms,W,H,mood,look=1 if L else 0,seed=2,shake=1.2 if L and L.get('face')!='ghostsoft' else 0);p=ga=None
    if L: gm=GM.get(L.get('face'),'grin');p=Who('ghost',gx,gy,gs,W,H,gm,seed=6,who=L.get('who',''),sway=1.1);ga=Sp(G(gx,gy+20,560*gs,'red' if gm=='grin' else 'teal',.75),W,H)
    belt=Sp(f'<path d="M{mx-205*ms:.0f} {my+300*ms:.0f} L{mx+90*ms:.0f} {my+620*ms:.0f}" stroke="#10141c" stroke-width="{44*ms:.0f}"/>',W,H);dy=930 if w else 1560;wr=300 if w else 350;wy=dy+(80 if w else 60)
    o=f'<ellipse cx="{mx}" cy="{wy}" rx="{wr}" ry="{wr*.62:.0f}" fill="none" stroke="{OL}" stroke-width="54"/><ellipse cx="{mx}" cy="{wy}" rx="{wr}" ry="{wr*.62:.0f}" fill="none" stroke="#2f3746" stroke-width="40"/><path d="M{mx-wr*.7:.0f} {wy-wr*.44:.0f} Q{mx} {wy-wr*.78:.0f} {mx+wr*.7:.0f} {wy-wr*.44:.0f}" fill="none" stroke="#66788f" stroke-width="6" opacity=".7"/>'
    for q in(-1,1): o+=f'<path d="M{mx+q*wr*.86:.0f} {wy-wr*.3:.0f} Q{mx+q*wr*1.12:.0f} {wy+wr*.2:.0f} {mx+q*wr*1.0:.0f} {H+60}" fill="none" stroke="#2f5f9c" stroke-width="{84 if w else 100}" stroke-linecap="round"/>'+f'<rect x="{mx+q*wr*.84-52:.0f}" y="{wy-wr*.36-50:.0f}" width="104" height="104" rx="42" fill="#d99c6c" stroke="{OL}" stroke-width="7"/>'+''.join(f'<path d="M{mx+q*wr*.84-34:.0f} {wy-wr*.36-22+i*24:.0f} h62" stroke="#9a623f" stroke-width="5" stroke-linecap="round"/>' for i in range(3))
    wh=Sp(o,W+200,H+100,-100);ds=Sp(f'<path d="M-20 {dy+100} Q{W/2} {dy+34} {W+20} {dy+100} L{W+20} {H+30} L-20 {H+30}Z" fill="url(#dash)" stroke="{OL}" stroke-width="8"/>',W+40,H+40,-20);gxx,gyy=W*(.5 if not L else .47),(top-34 if w else top-30);gar=Sp(C.garland(gxx,gyy,.62 if w else .85),W,H);buf=np.zeros((rw[3]+60,rw[2],3),np.uint8)
    say=sc.get('say',{}).get('who')
    def draw(F_,t,talk):
        on=1. if lit else 0.
        if dies: a=dur*.34;on=1 if t<a else (0 if t>a+.9 else flick(t-a,.9))
        mv=(1 if t<dur*.34 else max(0,1-(t-dur*.34)/1.2)) if dies else (1 if move else 0)
        put(F_,b0);tt=t if not dies else min(t,dur*.34)+(1.2 if t>dur*.34+1.2 else max(0,t-dur*.34))*.5
        fo.draw(buf,t,grow=(.10-.02*tt) if move else 0);r=F_[rw[1]:rw[1]+rw[3],rw[0]:rw[0]+rw[2]];r[:]=(buf[:rw[3]]*msk+r*(1-msk)).astype(np.uint8);put(F_,b1)
        vb=(math.sin(t*TAU*2.5)*2+math.sin(t*TAU*3.9)*1.2)*mv
        if p: put(F_,ga,None,.72+.28*math.sin(t*TAU*.45));p.draw(F_,t,talk if say=='lady' else 0)
        put(F_,seat,T(0,0,0,vb*.4));put(F_,gw,None,on);put(F_,gt,None,1-on);M=T(mx,my,0,vb*.7);m.draw(F_,t,talk if say=='hero' else 0,M);put(F_,belt,M)
        a=2.4*wob(t,3) if mv>.1 else (4*math.sin(t*TAU*1.6)*(1 if 'starter' in str(sc.get('sfx')) else 0)+.3*wob(t,3));put(F_,wh,T(mx,wy,0,vb*.4,a*.8));put(F_,ds);sc.get('gar') is False or swing(F_,gar,gxx,gyy,t,.5+mv);tint(F_,.30*(1-on),(42,24,3))
    return draw
def inn(W,H,sc):
    import place
    return place.Inn(W,H,sc['in'])
def s_mirror(w,sc,dur):
    if sc.get('in'):
        import place
        return place.s_glass(w,sc,dur)
    W,H=D(w);L=L_(sc);cx,cy,mw,mh=(960,430,1330,650) if w else (540,800,1010,720);x,y=int(cx-mw/2),int(cy-mh/2);soft=L and L.get('face')=='ghostsoft';lit=sc.get('lights',True)
    fo=Forest(W,H,int(H*.62),7,0);bg=Sp(f'<rect y="{H*.62-14:.0f}" width="{W}" height="{H}" fill="url(#soil)"/><rect width="{W}" height="{H}" fill="#02050a" opacity=".62"/>',W,H);bgl=Sp(f'<ellipse cx="{cx}" cy="{cy}" rx="{mw*.75:.0f}" ry="{mh*.95:.0f}" fill="url(#{"teal" if soft else "red"})"/>',W,H) if L else None
    fr=Sp(f'<rect x="{cx-26}" y="-40" width="52" height="{y+70:.0f}" fill="#1b1e29" stroke="{OL}" stroke-width="8"/><rect x="{x-26}" y="{y-26}" width="{mw+52}" height="{mh+52}" rx="152" fill="#0b0c12"/><rect x="{x-20}" y="{y-20}" width="{mw+40}" height="{mh+40}" rx="146" fill="none" stroke="#5a6780" stroke-width="7"/>',W,H)
    a=raster(f'<rect width="{mw}" height="{mh}" rx="130" fill="#fff"/>',mw,mh)[...,3:4].astype(np.float32)/255;fi=Forest(mw,mh,int(mh*.62),6,0,None,False,(0,0),dur,mh*.95)
    o=f'<path d="M0 0 H{mw} V{mh*.1:.0f} H0 Z M0 0 H{mw*.09:.0f} V{mh} H0Z M{mw} 0 H{mw*.91:.0f} V{mh} H{mw}Z" fill="#141a24"/><rect x="20" y="{mh*.58:.0f}" width="{mw-40}" height="{mh}" rx="80" fill="#1b2533" stroke="{OL}" stroke-width="8"/><path d="M70 {mh*.58+18:.0f} H{mw-70}" stroke="#46556a" stroke-width="5"/>'
    if not L: o+=''.join(f'<rect x="{mw/2+q*mw*.24-90:.0f}" y="{mh*.4:.0f}" width="180" height="150" rx="50" fill="#222d3d" stroke="{OL}" stroke-width="8"/>' for q in(-1,1))
    ins=Sp(o,mw,mh);gls=Sp(f'<path d="M60 {mh} L330 0 L420 0 L150 {mh}Z M190 {mh} L460 0 L484 0 L214 {mh}Z" fill="#fff" opacity=".07"/>',mw,mh);p=None;s=1.36 if w else 1.5
    if L: p=Who('ghost',mw/2,mh/2,s,mw,mh+900,GM.get(L.get('face'),'grin'),seed=4,who=L.get('who',''),sway=1.15);ga=Sp(G(mw/2,mh/2,mh*.75,'teal',.6),mw,mh)
    gx,gy=x+(170 if w else 190),y+mh+16;gar=Sp(C.garland(gx,gy,1 if w or sc.get('focus') else .78),W,H);b=np.zeros((mh,mw,3),np.uint8);rise='stinger' in str(sc.get('sfx'));say=sc.get('say',{}).get('who')
    def draw(F_,t,talk):
        fo.draw(F_,t);put(F_,bg);put(F_,bgl,None,.8+.2*math.sin(t*TAU*.5));put(F_,fr);fi.draw(b,t);put(b,ins)
        if p: u=1-(1-min(1,t/.35))**3 if rise else 1;put(b,ga,None,u);p.draw(b,t,talk if say=='lady' else 0,T(0,0,0,(1-u)*mh*.75),1.,(1-ease((t-.35)/.75)) if L.get('bow')=='up' else 1. if L.get('bow') else 0.)
        put(b,gls,T(0,0,30*math.sin(t*.7)));r=F_[y:y+mh,x:x+mw];r[:]=(b*a+r*(1-a)).astype(np.uint8);sc.get('gar') is False or swing(F_,gar,gx,gy,t,1.2 if sc.get('focus') else .8)
    draw.focus=(gx,gy+110) if sc.get('focus')=='garland' else None;draw.shake=rise and bool(L);return draw
def s_close(w,sc,dur):
    W,H=D(w);L=L_(sc);x,y,s=(960,430,1.62) if w else (540,760,2.1);fo=inn(W,H,sc) if sc.get('in') else Forest(W,H,int(H*.7),6,0,(W/2,W*.3));gm=GM.get(L.get('face'),'grin') if L else '';soft=gm!='grin'
    ga=Sp('' if sc.get('in') else f'<rect y="{H*.7-14:.0f}" width="{W}" height="{H}" fill="url(#soil)"/><rect width="{W}" height="{H}" fill="#02060c" opacity=".3"/>',W,H);gl=Sp(G(x,y,520*s,'teal' if soft else 'red',.85) if L else G(x,y+200*s,480*s,'warm',.6),W,H)
    p=Who('ghost',x,y,s,W,H,gm,seed=4,who=L.get('who',''),sway=1.1) if L else Who('man',x,y,s,W,H,HM.get(sc.get('hero'),'shock'),seed=2)
    def draw(F_,t,talk): fo.draw(F_,t);put(F_,ga);put(F_,gl,None,.78+.22*math.sin(t*TAU*.42));p.draw(F_,t,talk)
    draw.push=.10;return draw
def s_talk(w,sc,dur):
    W,H=D(w);g=900 if w else 1500;L=L_(sc);boy=sc.get('boy');h=720 if w else 900;s=h/1450;fo=Forest(W,H,g-90,4,.84,(W*.55,W*.2),False)
    gr=Sp(grass(0,W,g-70,46,'#0b2b34',random.Random(3))+f'<rect y="{g-72}" width="{W}" height="60" fill="#2a2420"/><rect y="{g-14}" width="{W}" height="{H}" fill="url(#road)"/><rect y="{g}" width="{W}" height="9" fill="#e8efe9" opacity=".5"/><rect y="{g-240}" width="{W}" height="230" fill="url(#mist)" opacity=".9"/>',W,H)
    ck=h/1.68*1.4/228;c=Car(W*(.27 if w else .33)-256*ck,g+18,ck,sc.get('lights',True),False);p=(.47,.68,.87) if w else (.29,.65,.84)
    if not boy: p=(.47,0,.76) if w else (.32,0,.74)
    shd=Sp(''.join(f'<ellipse cx="{W*u:.0f}" cy="{g+42}" rx="{h*.2:.0f}" ry="14" fill="#000" opacity=".5"/>' for u in p[:2] if u),W,H);G_=None;bm=HM.get(boy if isinstance(boy,str) else 'shock')
    if L: q=.86 if boy else 1;gy=(g-20 if boy else g+30)-1190*s*q;gm=GM.get(L.get('face'),'grin');G_=Who('ghost',W*p[2],gy,s*q,W,H,gm,True,seed=5,who=L.get('who',''));ga=Sp(G(W*p[2],gy+500*s,h*.62,'red' if gm=='grin' else 'teal',.95),W,H)
    m=Who('man',W*p[0],g+40-1190*s,s,W,H,HM.get(sc.get('hero'),'shock'),True,look=1,seed=2);b=Who('man',W*p[1],g+44-1190*s,s,W,H,'sad' if bm in('shock','tired','sad') else bm,True,'boy','pray',-1,seed=8) if boy else None;say=sc.get('say',{}).get('who')
    leaf=[Sp('<path d="M0 12 Q14 -4 34 10 Q16 22 0 12Z" fill="#3f8f86"/>',40,30) for _ in range(1)][0]
    def draw(F_,t,talk):
        fo.draw(F_,t);put(F_,gr);c.draw(F_,t,None,0,0)
        if G_: o=ease((t-dur*.3)/(dur*.28)) if sc.get('appear') else 1;put(F_,ga,None,o*(.8+.2*math.sin(t*TAU*.4)));G_.draw(F_,t,talk if say=='lady' else 0,None,o*.92)
        put(F_,shd);m.draw(F_,t,talk if say=='hero' else 0)
        if b: b.draw(F_,t,talk if say=='boy' else 0)
        if sc.get('appear'):
            for i in range(9): u=(t*.45+i*.137)%1;put(F_,leaf,T(20,14,-60+u*(W+160),H*(.3+.055*((i*5)%9))+math.sin(u*9+i)*46,t*190+i*40,1.2),.9)     # ลมพัดใบไม้
    return draw
def s_photo(w,sc,dur):
    W,H=D(w);s_=C.photo(w,sc);i=s_.index('<g transform="translate(');dk=Sp(s_[:i],W,H);ph=Sp(s_[i:],W+300,H+300,-150,-150);cx,cy=(960,440) if w else (540,820);first=len(sc.get('narration',''))>48
    def draw(F_,t,talk): put(F_,dk,None);u=ease(t/.45) if first else 1;put(F_,ph,T(cx,cy,(1-u)*-W*.25,(1-u)*H*.45+math.sin(t*TAU*.2)*3,(1-u)*-16+.5*math.sin(t*TAU*.16),1.12-.12*u))
    draw.focus=(cx+(180 if w else 190),cy-60);return draw
def s_book(w,sc,dur):
    W,H=D(w);import re
    q=C.book(w,sc);a=re.search(r'<ellipse cx="-325"[^>]*/>',q);i=q.index('<g transform="translate(');dk=Sp(q[:i],W,H);bk=q[i:].replace(a[0],'') if a else q[i:];b=Sp(bk,W,H);cx,cy=(960,450) if w else (540,850);pts=[]
    if a:
        for k in range(73): th=math.radians(-150+k*5.2);X,Y=-325+(105+k*.06)*math.cos(th),-52+(36+k*.05)*math.sin(th);r=math.radians(2);pts.append((cx+X*math.cos(r)-Y*math.sin(r),cy+X*math.sin(r)+Y*math.cos(r)))
    def draw(F_,t,talk):
        put(F_,dk);put(F_,b);n=int(72*ease((t-dur*.3)/.6))+1 if pts else 0
        if n>1: cv2.polylines(F_,[np.round(np.array(pts[:n+1])*16).astype(np.int32)],False,(43,32,211),9,cv2.LINE_AA,4)       # ปากกาแดงวงชื่อ
    draw.focus=(cx-150,cy-40) if a else (cx,cy);return draw
def s_call(w,sc,dur):
    W,H=D(w);mx,my,ms=(560,440,1.42) if w else (360,700,1.45);px,py=(1360,470) if w else (735,1010);q=C.call(w,sc);i=q.rindex('<g transform="translate(%s,%s) rotate(5)'%(px,py));ph=Sp(q[i:],W+200,H+900,-100,-100)
    fo=inn(W,H,sc) if sc.get('in') else Forest(W,H,int(H*.55),12,.12,None,False);dk=Sp(f'<rect width="{W}" height="{H}" fill="#02070d" opacity=".25"/>' if sc.get('in') else f'<rect y="{H*.55-14:.0f}" width="{W}" height="{H}" fill="url(#soil)"/><rect width="{W}" height="{H}" fill="#02070d" opacity=".55"/>',W,H);gl=Sp(G(px,py,760,'teal',.85),W,H);say=sc.get('say',{}).get('who');mood=HM.get(sc.get('hero'),'shock' if len(sc.get('narration',''))<60 else 'tired');m=Who('man',mx,my,ms,W,H+500,mood,look=1,seed=2)
    ring=Sp('<circle cx="160" cy="160" r="128" fill="none" stroke="#7fe6ee" stroke-width="8"/>',320,320);ax,ay=px+160*math.sin(math.radians(5)),py-160*math.cos(math.radians(5));wave=[(k-3) for k in range(7)];rr=math.radians(5)
    def draw(F_,t,talk):
        fo.draw(F_,t);put(F_,dk);put(F_,gl,None,.86+.14*math.sin(t*TAU*.5));m.draw(F_,t,talk if say=='hero' else 0);M=T(px,py+400,0,2*math.sin(t*TAU/3.3+2),.6*wob(t,4));put(F_,ph,M)
        u=(t*.7)%1;put(F_,ring,mul(M,T(160,160,ax-160,ay-160,0,.98+.16*u)),.8*(1-u))
        for k in wave:                                                                      # แถบเสียงปลายสายบนจอ
            h=8+(34*talk*(.5+.5*abs(math.sin(t*17+k*1.9))) if say=='boy' else 3*abs(math.sin(t*3+k)));X,Y=k*20,150;c=[(X-5,Y-h),(X+5,Y-h),(X+5,Y+h),(X-5,Y+h)];c=np.array([(px+a*math.cos(rr)-b*math.sin(rr),py+a*math.sin(rr)+b*math.cos(rr),1) for a,b in c])@M.T;poly(F_,c,(240,230,127))
    return draw
def s_other(w,sc,dur):
    """ฉากประกอบเอง (bg + chars)"""
    import wide,rider
    W,H=D(w);b=sc.get('bg','forest_road');bg=Sp(C.scene({**sc,'chars':[c for c in sc.get('chars',[]) if c['kind'] in('car','bag','bike')]},w),W,H);A=[];say=sc.get('say',{}).get('who')
    for n,c in enumerate(sc.get('chars',[])):
        if w: c=wide.place(c)
        k=c['kind'];x=c.get('x',540);y=c.get('y',1380);s=c.get('s',1.5);f=c.get('face','sleepy');q=s*.66
        if k in('lady','ghost'): A.append((Sp(G(x,y-335*s,420*q,'teal' if f=='ghostsoft' else 'red',.8),W,H),Who('ghost',x,y-335*s,q,W,H,GM.get(f,'grin'),True,seed=n+3),'lady'))
        elif k in('hero','shop','rider'): who='jae' if k=='shop' else 'boy' if k=='rider' else 'hero';A.append((None,Who('man',x,y-335*s,q,W,H,HM.get(f,'tired'),k!='shop',who,'',1 if x<W/2 else -1,seed=n+2),who))
    fg=st=None
    if b=='shop':      # โต๊ะหน้าร้านบังช่วงล่าง มีชามข้าวต้มควันขึ้น
        ty=905 if w else 1590;o=f'<rect x="-10" y="{ty}" width="{W+20}" height="{H}" fill="#6a4a30" stroke="{OL}" stroke-width="8"/><rect y="{ty+8}" width="{W}" height="16" fill="#9a6f48"/><path d="M0 {ty+90} H{W}" stroke="#4a3220" stroke-width="6"/>';st=[]
        for x in((W*.26,W*.74) if w else (W*.24,W*.72)): o+=f'<ellipse cx="{x:.0f}" cy="{ty+6}" rx="120" ry="20" fill="#000" opacity=".35"/><path d="M{x-112:.0f} {ty-62} Q{x-96:.0f} {ty+6} {x-46:.0f} {ty+8} L{x+46:.0f} {ty+8} Q{x+96:.0f} {ty+6} {x+112:.0f} {ty-62}Z" fill="#f4efe2" stroke="{OL}" stroke-width="6"/><path d="M{x-104:.0f} {ty-40} Q{x:.0f} {ty-22} {x+104:.0f} {ty-40}" fill="none" stroke="#3a6fb8" stroke-width="7"/><ellipse cx="{x:.0f}" cy="{ty-62}" rx="112" ry="22" fill="#fffaf0" stroke="{OL}" stroke-width="6"/><ellipse cx="{x:.0f}" cy="{ty-60}" rx="92" ry="14" fill="#efd9a8"/>';st.append((x,ty-80))
        fg=Sp(o,W,H);puff=Sp('<circle cx="80" cy="80" r="40" fill="#fff" opacity=".5" filter="url(#b22)"/>',160,160)
    def draw(F_,t,talk):
        put(F_,bg)
        for g_,a,who in A: put(F_,g_);a.draw(F_,t,talk if say==who else 0)
        if fg:
            put(F_,fg)
            for x,y in st:
                for i in range(4): u=(t*.3+i/4)%1;put(F_,puff,T(80,80,x-80+math.sin(u*6+i)*22,y-80-u*170,0,.5+u*.9),.6*(1-u)*ease(u*5))
    return draw
SHOTS={'drive':s_drive,'pass':s_pass,'pov':s_pov,'cabin':s_cabin,'mirror':s_mirror,'shrine':s_shrine,'talk':s_talk,'close':s_close,'photo':s_photo,'book':s_book,'call':s_call}

def shots(n):
    if n in SHOTS: return SHOTS[n]
    if str(n).startswith('f_'):
        import fish
        return fish.shot(n) or s_other
    if str(n).startswith('g_'):
        import place
        return place.SHOTS.get(n,s_other)
    if str(n).startswith('x_'):
        import draw
        return draw.SHOTS.get(n,s_other)
    if str(n).startswith('r_'):
        import real
        return real.SHOTS.get(n,s_other)
    return s_other
class Scene:
    """ฉากหนึ่งฉากพร้อมกล้อง: frame(t,talk) -> ภาพ BGR"""
    def __init__(s,sc,w,dur,i=0):
        s.W,s.H=D(w);s.w=w;s.dur=max(dur,.5);s.i=i;s.d=shots(sc.get('shot'))(w,sc,s.dur);s.F=np.zeros((s.H,s.W,3),np.uint8);s.vig=Sp(f'<rect width="{s.W}" height="{s.H}" fill="url(#vig2)" opacity="{.3 if str(sc.get("shot")).startswith("f_") or (sc.get("art") or {}).get("day") else 0 if sc.get("shot")=="r_ad" else .12 if str(sc.get("shot")).startswith("r_") else 1}"/>',s.W,s.H)
        s.sting=0. if 'stinger' in str(sc.get('sfx')) else None;s.kind=sc.get('shot')
    def frame(s,t,talk=0.):
        s.d(s.F,t,talk);W,H=s.W,s.H;u=t/s.dur;fx=getattr(s.d,'focus',None);push=getattr(s.d,'push',.05)
        z=1.012+(push*ease(u) if s.i%2==0 or fx or push>.05 else push*(1-ease(u)));cx,cy=fx or (W/2,H*.45);dx=dy=0
        if fx: z=1.01+(.3 if s.kind=='mirror' else .08 if s.kind=='photo' and s.w else .16)*ease(u*1.1)
        if s.sting is not None: k=math.exp(-t*7);z+=.07*k;dx,dy=math.sin(t*71)*15*math.exp(-t*5),math.cos(t*83)*11*math.exp(-t*5)
        dx=max(-(z-1)*cx*.95,min((z-1)*(W-cx)*.95,dx));dy=max(-(z-1)*cy*.95,min((z-1)*(H-cy)*.95,dy));o=cv2.warpAffine(s.F,np.array([[z,0,cx-z*cx+dx],[0,z,cy-z*cy+dy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);put(o,s.vig);return o
