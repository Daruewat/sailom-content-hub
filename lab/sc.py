from cast3 import *
import t3
W_='#8a5a34';W2='#b57b48';W3='#5d3a24'
E=lambda t:max(0,min(1,t))
ez=lambda t:(lambda x:x*x*(3-2*x))(E(t))
def pop(t): t=E(t);return 1+2.7*(t-1)**3+1.7*(t-1)**2 if t<1 else 1
def palm(x,y,s=1.,z=0):
    tube([(x,y,z-1),(x+.15*s,y,z+1.2*s),(x+.05*s,y,z+2.6*s)],[.13*s,.10*s,.08*s],mat('#8a6a4a'),None,.012);m=mat('#3f9a4a',.8,.2)
    for i in range(9): a=i*.698+x;d=Vector((math.cos(a),math.sin(a)*.8,0));p=Vector((x+.05*s,y,z+2.6*s));P=bez(tuple(p),tuple(p+d*.7*s+Vector((0,0,.45*s))),tuple(p+d*1.35*s+Vector((0,0,-.35*s))),7);tube(P,[.05,.16*s,.19*s,.18*s,.14*s,.08*s,.01],m,None,.010,6)
def bush(x,y,z,r,c='#4aa556'):
    rr=random.Random(int(x*91+y*7))
    for i in range(6): ball((x+rr.uniform(-1,1)*r,y+rr.uniform(-.3,.3)*r,z+rr.uniform(0,.55)*r),r*rr.uniform(.5,.75),mat(c,.85,.22),None,.014,16)
def house(x,y,c,rc,z=-1):
    box((x,y,z+1.1),(2.2,1.6,2.2),mat(c,.85,.12));V=[(-1.4,-1.1,0),(1.4,-1.1,0),(1.4,1.1,0),(-1.4,1.1,0),(-1.1,0,1),(1.1,0,1)];o=new('roof',V,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)]);o.location=(x,y,z+2.2);fin(o,mat(rc,.8,.15),None,.02,False);box((x-.45,y-.82,z+.75),(.6,.06,1.4),mat(W_));box((x+.5,y-.82,z+1.25),(.65,.06,.65),mat('#bfe4ee',.3))
