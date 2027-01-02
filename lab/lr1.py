"""กฎข้อสุดท้าย ตอนที่ 1: เรือเที่ยวสุดท้าย (แนวนอน)"""
from ferry import *
import ferry,t3
S_=math.sin;PI=math.pi
bl=lambda t,o=0:1 if ((t+o)%3.3)<.13 else 0
K='#17171b'
def L_(p): return lambda a,b:tuple(x+(y-x)*p for x,y in zip(a,b))
def dolly(t,d,p0,p1,q0,q1=None,ln=45,dof=None,fs=2.): k=ez(min(1,max(0,t/d)));f=L_(k);cam(f(p0,p1),f(q0,q1 or q0),ln,dof,0,fs)
def still(w): m=w
def base(t,mo=1,bump=None): nightset()
def bt(t,y=0,rz=.10,x=0,drift=0): return boat((x+drift*t,y,.03*S_(t*1.1)),rz+.012*S_(t*.7),3.3,.022*S_(t*.9))
def MEK(e,t,md='neutral',look=(.6,0),x=-1.72,rz=.55,hd=0,**k): m=mek((x,-.02,.36),rz,e);m.hd.set(md,look=look,blink=bl(t),t=t,**k);m.hd.e.rotation_euler=(.02*S_(t*1.3),.03*S_(t*.8),hd);sit(m);return m
def UNC(e,t,md='tired',look=(-.4,.1),rz=-.45,row=1,**k):
    u=chuen((2.50,.1,1.20),rz,e);u.hd.set(md,look=look,blink=bl(t,1),t=t,**k);u.legs();a=.10*S_(t*1.2)*row;u.chest.rotation_euler=(.05+a*.4,0,a*.3)
    u.arm(-1,(-.42,-.20,.42),(-.10,-.44,.62),'hold',(1.2,0,0));u.arm(1,(.44,-.20,.30),(.02,-.46,.34),'hold',(1.2,0,0));tube([(2.30+a,-.55,3.0),(3.0+a,-.25,-.3)],.032,mat('#8a7048',.7,.2),e,.008,10);return u
def sandal(p,rot=(0,0,0),s=1.,par=None,c='#d8697c'):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3
    for x in(-.085,.085): ball((x,0,0),(.062,.15,.022),mat('#e9c9a0',.8,.15),e,.006,18);ball((x,0,-.018),(.064,.152,.02),mat(c,.7,.1),e,.006,18);[tube(bez((x,-.085,.02),(x+.03*q,-.03,.065),(x+.052*q,.045,.012),7),.011,mat(c,.5,.05),e,.004,8) for q in(-1,1)]
    return e
def MAE(e,t,x=-.50,md='sad',look=(.1,.5),rz=.25,hold=1,sit_=1,z=.36,y=.02,**k):
    m=Man((x,y,z),rz,'#c08a63',K,'#1f1f24',bun('#2a2322'),k=.77,build=.90,brow='#2b1c1a',sz=.86,bw=8,fem=True,lip='#9a4a48',dress=not sit_,**k);m.root.parent=e;m.hd.set(md,look=look,blink=bl(t,.7),t=t);m.hd.e.rotation_euler=(.16,0,.02*S_(t))
    if sit_: sit(m)
    else: m.legs(shoe='#26262a')
    if hold: m.arm(-1,(-.42,-.16,.26),(-.10,-.40,.30),'hold',(1.2,0,.5));m.arm(1,(.42,-.16,.26),(.10,-.40,.30),'hold',(1.2,0,-.5));sandal((0,-.45,.36),(1.15,0,0),.95,m.chest)
    return m
def PHO(e,t,x=.62,md='sad',look=(-.2,.4),rz=.05,sit_=1,z=.36,y=.05,**k):
    m=Man((x,y,z),rz,'#a06a47',K,'#1f1f24',crop('#3a3634'),k=.82,build=1.,brow='#241a16',stache='#2e2623',sz=.84,**k);m.root.parent=e;m.hd.set(md,look=look,blink=bl(t,2),t=t);m.hd.e.rotation_euler=(.10,0,.02*S_(t*.9))
    if sit_: sit(m);lap(m)
    else: m.legs(shoe='#26262a');m.arm(-1,(-.46,-.02,.22),(-.44,-.10,-.06),'open',(0,0,0));m.arm(1,(.46,-.02,.22),(.44,-.10,-.06),'open',(0,0,0))
    return m
def NAM(e,t,x=1.66,md='neutral',look=(0,.5),rz=-.2,down=.38,hide=.9,sit_=1,z=.36,y=.05,**k):
    m=ghost((x,y,z),rz,e,hide,**k);m.hd.set(md,look=look,blink=.35 if down>.25 else bl(t,1.4),t=t);m.hd.e.rotation_euler=(down,.03*S_(t*.6),0)
    if sit_: sit(m);lap(m)
    else: m.legs(shoe='#8fa39b')
    return m
def lights(e,bow=70,mid=24):
    tube([(-2.95,0,.75),(-2.95,0,1.75),(-2.65,0,1.85)],.028,mat(DK),e,.008,8);lantern((-2.62,-.02,1.52),e,bow)
    if mid: lantern((1.10,.42,.62),e,mid)
fill=lambda p,e=14,c=(1,.66,.36): lamp(p,e,c,.25)
# ---------- ฉากบนเรือ
def wide(t,d,mk=('neutral',(.5,0)),par=1,nam=0,un='tired',p0=(-1.9,-9.2,2.0),p1=(-1.4,-8.2,1.9),q=(.05,0,1.25),q1=None,ln=47,re=1,mek_=1):
    base(t);e=bt(t);lights(e)
    if par: MAE(e,t);PHO(e,t)
    if nam: NAM(e,t)
    if mek_: lap(MEK(e,t,*mk))
    UNC(e,t,un);fill((2.0,-1.1,2.35),16)
    if re: reeds(-3.9,-4.4,26,h=2.1);reeds(1.9,-5.2,14,h=1.2,seed=5)
    dolly(t,d,p0,p1,q,q1,ln)
def cmek(t,d,md='neutral',look=(.6,0),talk=0,par=1,nam=0,z0=0,pt=0,rz=.20,hd=0,p0=(-2.55,-3.1,1.50),p1=(-2.35,-2.6,1.46),q=(-1.45,0,1.28),ln=46,**k):
    base(t);e=bt(t);m=MEK(e,t,md,look,rz=rz,hd=hd,talk=talk,**k)
    if pt: m.arm(1,(.44,-.18,.30),(.20,-.52,.60),'point',(2.3,0,.3));m.arm(-1,(-.42,-.08,.24),(-.13,-.42,.06),'open',(-1.1,0,0))
    else: lap(m)
    if par: MAE(e,t);PHO(e,t)
    if nam: NAM(e,t)
    lantern((-2.55,-.55,.95),e,24);fill((-.6,-2.0,1.8),11);dolly(t,d,p0,p1,q,None,ln,(Vector(p1)-Vector(q)).length,1.7)
def cunc(t,d,md='tired',look=(-.5,.1),talk=0,p0=(1.5,-3.3,2.0),p1=(1.65,-2.8,2.03),row=1,hatoff=0,**k):
    base(t);e=bt(t);u=UNC(e,t,md,look,-.20,row,talk=talk,**k);lantern((1.75,-.35,1.55),e,18);fill((1.5,-2.0,2.5),16);dolly(t,d,p0,p1,(2.42,.0,2.06),None,46,3.0,1.8);return u
def cpar(t,d,who='both',mo=('sad','sad'),talk=(0,0),p0=(-.2,-3.6,1.5),p1=(-.05,-3.0,1.42),q=(.05,0,1.10),foc=None,**k):
    base(t);e=bt(t);MAE(e,t,md=mo[0],talk=talk[0]);PHO(e,t,md=mo[1],talk=talk[1]);lantern((-1.15,-.42,.80),e,15);fill((.3,-2.1,2.0),13);dolly(t,d,p0,p1,q,None,45,3,1.8)
def cshoe(t,d): base(t);e=bt(t);MAE(e,t);PHO(e,t);lantern((-1.05,-.55,.75),e,12);fill((-.2,-1.9,1.5),9);dolly(t,d,(-.75,-1.9,1.05),(-.70,-1.55,.98),(-.52,-.35,.66),None,46,1.4,1.6)
def cnam(t,d,md='neutral',look=(0,-.15),down=(.16,.16),talk=0,hide=.35,p0=(1.25,-2.65,1.22),p1=(1.38,-2.15,1.22),sm=0):
    base(t);e=bt(t,rz=0);k=ez(min(1,t/d*1.4));NAM(e,t,1.66,md,look,-.05,down[0]+(down[1]-down[0])*k,hide,talk=talk);lantern((.72,-.42,.78),e,9);area((3.0,-2.6,3),(1.66,0,1.2),24,(.45,.75,.85),1.2)
    dolly(t,d,p0,p1,(1.64,0,1.20),None,43,2.4,1.8)
def cfoot(t,d): base(t);e=bt(t,rz=0);m=NAM(e,t);[tube([(1.52+x,-.58,.20),(1.52+x,-.62,-.02)],[.055,.05],mat('#8fa39b',.5,.07),e,.007,14) for x in(0,.30)];[ball((1.52+x,-.70,.01),(.06,.12,.04),mat('#8fa39b',.5,.07),e,.007,18) for x in(0,.30)];drops(t,e,1.67);lantern((.85,-.5,.5),e,10);area((2.6,-2.4,2.2),(1.66,0,.4),14,(.45,.75,.85),1.);dolly(t,d,(1.25,-2.3,1.0),(1.35,-1.95,.85),(1.66,-.45,.18),None,45,1.7,1.8)
def drops(t,e,x=1.67,n=14,pud=0):
    r=random.Random(4);m=mat('#a9d3d8',.04,0,sp=1)
    for i in range(n): a=(t*1.1+r.random())%1;px=x+r.uniform(-.34,.34);ball((px,-.62+r.uniform(-.08,.1),.62-a*a*.62),(.012,.012,.022),m,e,0,8)
    for i in range(12*pud): ball((x+r.uniform(-.4,.4),-.62+r.uniform(-.14,.12),.0),(r.uniform(.03,.07),r.uniform(.03,.05),.008),m,e,0,12)
# ---------- ท่าเรือ
RL=['๑. เที่ยงคืนแล้ว ใครเรียก ต้องรับทุกคน','๒. นับคนตอนลง กับตอนขึ้นฝั่ง ต้องเท่ากัน','๓. ถ้าเกิน อย่าหันไปมองท้ายเรือ']
def board(p,rz=0,s=1.,hi=-1,rev=0,par=None):
    b='<rect width="1000" height="720" fill="#6a4d35"/>'+''.join(f'<path d="M0,{i*120+r*9} q250,{14-r*9} 500,0 t500,0" stroke="#4d3625" stroke-width="{3+r%3}" fill="none" opacity=".7"/>' for i in range(7) for r in range(4))+''.join(f'<rect y="{i*240-4}" width="1000" height="8" fill="#2d1f15"/>' for i in(1,2))
    b+=txt('เรือเที่ยวสุดท้าย',500,110,84,'#efe2c2')+''.join(txt(x,70,225+i*118,49,'#fff3cf' if i==hi else '#d8c8a4',a='start',wt=600 if i==hi else 500) for i,x in enumerate(RL))
    b+=txt('๔.',70,579,49,'#d8c8a4',a='start',wt=500)+(f'<g opacity="{rev:.2f}">'+txt('ห้ามนับตัวเอง',150,583,62,'#ffe9b0',a='start',wt=700)+'</g>' if rev else '')
    r=random.Random(6);b+=f'<g opacity="{1-.72*rev:.2f}">'+''.join(f'<path d="M{130+r.randrange(40)},{540+r.randrange(56)} Q{400+r.randrange(80)},{530+r.randrange(70)} {690+r.randrange(150)},{540+r.randrange(56)}" stroke="#22160e" stroke-width="{r.randrange(5,13)}" fill="none" stroke-linecap="round"/>' for _ in range(17))+'</g>'
    e=empty(p,par);e.rotation_euler=(0,0,rz);e.scale=(s,)*3
    for x in(-.95,.95): tube([(x,.08,-1.45),(x,.08,.80)],.07,mat('#4a3727',.9,.3,k_='wood'),e,.010,12)
    sign((0,0,0),(2.25,.08,1.55),b,1000,720,(R(-3),0,R(1.5)),0,e,.014,'#54402f');return e