def street():
    world((.62,.82,1),.85);sun((50,10,-38),3.4)
    sky=svg('<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fb4e6"/><stop offset="1" stop-color="#d8f1f3"/></linearGradient></defs><rect width="1024" height="768" fill="url(#s)"/><g fill="#fff" opacity=".92">'+''.join(f'<g transform="translate({x} {y}) scale({s})"><circle r="40"/><circle cx="48" cy="-18" r="52"/><circle cx="104" cy="4" r="40"/><rect x="-30" y="0" width="165" height="42" rx="20"/></g>' for x,y,s in((90,250,1),(420,160,.7),(690,300,1.1),(860,120,.6)))+'</g>',1024,768)
    q=new('sky',[(-24,26,-3),(24,26,-3),(24,26,24),(-24,26,24)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',1,0,1.0,img=sky),None,0)
    g=new('g',[(-30,-8,-1.06),(30,-8,-1.06),(30,30,-1.06),(-30,30,-1.06)],[(0,1,2,3)]);fin(g,mat('#8dc063',.95,.2),None,0)
    r=new('r',[(-1.5,-8,-1.05),(1.5,-8,-1.05),(1.5,30,-1.05),(-1.5,30,-1.05)],[(0,1,2,3)]);fin(r,mat('#d8c39a',.95,.18),None,0)
def shop():
    """ร้านโชห่วย เคาน์เตอร์อยู่ที่ y=0 ป้าอยู่หลังร้าน"""
    for i in range(9): box((-2.4+i*.6,2.0,.8),(.58,.08,3.8),mat([W2,'#a96f40','#bd8450'][i%3],.85,.18),None,.006,.01)
    box((0,0,-.52),(4.6,.62,1.0),mat('#4fa79a',.8,.12));box((0,-.03,.03),(4.8,.80,.09),mat(W2,.6,.15))
    for i in range(7): box((-1.95+i*.65,-.325,-.52),(.5,.03,.75),mat('#3d8f84',.8,.12),None,.008,.02)
    lamp((.2,.75,2.0),26,(1,.86,.66),.4)
    CL=['#e2483d','#f2b632','#3d8fd1','#6cb84d','#f08bb0','#8b62c9','#f28b3a']
    for r in range(3):
        z=.55+r*.62;box((0,1.72,z-.04),(4.8,.42,.06),mat(W3,.7,.15));rr=random.Random(r)
        for i in range(17):
            x=-2.25+i*.28;c=CL[rr.randrange(7)]
            if rr.random()<.5: tube([(x,1.65,z),(x,1.65,z+.30)],.095,mat(c,.45,.05,sp=.5),None,.008,14);tube([(x,1.65,z+.30),(x,1.65,z+.35)],.07,mat('#f4ead8'),None,.006,12)
            else: box((x,1.65,z+.17),(.2,.14,.32),mat(c,.7,.08),None,.008,.02);box((x,1.575,z+.17),(.14,.02,.12),mat('#fff3d6'),None,0,.0)
    for i in range(11): x=-2.2+i*.44;c=CL[i*3%7];box((x,.05,2.0-.09*(i%2)),(.30,.05,.46),mat(c,.35,.05,sp=.7),None,.008,.04,(0,.05*(-1)**i,0));tube([(x,.05,2.2),(x,.05,2.5)],.008,mat('#ddd'),None,0,6)
    for k,(x,c) in enumerate(((-1.75,'#e9724c'),(-1.42,'#f3c33b'),(1.75,'#7cc4a0'))): tube([(x,-.05,.08),(x,-.05,.50)],[.155,.155],mat('#d8eef0',.15,0,sp=.9),None,.008,20);ball((x,-.05,.27),(.13,.13,.17),mat(c,.6,.3),None,0,16);tube([(x,-.05,.50),(x,-.05,.57)],.13,mat('#d23b33',.4),None,.008,20)
    sign((0,-.45,2.78),(3.6,.10,.62),'<rect width="1160" height="200" fill="#ffd34a"/><rect x="12" y="12" width="1136" height="176" fill="none" stroke="#b93027" stroke-width="10"/>'+txt('ร้านป้าแจ๋ว',580,142,140,'#b93027'),1160,200)
    m1,m2=mat('#e85a4f',.7,.12),mat('#fff4e0',.7,.1)
    for i in range(12): x=-2.42+i*.44;o=new('aw',[(x-.22,.3,2.5),(x+.22,.3,2.5),(x+.22,-.9,2.18),(x-.22,-.9,2.18),(x+.22,-.92,1.98),(x-.22,-.92,1.98)],[(0,1,2,3),(3,2,4,5)]);fin(o,m1 if i%2 else m2,None,.008,False)
def egg(p,par=None): return ball(p,(.075,.075,.098),mat('#f6dcc0',.5,.05,sp=.4),par,.008,20,lambda x,y,z:(x*(1-.12*z),y*(1-.12*z),z))
# ---------- ฉาก (t วินาที, d ความยาว, tk ความดัง 0-1)
def c1(t,d,tk):                     # ต้นขอเซ็น
    street();shop();area((.6,-3.2,1.8),(0,0,1),45,(1,.93,.84),2);palm(-3.4,6);house(3.6,8,'#f0d9a8','#c2553f');bush(-2.6,4.5,-1,1)
    n=math.sin(t*5)*.02;m=ton((-.52,-1.0,-.05),.42,look=(.35,-.1));m.chest.rotation_euler=(.03,n,0);m.hd.e.rotation_euler=(-.03+.05*tk,.10*math.sin(t*3),.12)
    m.hd.set('smile',talk=tk,blink=1 if .9<t<1.0 else 0);u=pop(t*2.6-.3);m.arm(-1,(-.62,-.12,.42-.1*(1-u)),(-.52,-.44,.22+.62*u),'hold',(math.pi*.97,0,0));m.arm(1,(.5,.05,.3),(.42,-.15,.05),'open');egg((-.50,-.53,.22+.62*u+.17),m.chest);m.legs()
    p=pa((.78,.72,.02),-.30);p.hd.e.rotation_euler=(0,0,-.30);p.hd.set('tired',look=(-.7,.1));p.arm(1,(.55,-.1,.3),(.42,-.4,.1),'fist',(math.pi*.5,0,0));p.arm(-1,(-.55,-.1,.3),(-.42,-.4,.1),'fist',(math.pi*.5,0,0))
    k=ez(t/d);cam((-.28,-5.0+.35*k,1.0),(-.12,0,.88),40,None)
def c2(t,d,tk):                     # ป้ายิ้มเจ้าเล่ห์
    street();shop();area((.3,-2.6,1.6),(0,.6,1),45,(1,.93,.84),1.5);p=pa((0,.62,.0),0);p.hd.e.rotation_euler=(.06,.06*math.sin(t*2.4),-.05);p.hd.set('sly',talk=tk,look=(-.1+.5*math.sin(t*2),0));u=pop((t-d*.45)*3)
    p.arm(1,(.58,-.18,.34),(.42,-.55,.30),'hold',(math.pi*.7,0,0));p.arm(-1,(-.58,-.18,.34),(-.42,-.55,.30),'hold',(math.pi*.7,0,0))
    o=box((0,-.05,.05+.33*max(.0,u)),(1.05,.16,.62*max(.02,u)),mat('#7b2d26',.6,.12),None,.012,.03,(-.12,0,0));sign((0,-.145,.05+.34*max(0,u)),(.8,.012,.36*max(.02,u)),'<rect width="800" height="360" fill="#fff2cf"/>'+txt('สมุดเซ็น',400,175,150,'#7b2d26')+txt('(เล่มที่ 9)',400,300,90,'#c0392b'),800,360,(-.12,0,0),0,None,.006)
    k=ez(t/d);cam((.12,-3.25+.55*k,1.12-.03*k),(0,.55,.98+.08*k),46)
def paper(u):
    f=svg('<rect width="256" height="1024" fill="#fff8e2"/>'+''.join(f'<path d="M20,{y} h{120+(y*37)%90}" stroke="#4a5a88" stroke-width="7" opacity=".8"/>'+txt('ไข่ 1' if y%3 else 'มาม่า',34,y-10,26,'#33406b',a='start',wt=600)+f'<path d="M205,{y-8} q12,-14 26,2" stroke="#d3362b" stroke-width="5" fill="none"/>' for y in range(44,1024,44)),256,1024)
    L=22*u;V=[];uv=[];n=70
    for i in range(n+1):
        s=L*i/n;y=-1.0+s;z=.09 if s<.0 else max(-1.03,.09-3.2*s*s)+.02*math.sin(s*6);x=.25*math.sin(max(0,s-1)*.42)*min(1,s*.3)
        for q in(-1,1): V.append((x+q*.33,y,z));uv.append((.5+.5*q,-s*.36))
    o=new('pp',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],uv);fin(o,mat('#fff',.9,.04,img=f),None,0);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.012
    if L<21.5: y=-1+L;tube([(.25*math.sin(max(0,L-1)*.42)-.33,y,-.88),(.25*math.sin(max(0,L-1)*.42)+.33,y,-.88)],.15*(1-u*.55)+.03,mat('#fff8e2'),None,.01,16)
def c3(t,d,tk):                     # สมุดยาวไปถึงปากซอย
    street();[palm(x,y,s) for x,y,s in((-3.2,3,1),(3.4,6,1.1),(-3.6,11,1.2),(3.8,15,1.2),(-4,20,1.3))];house(-4.6,7,'#cfe3c4','#8a4b3a');house(4.7,10,'#f0d9a8','#c2553f');house(-5,15,'#f3c6b0','#4a7a8c');house(5,20,'#d8d0ea','#a34f3f')
    for x,y in((-2.2,2),(2.3,3.6),(-2.4,8.5),(2.5,12),(-2.6,13),(2.6,17)): bush(x,y,-1,.55)
    u=ez((t-.12)/1.5);paper(max(.03,u))
    m=ton((-.78,.45,-.02),math.pi-.35);m.legs();m.chest.rotation_euler=(-.10*u,0,0);m.hd.e.rotation_euler=(-.05,.0,.35*u);m.hd.set('shock');m.arm(1,(.52,.02,.36),(.60,-.12,.62+.1*math.sin(t*14)*.3),'open',(math.pi,0,0));m.arm(-1,(-.50,.02,.3),(-.42,-.05,.0),'open')
    p=pa((.98,.30,0),math.pi+.25);p.chest.rotation_euler=(-.12,0,0);p.hd.e.rotation_euler=(0,0,-.75);p.hd.set('angry',talk=tk);p.arm(-1,(-.62,-.22,.70),(-.62,-.70,.92),'point',(math.pi*.62,0,0));p.arm(1,(.62,.1,.38),(.36,-.05,.12),'fist',(0,0,0))
    k=ez(t/d);cam((.05,-3.1-.6*k,1.75+.65*k),(0,3.5,.35),30,None,.01*math.sin(t*40)*(1-u))
def c4(t,d,tk):                     # ต้นช็อก
    street();[palm(x,y) for x,y in((-2.6,5),(2.9,7))];house(2.9,9,'#f0d9a8','#c2553f');bush(-1.6,3.4,-1,1);sh=.012*math.sin(t*38)
    m=ton((sh,0,0),0);m.hd.e.rotation_euler=(.03,sh*2,.0);m.hd.set('shock',talk=.25+.75*tk);[m.arm(s,(s*.60,-.10,.62),(s*.47,-.26,1.02),'open',(math.pi,0,s*.4)) for s in(-1,1)];m.hd.e.scale=(1,1,1+.10*pop(t*5)-.0)
    k=pop(t*3.2);cam((0,-3.3+.95*k,1.02),(0,0,1.03),44)
def kitchen(cool=1):
    world((.34,.46,.72),.42);area((-3.2,-.6,2.6),(0,0,.4),150,(.62,.78,1),1.6);area((2.4,-2.6,1.8),(0,0,.7),22,(1,.72,.48),1.2)
    w=mat('#6f86a8',.9,.12);box((0,2.3,1),(9,.1,6),w,None,0,0);box((0,0,-1.05),(9,8,.1),mat('#6b4a38',.8,.2),None,0,0);box((0,2.2,-.55),(9,.08,1.0),mat('#dfe6ee',.8,.1),None,.01)
    box((-1.25,2.2,1.55),(1.7,.1,1.7),mat('#f1ede2'));box((-1.25,2.14,1.55),(1.5,.06,1.5),mat('#a9c9ee',.6,0,1.1),None,0);box((-1.25,2.1,1.55),(.06,.06,1.5),mat('#f1ede2'),None,.006);box((-1.25,2.1,1.55),(1.5,.06,.06),mat('#f1ede2'),None,.006)
    rr=random.Random(3)
    for i in range(16): x=-1.95+rr.random()*1.4;z=.95+rr.random()*1.2;tube([(x,2.07,z),(x+.01,2.07,z-.10-.1*rr.random())],.008,mat('#e8f4ff',.3,0,1.2),None,0,6)
    sign((.85,2.2,1.75),(.72,.06,.9),'<rect width="360" height="450" fill="#e8d2b0"/><rect x="24" y="24" width="312" height="402" fill="#f7c9b0"/><circle cx="135" cy="205" r="52" fill="#f0c39d"/><path d="M80,200 q55,-95 110,0 q-55,-30 -110,0" fill="#2b1c1a"/><circle cx="228" cy="215" r="50" fill="#f3cbab"/><path d="M172,280 q-6,-140 56,-140 q62,0 56,140 q-14,-90 -56,-92 q-42,2 -56,92" fill="#5a2f22"/><path d="M70,426 q0,-150 66,-150 q66,0 66,150 Z" fill="#d59a2f"/><path d="M165,426 q0,-145 64,-145 q64,0 64,145 Z" fill="#c9576a"/><path d="M180,110 c-20,-30 -60,0 0,40 c60,-40 20,-70 0,-40" fill="#d8453e"/>',360,450)
    box((0,-.55,-.02),(3.6,1.25,.10),mat('#a8713f',.55,.2));[box((x,-.1,-.55),(.12,.12,1.0),mat('#8a5a34')) for x in(-1.6,1.6)]
def mug(p,c,t,g=1):
    x,y,z=p;tube([(x,y,z),(x,y,z+.02),(x,y,z+.25),(x,y,z+.26)],[.10,.115,.125,.125],mat(c,.35,.05,sp=.6),None,.009,22);ball((x,y,z+.255),(.105,.105,.012),mat('#4b2615',.25,0),None,0,20);tube([(x+.115+.075*math.sin(a),y,z+.13-.075*math.cos(a)) for a in [i*math.pi/8 for i in range(9)]],.020,mat(c,.35,.05),None,.007,10)
    if g:
        for k in range(2): P=[(x+(k-.5)*.09+.022*math.sin(i*.9+t*3+k*2),y,z+.30+i*.055) for i in range(8)];tube(P,[.003,.010,.015,.018,.019,.016,.010,.002],mat('#dfe9f5',1,0,.25,alpha=.13),None,0,8)
def s1(t,d,tk):
    kitchen();m=nat((-.50,.25,.02),.10);m.hd.e.rotation_euler=(.13,-.05,.30+.12*ez(t/d));m.hd.set('sad',look=(.75,.35),talk=tk*.8,blink=1 if 1.5<t<1.7 or 3.6<t<3.75 else 0);m.arm(1,(.46,-.30,.18),(.24,-.62,.10),'hold',(math.pi*.55,0,0));m.arm(-1,(-.46,-.30,.18),(-.30,-.60,.08),'hold',(math.pi*.5,0,0))
    mug((-.50,-.72,.03),'#3f7fae',t);mug((.64,-.62,.03),'#e07f8f',t)
    c=mat('#8a5a34',.7,.15);box((.66,.62,.42),(.72,.08,.55),c);box((.66,.35,-.05),(.72,.62,.08),c);[box((.66+x,.64,.0),(.07,.07,1.35),c) for x in(-.33,.33)]
    k=ez(t/d);cam((.0+.25*k,-5.2+.45*k,1.12),(.05+.10*k,.0,.70),40,None)
def s2(t,d,tk):
    kitchen();m=nat((0,.25,.02),0);m.hd.e.rotation_euler=(.10+.04*ez(t/d),-.07,.05);m.hd.set('cry',talk=tk*.7,t=t,look=(.1,.45),blink=1 if 1.9<t<2.1 else 0);m.arm(1,(.46,-.25,.20),(.17,-.62,.30),'hold',(math.pi*.62,0,-.2));m.arm(-1,(-.46,-.25,.20),(-.17,-.62,.30),'hold',(math.pi*.62,0,.2));mug((0,-.76,.22),'#e07f8f',t)
    k=ez(t/d);cam((.1,-3.0+.45*k,1.06),(0,.1,.92),46)
def corridor(me=True):
    world((.25,.30,.34),.35);lamp((0,-1.2,2.1),70,(.85,1,.85),.1);box((0,0,-1.05),(3,9,.1),mat('#8c8f86',.7,.2),None,0,0);[box((x,0,.8),(.1,9,3.8),mat('#b9c0ae',.9,.15),None,0,0) for x in(-1.15,1.15)];box((0,2.4,.8),(3,.1,4),mat('#9aa392'),None,0,0)
def s3cam():
    """ภาพจากกล้องหน้าห้อง: คนที่หน้าเหมือนเรา กำลังไขกุญแจ"""
    corridor();m=nat((0,-1.35,0),.0);m.legs();m.hd.e.rotation_euler=(-.30,0,0);m.hd.set('neutral',look=(0,-.9),eye=0) if 0 else m.hd.set('smile',look=(0,-.75));m.arm(1,(.46,-.25,.25),(.20,-.58,.22),'fist',(math.pi*.5,0,0));m.arm(-1,(-.46,0,.3),(-.40,-.05,.0),'open')
    cam((.25,-3.6,2.35),(0,-1.2,.72),26)
def room(t,light=1,shadow=0,hd=0):
    world((.10,.13,.22),.35);area((-2.4,-2.2,2.4),(0,1,.3),34,(.45,.58,1),1.2);area((1.6,-1.8,1.8),(0,1.2,.4),16,(.75,.85,1),.8);lamp((0,1.75,-.7),16*light,(.8,1,.85),.05)
    for i in range(9): box((-2.0+i*.5,1.25,1.0) if abs(-2.0+i*.5)>.75 else (-2.0+i*.5,1.25,2.45),(.48,.1,4.4) if abs(-2.0+i*.5)>.75 else (.48,.1,1.4),mat(['#5b6f86','#546880','#61758c'][i%3],.9,.18),None,.006,.01)
    box((0,0,-1.06),(8,8,.1),mat('#5a3d2e',.75,.25),None,0,0);w=mat('#8a4a2f',.55,.28);box((0,1.27,.36),(1.36,.09,2.72),w,None,.012,.02);[box((x,1.20,z),(.46,.05,h),mat('#73391f',.55,.25),None,.010,.03) for x in(-.33,.33) for z,h in((-.32,.9),(.98,1.05))]
    [box((x,1.22,.45),(.13,.14,3.0),mat('#d9d3c4',.7,.1)) for x in(-.76,.76)];box((0,1.22,1.94),(1.72,.15,.16),mat('#d9d3c4'),None,.008)
    e=empty((.52,1.13,.32));e.rotation_euler=(0,hd,0);g=mat('#d8a531',.25,.05,sp=1);ball((0,0,0),(.075,.05,.075),g,e,.008,18);tube([(0,-.05,0),(-.10,-.09,0),(-.26,-.09,0)],[.028,.03,.024],g,e,.008,12);box((.50,1.17,.68),(.24,.06,.10),g,None,.008,.02)
    gl=mat('#d8ffe8',1,0,3.2*light);L=[(-.62,-.33),(-.13,.13),(.33,.62)] if shadow else [(-.62,.62)];[box(((a+b)/2,1.20,-.995),(b-a,.04,.035),gl,None,0,0) for a,b in L]
def phone(p,rz,body,rot=(0,0,0),s=1.):
    e=empty(p);e.rotation_euler=rot;e.scale=(s,)*3;box((0,0,0),(.62,.06,1.24),mat('#1b1d26',.3,0,sp=.8),e,.010,.05);f=svg(body,496,992) if isinstance(body,str) and body.startswith('<') else body;q=new('scr',[(-.28,-.034,-.585),(.28,-.034,-.585),(.28,-.034,.585),(-.28,-.034,.585)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',1,0,1.0,img=f),e,0)
    k='#f0c39d';hs=mat(k,.7,.07)
    for i in range(4): z=.10-.17*i;tube([(.42,.05,z),(.40,-.05,z+.01),(.27,-.075,z+.015)],[.075,.072,.055],hs,e,.009,12);ball((.27,-.075,z+.015),.055,hs,e,.009,12)
    tube([(-.46,.06,-.42),(-.42,-.05,-.18),(-.27,-.075,.02)],[.12,.095,.068],hs,e,.010,14);ball((-.27,-.075,.02),.068,hs,e,.010,14);tube([(.44,.06,-.25),(.40,.2,-.8),(.35,.4,-1.6)],[.12,.16,.17],hs,e,.010,14);return e
def h1(t,d,tk):
    room(t,.9,0,0);k=ez(t/d);a=.012*math.sin(t*2.1);cam((a,-3.1+.35*k,.62+a),(0,1.2,.42),34,None,.02*math.sin(t*1.3))
    phone((.24,-1.5,-.30+.02*math.sin(t*2)),0,'<rect width="496" height="992" fill="#22315f"/>'+txt('23:47',248,230,120,'#fff')+txt('พุธ 30 ธ.ค.',248,300,40,'#cdd8ff',wt=500),(-.45,0,.10),.62)
def h2(t,d,tk):
    s=t>d*.55;room(t,1.25,s,0);k=pop(t*2.4);tm=int(t)
    f=svg(f'<image href="file:///tmp/t3/camview.jpg" x="-100" y="150" width="700" height="700" preserveAspectRatio="xMidYMid slice"/><rect width="496" height="150" fill="#0b0f16"/><rect y="800" width="496" height="192" fill="#0b0f16"/>'+txt('กล้องหน้าห้อง',248,95,50,'#fff')+(f'<circle cx="52" cy="196" r="14" fill="#ff3b30"/>' if int(t*2)%2==0 else '')+txt('LIVE',112,210,40,'#fff')+txt(f'23:47:{12+tm:02d}',380,210,36,'#fff',wt=600)+txt('มีคนอยู่หน้าประตู',248,890,46,'#ffd34a'),496,992) if 0 else f'/tmp/t3/scr{int(t*2)%2}.png'
    phone((.06,-1.2,-1.1+1.36*k+.01*math.sin(t*3)),0,f,(-.10,0,.05),.86);cam((0,-3.25,.62),(0,1.2,.42),34,None,.02*math.sin(t*1.3)+.004*math.sin(t*31))
def h3(t,d,tk):
    room(t,1.5,1,-.75*abs(math.sin(min(t,1.9)*8.2))*(1 if t<1.9 else 0));k=ez(t/d);cam((.02,-2.4+.75*k,.45),(.18*k,1.2,.36),36,None,.006*math.sin(t*37))