def cboard(t,d,hi=-1,rev=0,zoom=0,l=34):
    world((.05,.11,.16),.8);sky();water();bank();mist()
    for i in range(9): box((-.2+.02*(i%3),-2.2+i*.42,.52),(3.1,.37,.07),mat('#54402f',.85,.35,k_='woodx'),None,.010,.02)
    board((0,.42,1.95),0,1,hi,rev);lantern((-1.22+.02*S_(t*1.5),.05,2.35),None,30);lamp((-.1,-1.0,2.6),l,(1,.72,.42),.3);sun((58,0,-155),.5,(.5,.72,1),.05)
    zc=2.0 if hi<0 and not zoom else [2.18,1.93,1.67,1.42][hi if hi>=0 else 3]
    if hi<0 and not zoom: dolly(t,d,(.45,-4.4,1.75),(.25,-3.7,1.80),(-.02,.4,1.86),None,43)
    else: dolly(t,d,(-.15,-2.2,zc+.05),(-.02,-1.75,zc+.02),(-.05,.4,zc),None,43)
def hut(x,y,lit=1,par=None):
    m=mat('#5a4230',.9,.35,k_='wood');e=empty((x,y,0),par);box((0,0,1.75),(2.6,1.8,1.9),m,e,.014,.02);[box((a,b,.35),(.14,.14,1.4),mat(DK,.9,.3),e,.008,.02) for a in(-1.1,1.1) for b in(-.7,.7)];rf=mat('#6b5a4a',.8,.45,k_='tin')
    for s in(-1,1): box((0,s*.62,2.98),(3.1,1.45,.06),rf,e,.012,.01,(s*-.52,0,0))
    if lit: box((-.35,-.93,1.85),(.62,.03,.66),mat('#ffb04a',1,0,2.2),e,0,0);[box((-.35+q,-.955,1.85),(.03,.03,.68),m,e,0,0) for q in(-.1,.1)]
    return e
def pier(t,bad=0,brd=1,lit=1,rev=0):
    r=random.Random(3);pm=mat('#54402f' if not bad else '#5f5a4c',.85,.4,k_='wood')
    for i in range(24):
        if bad and r.random()<.42: continue
        box((-4.4+i*.40,1.75,.54-(r.uniform(0,.25) if bad else 0)),(.35,1.6,.07),pm,None,.010,.02,(r.uniform(-.2,.2) if bad else 0,r.uniform(-.15,.15) if bad else 0,r.uniform(-.02,.02)))
    for x in range(6): tube([(-4.3+x*1.8,.95,-.6),(-4.3+x*1.8+(r.uniform(-.25,.25) if bad else 0),.95,1.05 if not bad else r.uniform(.5,1.1))],.085,mat(DK,.9,.3),None,.010,12)
    fin(new('gd',[(-40,2.5,.5),(40,2.5,.5),(40,16,1.1),(-40,16,1.1)],[(0,1,2,3)]),mat('#1a241c' if not bad else '#5d6a3c',.95,.35,k_='dirt'),None,0)
    if not bad: hut(3.1,4.6,lit)
    if brd: board((-2.9,2.45,1.95),.18,.92,-1,rev)
    if not bad: lantern((-1.5,1.05,1.75),None,46);tube([(-1.5,1.0,.5),(-1.5,1.0,2.15),(-1.5,1.05,2.10)],.03,mat(DK),None,.008,8)
def treeline(c='#0c1716',y=9,n=34,seed=3):
    r=random.Random(seed);m=mat(c,.95,.3)
    for i in range(n): x=-20+i*1.2+r.uniform(-.5,.5);s=r.uniform(1.,2.);a,b_=r.uniform(0,6),r.uniform(0,6);ball((x,y+r.uniform(-1,1.5),1+s*.7),(s,s*.8,s*r.uniform(1,1.6)),m,None,0,36,lambda X,Y,Z,a=a,b_=b_:(lambda g:(X*g,Y*g,Z*g))(1+.10*S_(8*X+a)*S_(7*Z+b_)+.08*S_(23*X+b_)*S_(21*Z+a)))
def hedge(): box((0,11,1.6),(60,.4,3.4),mat('#0a1413',.95,.2),None,0,0)
def home(t,un='tired',mk='neutral',look=(.7,-.3),par=0,sitp=1,utalk=0,mtalk=0,ulook=(-.5,.4),mk_=1,rev=0,up=1):
    world((.05,.11,.16),.9);sky();water();treeline();mist(3,'#6f929a',.07,5,1.3);sun((60,0,25),.8,(.42,.62,.95),.2);pier(t,rev=rev);e=bt(t,0,.03,-.3);tube([(-2.95,0,.75),(-2.95,0,1.75),(-2.65,0,1.85)],.028,mat(DK),e,.008,8);lantern((-2.62,-.02,1.52),e,36)
    if mk_: lap(MEK(e,t,mk,look,-1.2,-.1,talk=mtalk))
    if up: u=chuen((.55,1.15,.72),-.25);u.hd.set(un,look=ulook,blink=bl(t,1),talk=utalk,t=t);sit(u,.36);lap(u)
    fill((-.3,-1.6,2.3),32);return e
def chome(t,d,who='u',**k):
    home(t,**k)
    if who=='u': dolly(t,d,(-.35,-2.7,1.75),(-.15,-2.2,1.70),(.52,1.1,1.50),None,44,3.6,2)
    elif who=='m': dolly(t,d,(-2.1,-3.1,1.55),(-1.95,-2.6,1.5),(-1.45,0,1.28),None,45,2.8,1.8)
    else: dolly(t,d,(-.9,-7.4,2.1),(-.7,-6.6,1.95),(-.1,.8,1.35),None,45)
def far(t,d,near=0):
    base(t);box((0,13.5,.45),(5,2.,.12),mat('#1d1a16',.9,.3),None,.01);[tube([(x,12.7,-.3),(x,12.7,.9)],.08,mat('#15120f'),None,0,8) for x in(-2.2,2.2)];MAE(None,t,-.55,'sad',(0,0),0,1,0,1.30,13.2);PHO(None,t,.55,'sad',(0,0),0,0,1.34,13.3);area((0,9,4),(0,13,1.4),60,(.6,.8,.9),2)
    reeds(-1.4,-1,18,h=1.6) if not near else None;dolly(t,d,(0,1.5 if near else -3.5,1.7),(0,3.5 if near else -2.5,1.65),(0,13,1.65),None,62 if near else 52)
def drip(t,d):
    base(t);e=bt(t,rz=0);m=mat('#a9d3d8',.04,0,sp=1);a=(t*.9)%1;NAM(e,t);PHO(e,t);ball((1.25,-.30,.95-a*a*.67),(.022,.022,.036),m,e,0,12);ball((1.25,-.30,.276),(.16+.02*S_(t*6),.10,.006),m,e,0,24)
    r=.06+.16*((t*.9+.25)%1);tube([(1.25+r*math.cos(q),-.30+.6*r*math.sin(q),.285) for q in [i*2*PI/24 for i in range(25)]],.005,m,e,0,6,False);lantern((.55,-.42,.52),e,10);area((2.2,-2,2),(1.2,0,.3),12,(.45,.75,.85),1.);dolly(t,d,(.75,-1.75,.95),(.9,-1.45,.82),(1.24,-.2,.38),None,45,1.3,1.6)
def mirror(t,d,zoom=0):
    """เงาในน้ำ: เห็นเรือ ตะเกียง ลุง แต่ไม่เห็นเมฆ"""
    nightset();world((.012,.02,.035),1.);area((-3,-6,6),(0,0,1),160,(.45,.65,.95),4)
    for o in list(bpy.data.objects):
        if o.name.startswith('wat'): bpy.data.objects.remove(o)
    w=mat('#0b1a22',.015,0,sp=1,k_='calm');b=w.node_tree.nodes['Principled BSDF'];[w.node_tree.links.remove(x) for x in list(b.inputs['Normal'].links)];b.inputs['IOR'].default_value=2.6;fin(new('wat',[(-70,-14,0),(70,-14,0),(70,45,0),(-70,45,0)],[(0,1,2,3)]),w,None,0)
    e=boat((0,0,0),.06);lights(e,60,0);before=set(bpy.data.objects);m=MEK(e,t,'shock',(.1,.9),x=-1.0,rz=.0);lap(m)
    for o in set(bpy.data.objects)-before: o.visible_glossy=False
    UNC(e,t,'sad',(-.6,.4),row=0);L=[fill((1.6,-2.4,2.6),30),fill((-1.,-2.0,1.5),10)]
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.visible_glossy=False
    dolly(t,d,(.2,-8.2,2.3) if not zoom else (-.6,-5.6,1.9),(.2,-7.4,2.2) if not zoom else (-.8,-4.8,1.8),(.2,-.5,.35) if not zoom else (-.9,-.4,.22),None,46)
def storm(t,d,v=0):
    world((.03,.06,.09),.8);sky();water('#0c1c22',.12);bank(lit=0);mist(4,'#54707a',.12,4,1.6);fl=1 if (t*1.7)%1<.07 else 0;sun((45,0,30),.7+6*fl,(.6,.75,1),.1);r=random.Random(int(t*12));rm=mat('#9fb9c6',.2,0,.5)
    for i in range(90): x,y,z=r.uniform(-6,6),r.uniform(-4,4),r.uniform(0,5);tube([(x,y,z),(x+.06,y,z+.55)],.006,rm,None,0,4,False)
    for i in range(14): a=r.uniform(-4,4);ball((a,r.uniform(-2,2),.02),(.10,.07,.015),mat('#8fb0bb',.1,0),None,0,10)
    e=boat((.9,.9,.10+.06*S_(t*3)),.35,3.3,PI*.86+.05*S_(t*2.5))
    if v!=2:
        u=chuen((-.9,-.35,-.28+.05*S_(t*3)),.35);u.hd.set('shock' if v==0 else 'sad',look=(-.6,.1),t=t,talk=.7 if v==0 else 0);u.arm(1,(.55,-.25,.62),(.45,-.62,.95),'open',(2.6,0,0));u.arm(-1,(-.55,-.35,.60),(-.75,-.75,.78),'open' if v==0 else 'hold',(2.2,0,-.4))
    lantern((-1.95+.2*v,-.75,.16+.05*S_(t*3.3)),None,60);fill((-1.2,-2.2,1.8),22);dolly(t,d,(-1.6,-5.4,1.5),(-1.5,-4.7,1.35),(-.35,0,.55),None,45) if v!=2 else dolly(t,d,(-1.7,-3.4,1.0),(-1.55,-2.6,.75),(-1.55,-.7,.18),None,45)
# ---------- ขึ้นฝั่ง
def land(t,d,st=0,who='w',mk=0,tk=0):
    """ครอบครัวบนท่า หันหลังให้เรา"""
    world((.05,.11,.16),.9);sky();water();treeline();sun((60,0,25),.8,(.42,.62,.95),.2);pier(t,lit=0)
    e=bt(t,0,.03,-.3);lantern((-2.62,-.02,1.52),e,30);k=ez(min(1,t/d));z=.55+.80
    if st==0:   # แม่วางรองเท้า
        m=MAE(None,t,.35,'cry',(-.2,.6),.15,0,1,1.00,1.45,talk=tk);m.arm(-1,(-.42,-.24,.22),(-.20,-.50,.02),'open',(0,0,0));m.arm(1,(.42,-.24,.22),(.16,-.50,.02),'open',(0,0,0));PHO(None,t,1.35,'sad',(-.4,.3),-.1,0,z+.04,1.75);sandal((.30,.98,.62),(0,0,.1),1.15)
        fill((.2,-1.3,2.2),22);dolly(t,d,(-.2,-3.0,1.75),(-.05,-2.5,1.6),(.45,1.3,1.35),None,45)
    elif st==1: # แม่หรือพ่อพูด
        w=who=='a';m=MAE(None,t,.2,'cry',(-.5,.1),.35,0,0,z,1.5,talk=tk if w else 0);m.arm(-1,(-.50,-.22,.42),(-.42,-.60,.52),'open',(1.3,0,0));m.arm(1,(.44,-.10,.22),(.30,-.30,.0),'open',(0,0,0));PHO(None,t,1.10,'cry' if not w else 'sad',(-.6,.1),.35,0,z+.04,1.65,talk=0 if w else tk)
        fill((-.3,-.9,2.4),20);q=(.25,1.5,2.18) if w else (1.1,1.6,2.25);dolly(t,d,(q[0]-.8,-1.7,2.2),(q[0]-.7,-1.25,2.2),q,None,46,3,1.8)
    elif st==2: # น้ำก้าวขึ้นฝั่ง
        g=NAM(None,t,-.55+.35*k,'smile',(.5,0),-.9,.0,.25,0,.62+.73*min(1,k*1.3),.55+.75*k);g.arm(1,(.44,-.14,.34),(.46,-.44,.42),'open',(1.2,0,0));g.arm(-1,(-.42,-.04,.22),(-.40,-.12,-.04),'open',(0,0,0));m=MAE(None,t,.95,'cry',(-.6,0),.9,0,0,z,1.5);m.arm(-1,(-.48,-.24,.38),(-.30,-.62,.44),'open',(1.3,0,0));m.arm(1,(.44,-.10,.22),(.30,-.30,.0),'open',(0,0,0));PHO(None,t,1.75,'sad',(-.6,0),.8,0,z+.04,1.75)
        sandal((.05,1.15,.62),(0,0,.2),1.1);fill((.2,-1.0,2.4),22);dolly(t,d,(-.3,-4.0,1.9),(-.1,-3.4,1.85),(.35,1.3,1.6),None,45)
    else:       # เดินจับมือหายไปในหมอก
        hedge();y=2.6+2.2*k;h=.04*abs(S_(t*5));mist(1,'#7fa3ab',.07,5.6,1.7)   # st 4 = ฉากเปล่า ไว้ละลายคนให้หายไปตอนตัดต่อ
        for fn,x,zz in((MAE,-.75,z),(NAM,.0,z),(PHO,.75,z+.04)) if st==3 else ():
            kw=dict(hold=0) if fn is MAE else dict(down=0,hide=.9) if fn is NAM else {};o=fn(None,t,x,'neutral',(0,0),PI,sit_=0,z=zz+.07+h,y=y,**kw);o.arm(-1,(-.44,-.02,.20),(-.42,-.06,-.10),'open',(0,0,0));o.arm(1,(.44,-.02,.20),(.42,-.06,-.10),'open',(0,0,0))
        area((-3,0,5),(0,5,1.5),55,(.6,.8,.95),4);dolly(t,d,(0,-1.6,2.2),(0,-1.2,2.25),(0,5,1.95),None,46)
# ---------- รุ่งเช้า
def dawnset(t,bad=1,brd=0):
    world((.95,.78,.62),.75);sky(1);water('#5f6a58',.12);mist(5,'#ffe9c4',.12,5,1.6);bank(19,'#7d8356',1,0);sun((62,0,-40),2.4,(1,.74,.46),.06);sun((50,0,30),.9,(.8,.86,1),.3)
def wreck(t):
    e=boat((.6,.0,-.16),-.22,3.3,.30);r=random.Random(9);m=mat('#6c7d3a',.9,.3)
    for i in range(46): a=r.uniform(-2.5,2.5);b=r.uniform(-.35,.35);h=r.uniform(.35,.95);k=r.uniform(-.25,.25);tube(bez((a,b,.0),(a+k*.2,b,h*.6),(a+k,b,h),6),[.016,.016,.014,.011,.007,.002],m,e,0,5)
    return e
def dawn(t,d,v=0):
    dawnset(t)
    if v==0:   # ก้าวขึ้นฝั่ง เห็นเท้า
        k=ez(min(1,t/d));pier(t,0,0,0);[(tube([(x,1.35-.25*(1-k)*i,1.25),(x,1.32-.25*(1-k)*i,.72+(.22*(1-k) if i else 0))],[.075,.06],mat('#b97a4f',.55,.07),None,.008,14),tube([(x*.9,1.40,3.0),(x,1.35-.25*(1-k)*i,1.12)],[.15,.125],mat('#3c3328',.85,.12,k_='cloth'),None,.010,14)) for i,x in enumerate((-.14,.16))];[ball((x,1.22-.25*(1-k)*i,.63+(.22*(1-k) if i else 0)),(.085,.16,.055),mat('#b97a4f',.55,.07),None,.008,20) for i,x in enumerate((-.14,.16))];dolly(t,d,(-.9,-1.7,1.05),(-.75,-1.3,.95),(0,1.25,.75),None,45,2.6,2)
    elif v==1: # โบกมือ
        pier(t,0,0,0);m=mek((0,1.5,1.40),0);m.hd.set('smile' if t<d*.6 else 'shock',look=(0,.1),blink=bl(t),t=t);m.legs(shoe='#b97a4f');m.arm(1,(.52,-.12,.72),(.50,-.22,1.16),'open',(PI+.0,0,.35*S_(t*7) if t<d*.6 else 0));m.arm(-1,(-.42,-.04,.22),(-.40,-.12,-.04),'open',(0,0,0));dolly(t,d,(-.5,-2.7,2.0),(-.3,-2.2,2.05),(.02,1.5,2.05),None,45,3.7,2)
    elif v==2: pier(t,1);treeline('#6f7a44',9);wreck(t);reeds(-3.9,-3.6,20,'#4f5a2c',h=1.6);dolly(t,d,(-2.2,-7.8,2.6),(-1.5,-7.0,2.4),(.1,.8,.7),None,45)
    elif v==3: pier(t,1);wreck(t);dolly(t,d,(-1.6,-4.2,1.7),(-1.1,-3.7,1.5),(.7,0,.25),None,45)
    else:
        pier(t,1);treeline('#6f7a44',9);tube([(0,1.0,-.4),(0,1.0,2.4)],.10,mat('#5d5140',.9,.4,k_='wood'),None,.012,14);f=svg('<rect width="400" height="520" fill="#cdbf9c"/><rect x="26" y="26" width="348" height="380" fill="#8d8671"/><path d="M90,406 q10,-120 110,-120 t110,120 Z" fill="#4b4a3c"/><ellipse cx="200" cy="215" rx="72" ry="84" fill="#9a7458"/><path d="M96,176 L200,84 L304,176 Z" fill="#b59a62"/><path d="M160,205 h26 M214,205 h26" stroke="#2b2019" stroke-width="8"/><path d="M160,246 q40,18 80,0" stroke="#e1dccd" stroke-width="13" fill="none"/><path d="M0,0 L400,90 V0 Z" fill="#fff" opacity=".10"/>'+txt('นายชื่น คนพายเรือ',200,452,40,'#2b2019')+txt('พ.ศ. ๒๕๔๙',200,498,34,'#4b3b2c',wt=500),400,520)
        o=box((0,.86,1.75),(.66,.05,.86),mat('#4a3523'),None,.010,.01);q=new('ph',[(-.29,.828,1.37),(.29,.828,1.37),(.29,.828,2.13),(-.29,.828,2.13)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',.6,.05,img=f),None,0)
        for i in range(25): a=-.1+i/24*(PI+.2);ball((-.37*math.cos(a),.80,2.10-.52*S_(a)),(.045,.045,.04),mat(['#b08a3c','#a9793a','#c2b38a'][i%3],.9,.3),None,.004,12)
        fill((-.4,-1.2,2.4),14,(1,.9,.75));z=.25 if v==5 else 0;dolly(t,d,(-.35,-1.8+z*2.4,1.85),(-.2,-1.35+z*2.4,1.75),(0,.85,1.62-z*.55),None,45)
def dmek(t,d,md='sad',**k):
    dawnset(t);treeline('#6f7a44',9);pier(t,1);m=mek((0,1.5,1.40),.15);m.hd.set(md,look=(.2,.2),blink=bl(t),t=t,**k);m.legs(shoe='#b97a4f');[m.arm(s,(s*.42,-.04,.22),(s*.40,-.12,-.04),'open',(0,0,0)) for s in(-1,1)];dolly(t,d,(-.6,-1.6,2.1),(-.45,-1.1,2.12),(0,1.5,2.12),None,45,3,1.8)
def last(t,d,v=0,tk=0):
    """คืนสุดท้าย: เมฆยืนเรียกจากฝั่ง"""
    world((.05,.11,.16),.9);sky();water();bank(26,lit=0);mist(6,'#7fa3ab',.16,5 if v!=3 else 12,1.9);sun((58,0,-155),.5,(.5,.72,1),.05);k=ez(min(1,t/d))
    for i in range(9): box((-.2+.02*(i%3),-4.2+i*.42,.52),(2.4,.37,.07),mat('#5f5a4c',.85,.35,k_='woodx'),None,.010,.02)
    e=boat((1.2-.8*k if v!=3 else .7,11-3*k if v!=3 else 8.8,0),.15);tube([(-2.95,0,.75),(-2.95,0,1.75),(-2.65,0,1.85)],.028,mat(DK),e,.008,8);lantern((-2.62,-.02,1.52),e,160);v!=3 and UNC(e,t)
    if v<2: m=mek((-.35,-2.0,1.40),PI-.15);m.hd.set('neutral');m.legs(shoe='#b97a4f');[m.arm(s,(s*.42,-.04,.22),(s*.40,-.12,-.04),'open',(0,0,0)) for s in(-1,1)];area((-2,-5,4),(-.3,-2,1.6),30,(.5,.7,.9),1.5);dolly(t,d,(.9,-7.2,2.3),(.7,-6.4,2.25),(.1,0,1.75),None,45) if v==0 else dolly(t,d,(.5,-4.6,2.3),(.4,-4.0,2.3),(.4,6,1.5),None,50)
    elif v==3:
        e2=UNC(e,t,'sad' if t<1.6 else 'cry' if t<3 else 'happy' if t>4.2 else 'smile',(-.5,.1) if t<1.3 else (-.9,-.1),row=0);fill((2.2,6.0,2.6),30);dolly(t,d,(2.0,5.3,2.05),(2.25,6.0,2.12),(3.16,8.8,2.14),None,46,3.1,2)
def shirt(t,d): home(t,up=0);m=0;e=None;drops(t,None,-1.45,10);dolly(t,d,(-2.0,-2.1,1.15),(-1.9,-1.8,1.05),(-1.50,0,.72),None,46,2.0,1.8)
def sleepy(t,d): home(t,mk='neutral',look=(0,.6),up=0);world((.05+.9*ez(t/d),.11+.6*ez(t/d),.16+.3*ez(t/d)),.9+.6*ez(t/d));dolly(t,d,(-2.1,-2.9,1.55),(-2.0,-2.6,1.5),(-1.45,0,1.28),None,45,2.7,1.8)
Z=dict(
a01=lambda t,d,m:wide(t,d,p0=(-2.6,-12,2.9),p1=(-2.1,-10,2.4)),a02=lambda t,d,m:cmek(t,d,'neutral',(.75,0),nam=1),a03=lambda t,d,m:wide(t,d,nam=1,p0=(2.2,-7.4,1.9),p1=(2.0,-6.6,1.85),q=(.9,0,1.3),re=0),a04=lambda t,d,m:cunc(t,d,'neutral',(-.7,0),m),
b01=lambda t,d,m:(home(t),dolly(t,d,(-1.4,-9.2,2.7),(-1.0,-8.0,2.3),(-.1,.8,1.5),None,45)),b02=lambda t,d,m:f5(t,d,m),b03=lambda t,d,m:dawn_bridge(t,d),b04=lambda t,d,m:far(t,d),b05=lambda t,d,m:cunc(t,d),b06=lambda t,d,m:chome(t,d,'m'),b07=lambda t,d,m:cboard(t,d),
b08=lambda t,d,m:cboard(t,d,0),b09=lambda t,d,m:cboard(t,d,1),b10=lambda t,d,m:cboard(t,d,2),b11=lambda t,d,m:cboard(t,d,-1,0,1),b12=lambda t,d,m:chome(t,d,'m',mk='neutral',look=(.8,-.3),mtalk=m),b13=lambda t,d,m:chome(t,d,'u',utalk=m,ulook=(.6,.4)),b14=lambda t,d,m:chome(t,d,'w'),b15=lambda t,d,m:chome(t,d,'m',mk='sad',look=(.3,.4)),
c01=lambda t,d,m:wide(t,d,par=0,p0=(-3.2,-8.6,2.3),p1=(-2.6,-7.8,2.1)),c02=lambda t,d,m:shirt(t,d),c03=lambda t,d,m:chome(t,d,'m',look=(0,.7)),c04=lambda t,d,m:cpar(t,d),c05=lambda t,d,m:wai(t,d),c06=lambda t,d,m:cmek(t,d,'sad',(0,-.4),par=0,rz=.1),c07=lambda t,d,m:sleepy(t,d),c08=lambda t,d,m:chome(t,d,'w',look=(.8,-.2)),c09=lambda t,d,m:chome(t,d,'u',un='smile',utalk=m),
d01=lambda t,d,m:wide(t,d,par=0,p0=(-.5,-13,3.4),p1=(-.3,-11.5,3.0),q=(0,2,2.2)),d02=lambda t,d,m:far(t,d),d03=lambda t,d,m:far(t,d,1),d04=lambda t,d,m:cshoe(t,d),d05=lambda t,d,m:cmek(t,d,'neutral',(.8,.1),m,pt=1),d06=lambda t,d,m:cmek(t,d,'neutral',(.9,-.2),m),d07=lambda t,d,m:cunc(t,d,'tired',(-.5,.2),m),d08=lambda t,d,m:wide(t,d),d09=lambda t,d,m:drip(t,d),d10=lambda t,d,m:cmek(t,d,'shock',(.2,-.7),eye=0) if 0 else cmek(t,d,'neutral',(.1,-.8)),
e01=lambda t,d,m:cmek(t,d,'neutral',(.8,0),pt=1),e02=lambda t,d,m:cpar(t,d),e03=lambda t,d,m:cnam(t,d,look=(0,.6),down=(.42,.42),hide=.9,p0=(1.0,-3.4,1.3),p1=(1.2,-2.7,1.25)),e04=lambda t,d,m:wide(t,d,nam=1,p0=(3.4,-5.6,1.7),p1=(3.1,-4.9,1.65),q=(1.3,0,1.2),re=0),e05=lambda t,d,m:cfoot(t,d),e06=lambda t,d,m:cunc(t,d,'angry',(-.6,0),m,p0=(1.9,-2.7,2.05),p1=(2.05,-2.2,2.07)),e07=lambda t,d,m:cmek(t,d,'shock',(0,0),p0=(-2.1,-2.7,1.46),p1=(-1.95,-2.2,1.44),q=(-1.65,0,1.36)),e08=lambda t,d,m:cmek(t,d,'shock',(.95,0),nam=1,hd=.25+.45*ez(t/d)),e09=lambda t,d,m:cnam(t,d,'neutral',(0,-.1),(.42,.04)),e10=lambda t,d,m:cmek(t,d,'shock',(.9,0),nam=1,p0=(-2.5,-2.5,1.45),p1=(-2.3,-2.1,1.42)),e11=lambda t,d,m:cnam(t,d,'sad',(-.3,0),(.04,.0),m,.25),e12=lambda t,d,m:cmek(t,d,'shock',(.9,0),p0=(-2.1,-2.3,1.44),p1=(-2.0,-1.95,1.42),q=(-1.66,0,1.38)),e13=lambda t,d,m:cmek(t,d,'shock',(.9,0),m,nam=1),e14=lambda t,d,m:cnam(t,d,'sad',(-.4,.2),(.05,.1),m,.25),e15=lambda t,d,m:cshoe(t,d),e16=lambda t,d,m:cfoot(t,d),e17=lambda t,d,m:cmek(t,d,'sad',(.6,.2)),
f01=lambda t,d,m:cpar(t,d,mo=('cry','sad')),f02=lambda t,d,m:land(t,d,0),f03=lambda t,d,m:land(t,d,1,'a',0,m),f04=lambda t,d,m:land(t,d,1,'b',0,m),f05=lambda t,d,m:cnam(t,d,'smile',(0,0),(.05,-.02),0,.2),f06=lambda t,d,m:land(t,d,2),f07=lambda t,d,m:land(t,d,3),f07b=lambda t,d,m:land(t,d,4),f08=lambda t,d,m:chome(t,d,'m',look=(.5,-.4)),f09=lambda t,d,m:cboard(t,d,1),f10=lambda t,d,m:chome(t,d,'m',mk='shock',look=(.8,-.3),mtalk=m),f11=lambda t,d,m:chome(t,d,'u',un='cry',ulook=(-.5,.3)),f12=lambda t,d,m:chome(t,d,'u',un='sad',utalk=m,ulook=(-.1,.5)),f13=lambda t,d,m:chome(t,d,'u',un='cry',utalk=m,ulook=(-.6,.3)),
g01=lambda t,d,m:cboard(t,d,-1,0,0,20+30*ez(t/d)),g02=lambda t,d,m:cboard(t,d,-1,.55*ez(t/d),1,60),g03=lambda t,d,m:cboard(t,d,-1,min(1,.55+.6*ez(t/d*1.5)),1,75),g04=lambda t,d,m:chome(t,d,'m',mk='shock',look=(-.2,.9)),g05=lambda t,d,m:mirror(t,d),g06=lambda t,d,m:mirror(t,d,1),g07=lambda t,d,m:cmek(t,d,'sad',(0,0),par=0,p0=(-2.1,-2.5,1.46),p1=(-1.95,-2.0,1.44),q=(-1.66,0,1.38)),g08=lambda t,d,m:storm(t,d,0),g09=lambda t,d,m:storm(t,d,2),g10=lambda t,d,m:shirt(t,d),g11=lambda t,d,m:chome(t,d,'m',mk='cry',look=(.1,.1)),
h01=lambda t,d,m:chome(t,d,'u',un='sad',utalk=m,ulook=(-.2,.6)),h02=lambda t,d,m:chome(t,d,'u',un='cry',utalk=m,ulook=(-.6,.3)),h03=lambda t,d,m:(home(t,un='cry',utalk=m,mk='sad',look=(.8,-.3)),dolly(t,d,(-.9,-4.6,1.8),(-.7,-4.0,1.75),(-.3,.7,1.4),None,45)),h04=lambda t,d,m:chome(t,d,'m',mk='sad',look=(.7,-.3)),h05=lambda t,d,m:chome(t,d,'m',mk='smile',look=(.8,-.3),mtalk=m),h06=lambda t,d,m:chome(t,d,'w',un='cry',mk='sad',look=(.8,-.3)),h07=lambda t,d,m:(home(t,un='cry',utalk=m,ulook=(-.6,.2)),dolly(t,d,(.0,-1.6,1.72),(.1,-1.2,1.70),(.52,1.1,1.56),None,44,2.7,1.8)),h08=lambda t,d,m:(home(t,un='cry',utalk=m,ulook=(-.6,.2)),dolly(t,d,(.1,-1.2,1.70),(.2,-.9,1.69),(.52,1.1,1.58),None,44,2.4,1.8)),
i01=lambda t,d,m:dawn(t,d,0),i02=lambda t,d,m:dawn(t,d,1),i03=lambda t,d,m:dawn(t,d,2),i04=lambda t,d,m:dawn(t,d,3),i05=lambda t,d,m:dawn(t,d,4),i06=lambda t,d,m:dawn(t,d,4),i07=lambda t,d,m:dawn(t,d,5),i08=lambda t,d,m:dmek(t,d,'sad'),i09=lambda t,d,m:dmek(t,d,'cry'),i10=lambda t,d,m:last(t,d,0),i11=lambda t,d,m:last(t,d,1),i12=lambda t,d,m:shout(t,d,0),i13=lambda t,d,m:shout(t,d,1,m),z1=lambda t,d,m:last(t,d,3))
def dawn_bridge(t,d):
    dawnset(t);m=mat('#8f8b80',.8,.2)
    for i in range(9): x=-16+i*4;box((x,13,1.6),(.6,1.6,4.2),m,None,.01,.05)
    box((0,13,3.9),(60,2.2,.5),m,None,.012,.05);[box((x,11.95,4.5),(.1,.1,.8),m,None,0,0) for x in range(-20,21,2)];box((0,11.95,4.9),(60,.10,.10),m,None,0,0);x=-7+2.5*t;c=mat('#b8483a',.4,.1);box((x,12.6,4.75),(2.2,1.,.7),c,None,.012,.2);box((x-.1,12.6,5.25),(1.3,.9,.5),mat('#2b333c',.3),None,.010,.15)
    e=boat((-1.2,-.6,0),.2);dolly(t,d,(-2.,-8.6,2.2),(-1.6,-8.2,2.4),(0,4,2.4),None,45)
def wai(t,d):
    base(t);e=bt(t);k=ez(min(1,t*1.3));m=MEK(e,t,'smile' if t<d*.55 else 'sad',(.7,.1),rz=.35);[m.arm(s,(s*.40,-.24,.34),(s*.035,-.46,.44+.16*k),'open',(PI,0,0)) for s in(-1,1)];MAE(e,t,md='tired',look=(.4,-.1),rz=.4);PHO(e,t,md='tired',look=(.5,-.1));lantern((-2.55,-.55,.95),e,20);fill((-.4,-2.2,1.8),13);dolly(t,d,(-1.2,-4.3,1.6),(-1.0,-3.8,1.55),(-.9,0,1.15),None,45)
globals().update(Z)

def shout(t,d,v,tk=0):
    world((.05,.11,.16),.9);sky();water();treeline();mist(2,'#6f929a',.08,5,1.4);sun((60,0,25),.8,(.42,.62,.95),.2);pier(t,1);m=mek((0,1.5,1.40),.12);m.legs(shoe='#b97a4f')
    m.hd.set('sad' if not v else 'cry',look=(.1,-.1),talk=max(tk,.9) if v and .1<t<d-1 else 0,blink=1 if not v and t>d*.5 else 0,t=t);m.hd.e.rotation_euler=(-.10*v-.05*(1-v)*ez(t/d),0,0)
    if v: [m.arm(q,(q*.62,-.22,.66),(q*.44,-.52,.86),'open',(PI*.94,0,q*-.5)) for q in(-1,1)]
    else: [m.arm(q,(q*.42,-.04,.22),(q*.40,-.12,-.04),'fist',(0,0,0)) for q in(-1,1)]
    fill((-.8,-.6,2.5),26);area((1.5,-2,3),(0,1.5,2),22,(.5,.75,.95),1.2);dolly(t,d,(-.5,-1.9,2.1),(-.35,-1.3,2.12),(0,1.5,2.08),None,45,3,1.9)
globals().update(Z)

def chb(t,d,m): wide(1.,3,p0=(-1.2,-12.5,1.9),p1=(-1.2,-12.5,1.9),q=(.3,0,2.75),ln=50)
def chp(t,d,m):
    nightset();lantern((0,-.6,1.9),None,20).scale=(3.2,)*3;reeds(-1.3,.5,20,h=3.2);reeds(1.5,.8,18,h=2.8,seed=5);cam((0,-5.2,1.75),(0,0,1.95),44)
