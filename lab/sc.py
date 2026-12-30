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
    box((x,y,z+1.1),(2.2,1.6,2.2),mat(c,.85,.14,k_='woodx'));V=[(-1.4,-1.1,0),(1.4,-1.1,0),(1.4,1.1,0),(-1.4,1.1,0),(-1.1,0,1),(1.1,0,1)];o=new('roof',V,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4),(3,2,1,0)]);o.location=(x,y,z+2.2);fin(o,mat(rc,.7,.15,k_='tin'),None,.02,False);box((x-.45,y-.82,z+.75),(.6,.06,1.4),mat(W_));box((x+.5,y-.82,z+1.25),(.65,.06,.65),mat('#bfe4ee',.3))
def street():
    world((.55,.74,1),.55);sun((52,14,-40),4.6,(1,.90,.74),.02);sun((-38,0,20),.9,(1,.80,.62),.2);dapple()
    sky=svg('<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f7fc4"/><stop offset=".62" stop-color="#5fb6e2"/><stop offset="1" stop-color="#bfe3ea"/></linearGradient></defs><rect width="1024" height="768" fill="url(#s)"/><g fill="#fff" opacity=".92">'+''.join(f'<g transform="translate({x} {y}) scale({s})"><circle r="40"/><circle cx="48" cy="-18" r="52"/><circle cx="104" cy="4" r="40"/><rect x="-30" y="0" width="165" height="42" rx="20"/></g>' for x,y,s in((90,250,1),(420,160,.7),(690,300,1.1),(860,120,.6)))+'</g>',1024,768)
    q=new('sky',[(-24,26,-3),(24,26,-3),(24,26,24),(-24,26,24)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#000',1,0,.92,img=sky),None,0)
    g=new('g',[(-30,-8,-1.06),(30,-8,-1.06),(30,30,-1.06),(-30,30,-1.06)],[(0,1,2,3)]);fin(g,mat('#86b85c',.95,.25,k_='cloth'),None,0)
    r=new('r',[(-1.5,-8,-1.05),(1.5,-8,-1.05),(1.5,30,-1.05),(-1.5,30,-1.05)],[(0,1,2,3)]);fin(r,mat('#d8c39a',.95,.18,k_='dirt'),None,0);bits()
def dapple():
    """เงาใบไม้พาดบนพื้นและตัวคน: ใบไม้ลอยอยู่นอกกล้อง"""
    rr=random.Random(11);V=[];F=[];d=Vector((0,0,1));d.rotate(Euler([math.radians(a) for a in(52,14,-40)]));sd=Vector((1,0,0));up=d.cross(sd).normalized();sd=up.cross(d).normalized()
    for i in range(120):
        c=Vector((rr.uniform(-4.5,-1.3) if i%2 else rr.uniform(1.5,4.5),rr.uniform(-3,7),-.9))+d*7;a=rr.uniform(0,6.28);L=rr.uniform(.12,.30);u=sd*math.cos(a)+up*math.sin(a);v=u.cross(d);k=len(V);V+=[tuple(c+u*L),tuple(c+v*L*.42),tuple(c-u*L),tuple(c-v*L*.42)];F.append((k,k+1,k+2,k+3))
    o=new('leaf',V,F);fin(o,mat('#3f9a4a'),None,0);o.visible_camera=False
def bits():
    rr=random.Random(21);g=mat('#5f9e42',.9,.25)
    for i in range(34):
        s_=rr.choice((-1,1));x=s_*(1.5+abs(rr.gauss(0,.35)));y=rr.uniform(-1.8,11);P=[]
        for k in range(4): a=rr.uniform(-.9,.9);h_=rr.uniform(.12,.24);tube([(x+k*.035,y,-1.05),(x+k*.035+a*.05,y,-1.05+h_*.6),(x+k*.035+a*.13,y,-1.05+h_)],[.017,.012,.002],g,None,0,5)
    st=mat('#a99878',.9,.2)
    for i in range(26): ball((rr.uniform(-1.6,1.6),rr.uniform(-1.8,9),-1.04),(rr.uniform(.03,.08),rr.uniform(.03,.07),.025),st,None,.005,9)
def poles():
    c=mat('#a9a396',.8,.15)
    for x,y in((-1.95,4.2),(-1.95,10.5),(-1.95,18)): tube([(x,y,-1.1),(x,y,4.6)],[.09,.07],c,None,.010,12);box((x,y,4.2),(1.1,.08,.09),mat(W3))
    for dx in(-.45,0,.45): P=[(-1.95+dx,-3+i*.95,4.25-.35*math.sin(((i*.95-3-4.2)/6.4%1)*math.pi)) for i in range(26)];tube(P,.012,mat('#20202a'),None,0,5)
def flags(y,z=2.35,x0=-2.3,x1=2.3,n=13):
    C_=['#e2483d','#ffd23f','#3d8fd1','#6cb84d','#f08bb0'];f=lambda u:Vector((x0+(x1-x0)*u,y,z-.42*math.sin(math.pi*u)));tube([tuple(f(i/20)) for i in range(21)],.010,mat('#f4ead8'),None,0,6)
    for i in range(n): a,b=f((i+.15)/n),f((i+.85)/n);m_=(a+b)/2+Vector((0,.03,-.30));o=new('fl',[tuple(a),tuple(b),tuple(m_)],[(0,1,2)]);fin(o,mat(C_[i%5],.8,.08),None,0);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.012
def pots(L):
    for i,(x,y) in enumerate(L):
        loft([(-1.05,.13,.13,0),(-.80,.19,.19,0),(-.76,.20,.20,0)],mat('#b9603c',.8,.18),None,.010,18).location=(x,y,0);bush(x,y,-.62,.20,['#4aa556','#3b8f5a','#6cb84d'][i%3]);[ball((x+.13*math.sin(k*2.1+i),y-.16,-.50+.05*k),.038,mat(['#ff6f91','#ffd23f','#ff8a3d'][i%3],.6),None,.006,10) for k in range(4)]
def bench(x,y,rz=0): e=empty((x,y,-1.05));e.rotation_euler=(0,0,rz);box((0,0,.50),(1.3,.42,.07),mat(W2,.6,.15,k_='woodx'),e);[box((a,0,.24),(.08,.36,.48),mat(W3,.7,.15),e) for a in(-.5,.5)]
def shop():
    """ร้านโชห่วย เคาน์เตอร์อยู่ที่ y=0 ป้าอยู่หลังร้าน"""
    for i in range(9): box((-2.4+i*.6,2.0,.8),(.58,.08,3.8),mat([W2,'#a96f40','#bd8450'][i%3],.8,.18,k_='wood'),None,.006,.01)
    box((0,0,-.52),(4.6,.62,1.0),mat('#4fa79a',.7,.14,k_='woodx'));box((0,-.03,.03),(4.8,.80,.09),mat(W2,.45,.15,k_='woodx',sp=.5))
    for i in range(7): box((-1.95+i*.65,-.325,-.52),(.5,.03,.75),mat('#3d8f84',.8,.12),None,.008,.02)
    lamp((.2,.75,2.0),26,(1,.86,.66),.4)
    CL=['#e2483d','#f2b632','#3d8fd1','#6cb84d','#f08bb0','#8b62c9','#f28b3a']
    for r in range(3):
        z=.55+r*.62;box((0,1.72,z-.04),(4.8,.42,.06),mat(W3,.6,.15,k_='woodx'));rr=random.Random(r)
        for i in range(17):
            x=-2.25+i*.28;c=CL[rr.randrange(7)]
            if rr.random()<.5: tube([(x,1.65,z),(x,1.65,z+.30)],.095,mat(c,.45,.05,sp=.5),None,.008,14);tube([(x,1.65,z+.30),(x,1.65,z+.35)],.07,mat('#f4ead8'),None,.006,12)
            else: box((x,1.65,z+.17),(.2,.14,.32),mat(c,.7,.08),None,.008,.02);box((x,1.575,z+.17),(.14,.02,.12),mat('#fff3d6'),None,0,.0)
    NM=['มาม่า','ปลาป๋อง','น้ำปลา','ยาหม่อง','ผงซักฟอก','ขนมกรอบ','กะปิ','ยาดม','ซีอิ๊ว','นมข้น']
    rr=random.Random(9)
    for r in range(3):                                          # ป้ายชื่อสินค้าขำๆ บนชั้น
        for i in range(6): x=-2.0+i*.80+rr.uniform(-.05,.05);sign((x,1.50,.50+r*.62),(.40,.012,.12),f'<rect width="400" height="120" fill="{["#fff6d8","#ffe07a","#ffd0d8"][i%3]}"/>'+txt(NM[(i*3+r*2)%10]+' '+str([7,12,25,20,5,10][(i+r)%6])+'.-',200,84,64,'#a02a20'),400,120,(0,0,0),0,None,.004)
    PK=[('กรอบมาก','#e2483d'),('ปูปลอม','#3d8fd1'),('ลมล้วน','#f2b632'),('เผ็ดจริง','#6cb84d'),('หวานเจี๊ยบ','#f08bb0'),('ถุงใหญ่','#8b62c9')]
    for i in range(11):
        x=-2.2+i*.44;n_,c=PK[i%6];y=svg(f'<rect width="240" height="360" fill="{c}"/><path d="M0,0 h240 v34 l-20,-14 -20,14 -20,-14 -20,14 -20,-14 -20,14 -20,-14 -20,14 -20,-14 -20,14 -20,-14 -20,14 Z" fill="#fff" opacity=".5"/><ellipse cx="120" cy="120" rx="96" ry="52" fill="#fff"/>'+txt(n_,120,136,46 if len(n_)<8 else 38,c)+f'<path d="M52,286 L96,196 L132,290 Z" fill="#ffe9a8" stroke="#e0a83a" stroke-width="7" stroke-linejoin="round"/><path d="M112,300 L150,214 L192,292 Z" fill="#ffd977" stroke="#e0a83a" stroke-width="7" stroke-linejoin="round"/>'+txt('5.-',196,340,40,'#fff'),240,360)
        o=ball((x,.05,1.98-.09*(i%2)),(.16,.055,.25),mat('#fff',.28,.03,img=None,sp=.8) if 0 else mat(c,.3,.05,sp=.8),None,.008,22,lambda a,b,d:(max(-1,min(1,a*1.25)),b*(1-abs(d)**6),max(-1,min(1,d*1.22))));o.rotation_euler=(0,.06*(-1)**i,0)
        q=new('pk',[(-.145,-.060,-.21),(.145,-.060,-.21),(.145,-.060,.21),(-.145,-.060,.21)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',.35,.03,img=y,sp=.6),o,0);tube([(x,.05,2.2),(x,.05,2.5)],.008,mat('#dddddd'),None,0,6)
    for k,(x,c) in enumerate(((-1.75,'#e9724c'),(-1.42,'#f3c33b'),(1.75,'#7cc4a0'))): tube([(x,-.05,.08),(x,-.05,.50)],[.155,.155],mat('#d8eef0',.15,0,sp=.9),None,.008,20);ball((x,-.05,.27),(.13,.13,.17),mat(c,.6,.3),None,0,16);tube([(x,-.05,.50),(x,-.05,.57)],.13,mat('#d23b33',.4),None,.008,20)
    # ของบนเคาน์เตอร์ และป้ายประจาน
    for k in range(3):
        box((1.42,.02,.10+.055*k),(.52,.34,.05),mat('#b9a68a',.9,.2,k_='cloth'),None,.007,.01)
    for a in range(4):
        for b_ in range(2): egg((1.24+a*.12,-.05+b_*.14,.29))
    box((-1.02,.05,.15),(.40,.30,.16),mat('#3d8fd1',.4,.08,sp=.5),None,.009,.03);tube([(-1.02,.05,.23),(-1.02,.05,.33)],.03,mat('#c9ced6',.3,sp=1),None,.006);tube([(-1.02,.05,.33),(-1.02,.05,.35)],[.21,.24],mat('#c9ced6',.25,.04,sp=1),None,.007,22);sign((-1.02,-.108,.15),(.22,.012,.12),'<rect width="220" height="120" fill="#fff"/><path d="M110,100 L160,30" stroke="#d3362b" stroke-width="10"/><path d="M30,100 A80,80 0 0 1 190,100" fill="none" stroke="#222" stroke-width="6"/>',220,120,(0,0,0),0,None,0)
    sign((-1.72,1.40,1.42),(.62,.03,.82),'<rect width="380" height="500" fill="#f4e3bd"/><rect x="14" y="14" width="352" height="472" fill="none" stroke="#7a3320" stroke-width="8"/>'+txt('ห้ามเซ็น!',190,96,82,'#c5281c')+'<rect x="70" y="124" width="240" height="250" fill="#cfe6ee"/><g transform="translate(76 128) scale(.45)">'+'<ellipse cx="256" cy="290" rx="190" ry="235" fill="#d99b68"/>'+''.join(f'<circle cx="{256+215*math.sin(a)}" cy="{205-185*math.cos(a)}" r="62" fill="#241713"/>' for a in [(-1.35+k*.27) for k in range(11)])+face('smile',skin='#d99b68',brow='#1b100c')+'</g>'+txt('นายต้น',190,430,58,'#5a2418')+txt('เห็นแล้วเก็บเงินทันที',190,470,30,'#5a2418',wt=600),380,500,(0,0,-.03),0,None,.008)
    sign((1.70,1.40,1.46),(.66,.03,.60),'<rect width="440" height="400" fill="#264d3f"/><rect x="8" y="8" width="424" height="384" fill="none" stroke="#b07a45" stroke-width="16"/>'+txt('วันนี้เงินสด',220,130,66,'#fff')+txt('พรุ่งนี้เซ็นได้',220,220,62,'#ffe07a')+txt('(ป้ายนี้ติดทุกวัน)',220,310,42,'#cfe8dc',wt=500),440,400,(0,0,.03),0,None,.008)
    tube([(.55+.19*math.cos(a),1.42,2.30+.19*math.sin(a)) for a in [i*2*math.pi/28 for i in range(29)]],.025,mat('#d3362b',.4),None,.006,10,False);sign((.55,1.43,2.30),(.36,.012,.36),'<circle cx="100" cy="100" r="98" fill="#fff"/><path d="M100,100 V40 M100,100 L145,118" stroke="#222" stroke-width="9" stroke-linecap="round"/>'+''.join(f'<circle cx="{100+80*math.sin(k*.5236)}" cy="{100-80*math.cos(k*.5236)}" r="5" fill="#222"/>' for k in range(12)),200,200,(0,0,0),0,None,0,'#ffffff')
    g_=mat('#f2c53a',.5,.12);[tube(bez((-2.18+.05*k,-.55,1.72-.02*k),(-2.24+.09*k,-.62,1.52),(-2.16+.09*k,-.60,1.36-.03*abs(k-2)),7),[.018,.038,.046,.048,.044,.032,.012],g_,None,.006,10) for k in range(5)];tube([(-2.10,-.55,1.70),(-2.10,-.50,2.3)],.02,mat('#6b7a34'),None,.004)
    sign((0,-.45,2.78),(3.6,.10,.62),'<rect width="1160" height="200" fill="#ffd34a"/><rect x="12" y="12" width="1136" height="176" fill="none" stroke="#b93027" stroke-width="10"/>'+txt('ร้านป้าแจ๋ว',580,142,140,'#b93027'),1160,200)
    m1,m2=mat('#e85a4f',.7,.12),mat('#fff4e0',.7,.1)
    for i in range(12): x=-2.42+i*.44;o=new('aw',[(x-.22,.3,2.5),(x+.22,.3,2.5),(x+.22,-.9,2.18),(x-.22,-.9,2.18),(x+.22,-.92,1.98),(x-.22,-.92,1.98)],[(0,1,2,3),(3,2,4,5)]);fin(o,m1 if i%2 else m2,None,.008,False)
def egg(p,par=None): return ball(p,(.075,.075,.098),mat('#f6dcc0',.5,.05,sp=.4),par,.008,20,lambda x,y,z:(x*(1-.12*z),y*(1-.12*z),z))
# ---------- ฉาก (t วินาที, d ความยาว, tk ความดัง 0-1)
SIT=dict(kn=((-.16,-.46,-.02),(.16,-.46,-.02)),ft=((-.17,-.52,-.52),(.17,-.52,-.52)))
def c1(t,d,tk):                     # ทั้งซอยอยู่หน้าร้าน แล้วกล้องเข้าหาต้น
    street();shop();palm(-3.6,6);house(3.8,8,'#f0d9a8','#c2553f');bush(-2.9,4.5,-1,1);pots(((-2.25,-.55),(2.2,-.62)));flags(-.95,2.62)
    n=math.sin(t*5)*.02;m=ton((-.28,-1.0,-.05),.42,look=(.35,-.1));m.chest.rotation_euler=(.03,n,0);m.hd.e.rotation_euler=(-.03+.05*tk,.10*math.sin(t*3),.12);m.hd.set('smile',talk=tk,blink=1 if .9<t<1.0 else 0);u=pop(t*2.6-.3);m.arm(-1,(-.62,-.12,.42-.1*(1-u)),(-.52,-.44,.22+.62*u),'hold',(math.pi*.97,0,0));m.arm(1,(.5,.05,.3),(.42,-.15,.05),'open');egg((-.50,-.53,.22+.62*u+.17),m.chest);m.legs()
    p=pa((.92,.72,.02),-.30);p.hd.e.rotation_euler=(0,0,-.30);p.hd.set('tired',look=(-.7,.1));p.arm(1,(.55,-.1,.3),(.42,-.4,.1),'fist',(math.pi*.5,0,0));p.arm(-1,(-.55,-.1,.3),(-.42,-.4,.1),'fist',(math.pi*.5,0,0))
    bench(-1.62,-.72,.12);y=yai((-1.60,-.74,-.40),.30);y.hd.set('neutral',look=(.6,0),blink=.35);y.arm(1,(.44,-.18,.25),(.22,-.42,.16),'fist',(math.pi*.5,0,0));y.arm(-1,(-.44,-.15,.25),(-.20,-.42,.16),'fist',(math.pi*.5,0,0));y.legs(**SIT);tube([(-1.50,-1.22,-1.03),(-1.50,-1.20,-.18)],.022,mat(W3),None,.006)
    k_=kid((1.22,-1.15,-.47),-.35);k_.hd.set('happy' if t>1.4 else 'smile',look=(-.7,-.4));k_.legs();k_.arm(-1,(-.48,-.18,.35),(-.26,-.46,.62),'hold',(math.pi*.9,0,0));k_.arm(1,(.46,.0,.3),(.42,-.1,.02),'open');box((1.12,-1.47,-.01),(.07,.04,.15),mat('#ff7fa6',.3,0,sp=.8),None,.006,.02)
    Dog((.42,-1.55,-1.05),.75,t,k=.92)
    k=ez(t/d);cam((-.05-.16*k,-6.3+1.15*k,1.15-.1*k),(-.10-.06*k,0,.52+.25*k),32,None)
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
    street();poles();flags(3.2,3.0);flags(9,3.1);pots(((-1.9,1.5),(1.95,1.2),(-1.95,6.4)));[sign((x_,y_,z_),(.9,.05,.5),'<rect width="540" height="300" fill="%s"/>'%c_+txt(a_,270,125,76,'#fff')+txt(b_,270,225,58,'#fff',wt=600),540,300,(0,0,r_)) for x_,y_,z_,c_,a_,b_,r_ in((-1.9,2.6,.35,'#c0392b','ซอยไม่ตัน','แต่จน',.35),(2.0,8.6,.5,'#2f6fb5','ระวังหมา','ทวงหนี้',-.4))];[palm(x,y,s) for x,y,s in((-3.2,3,1),(3.4,6,1.1),(-3.6,11,1.2),(3.8,15,1.2),(-4,20,1.3))];house(-4.6,7,'#cfe3c4','#8a4b3a');house(4.7,10,'#f0d9a8','#c2553f');house(-5,15,'#f3c6b0','#4a7a8c');house(5,20,'#d8d0ea','#a34f3f')
    for x,y in((-2.2,2),(2.3,3.6),(-2.4,8.5),(2.5,12),(-2.6,13),(2.6,17)): bush(x,y,-1,.55)
    u=ez((t-.12)/1.5);paper(max(.03,u))
    m=ton((-.78,.45,-.02),math.pi-.35);m.legs();m.chest.rotation_euler=(-.10*u,0,0);m.hd.e.rotation_euler=(-.05,.0,.35*u);m.hd.set('shock');m.arm(1,(.52,.02,.36),(.60,-.12,.62+.1*math.sin(t*14)*.3),'open',(math.pi,0,0));m.arm(-1,(-.50,.02,.3),(-.42,-.05,.0),'open')
    p=pa((.98,.30,0),math.pi+.25);p.chest.rotation_euler=(-.12,0,0);p.hd.e.rotation_euler=(0,0,-.75);p.hd.set('angry',talk=tk);p.arm(-1,(-.62,-.22,.70),(-.62,-.70,.92),'point',(math.pi*.62,0,0));p.arm(1,(.62,.1,.38),(.36,-.05,.12),'fist',(0,0,0))
    h_=lambda y0:ez((u*22-y0-1)*1.2)                                                      # หันตามกระดาษ
    w=win((1.42,4.1,-.05),-.9);w.hd.set('shock' if u*22>5 else 'smile',look=(-.5,.4));w.legs();[w.arm(s_,(s_*.52,-.1,.4),(s_*.42,-.25,.75 if u*22>5 else .1),'open',(math.pi if u*22>5 else 0,0,0)) for s_ in(-1,1)];bike((1.75,5.1,-1.05),1.9)
    g=yai((-1.42,3.0,-.10),.95);g.hd.set('neutral',look=(.4,.5));g.legs();g.arm(1,(.44,-.15,.3),(.34,-.40,.18),'fist',(math.pi*.5,0,0));g.arm(-1,(-.44,.0,.3),(-.40,-.05,.0),'open');tube([(-1.0,2.85,-1.03),(-1.02,2.88,.05)],.022,mat(W3),None,.006)
    l=lung((-1.40,6.2,-.02),1.0);l.hd.set('shock' if u*22>7 else 'neutral',look=(.4,.4));l.legs();[l.arm(s_,(s_*.56,-.05,.3),(s_*.45,-.2,.02),'open') for s_ in(-1,1)]
    q_=kid((1.30,7.6,-.47),-1.0);q_.hd.set('happy');q_.legs();[q_.arm(s_,(s_*.5,-.1,.75),(s_*.42,-.15,1.1),'open',(math.pi,0,0)) for s_ in(-1,1)];Dog((-.95,1.9,-1.05),1.4,t)
    k=ez(t/d);cam((.05,-3.1-.6*k,1.75+.65*k),(0,3.5,.35),30,None,.01*math.sin(t*40)*(1-u))
def strip(y0=-3,y1=14,x=.55,z=-1.02):
    f=svg('<rect width="256" height="1024" fill="#fff8e2"/>'+''.join(f'<path d="M20,{y} h{120+(y*37)%90}" stroke="#4a5a88" stroke-width="7" opacity=".8"/>'+txt('ไข่ 1' if y%3 else 'มาม่า',34,y-10,26,'#33406b',a='start',wt=600)+f'<path d="M205,{y-8} q12,-14 26,2" stroke="#d3362b" stroke-width="5" fill="none"/>' for y in range(44,1024,44)),256,1024);n=40;V=[];uv=[]
    for i in range(n+1): y=y0+(y1-y0)*i/n;V+=[(x-.33+.05*math.sin(y),y,z+.02+.02*math.sin(y*5)),(x+.33+.05*math.sin(y),y,z+.02+.02*math.sin(y*5+.6))];uv+=[(0,-y*.36),(1,-y*.36)]
    o=new('pp',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],uv);x_=o.modifiers.new('s','SOLIDIFY');x_.thickness=.014;fin(o,mat('#fff',.9,.04,img=f),None,0)
def bgsoi(): street();poles();flags(3.6,2.7);house(-4.2,6,'#cfe3c4','#8a4b3a');house(4.2,7.5,'#f0d9a8','#c2553f');palm(-2.9,8,1.1);palm(3.0,10.5,1.2);bush(-2.3,3.4,-1,.7);bush(2.5,4.2,-1,.7);pots(((-1.75,2.2),(1.9,2.6)))
def n1(t,d,tk):                     # วินมอไซค์
    bgsoi();strip(x=-.75);bike((.55,.10,-1.05),.25,'#c8352b');m=win((.40,.02,.02),.12);m.hd.e.rotation_euler=(-.02+.05*tk,.09*math.sin(t*4),.16);m.hd.set('happy' if t>d*.62 else 'smile',talk=tk,look=(-.55,.3));u=pop(t*3);m.arm(-1,(-.60,-.20,.42),(-.72,-.50,.50*u),'point',(math.pi*.5,0,.6));m.arm(1,(.52,-.16,.34),(.30,-.40,.16),'fist',(math.pi*.5,0,0));m.legs(kn=((-.30,-.34,-.05),(.32,-.32,-.05)),ft=((-.38,-.18,-.92),(.38,-.16,-.92)))
    l=lung((-1.02,1.7,-.02),.35);l.hd.set('shock',look=(.3,.6));l.legs();[l.arm(s_,(s_*.56,-.05,.3),(s_*.45,-.2,.02),'open') for s_ in(-1,1)]
    k=ez(t/d);cam((-.22,-4.3+.35*k,1.0),(.10,0,.62),40,None)
def n2(t,d,tk):                     # ยายหูตึง
    bgsoi();m=yai((-.05,0,-.06),.0);m.hd.e.rotation_euler=(.04,.16,.14);m.hd.set('neutral',talk=tk,look=(.5,0));m.arm(1,(.60,-.08,.70),(.50,-.10,1.13),'open',(math.pi*1.02,.3,-.5));m.arm(-1,(-.46,-.16,.28),(-.26,-.42,.16),'fist',(math.pi*.5,0,0));tube([(-.27,-.42,-1.03),(-.26,-.42,.18)],.022,mat(W3),None,.006);m.legs()
    w=win((1.05,1.5,-.05),-.35);w.hd.set('angry' if t>d*.5 else 'neutral',look=(-.6,0));w.legs();[w.arm(s_,(s_*.52,.0,.3),(s_*.44,-.1,.0),'open') for s_ in(-1,1)];k_=kid((-1.0,1.7,-.47),.3);k_.hd.set('happy');k_.legs();[k_.arm(s_,(s_*.46,.0,.3),(s_*.42,-.1,.0),'open') for s_ in(-1,1)]
    k=pop(t*2.2);cam((.05,-3.2+.45*k,.98),(.05,0,.88),44,None)
def n3(t,d,tk):                     # เด็กอ่านบรรทัดแรก
    bgsoi();strip(-3,-.55,.0);m=kid((0,-.05,-.47),0);m.hd.e.rotation_euler=(.10,.05*math.sin(t*3),0);m.hd.set('smile',talk=tk,look=(0,.5 if t<d*.5 else -.05),blink=1 if .7<t<.85 else 0);m.legs()
    [m.arm(s_,(s_*.52,-.22,.34),(s_*.36,-.55,.42),'hold',(math.pi*.72,0,0)) for s_ in(-1,1)];q=sign((0,-.40,-.16),(.52,.012,.40),'<rect width="520" height="400" fill="#fff8e2"/>'+txt('ลำดับที่ 1',260,120,74,'#7b2d26')+txt('ไข่ 1 ฟอง',260,220,80,'#33406b')+txt('พ.ศ. 2540',260,330,96,'#d3362b'),520,400,(-.30,0,0),0,None,.006)
    for s_,f_,x in((-1,lung,-1.05),(1,yai,1.0)): o=f_((x,1.35,-.04),-s_*-.25);o.hd.set('shock',look=(-.4*s_,.5));o.legs();[o.arm(z_,(z_*.54,.0,.3),(z_*.45,-.1,.0),'open') for z_ in(-1,1)]
    k=ez(t/d);cam((.12,-3.1+.5*k,.55),(0,0,.20),42,None)
def c4(t,d,tk):                     # ต้นช็อก ทั้งซอยมองอยู่ข้างหลัง
    bgsoi();sh=.012*math.sin(t*38);m=ton((sh,0,0),0);m.hd.e.rotation_euler=(.03,sh*2,.0);m.hd.set('shock',talk=.25+.75*tk);[m.arm(s_,(s_*.60,-.10,.62),(s_*.47,-.26,1.02),'open',(math.pi,0,s_*.4)) for s_ in(-1,1)]
    for f_,x,y,z,md in((win,-1.05,1.7,-.05,'sly'),(yai,1.0,1.5,-.10,'neutral'),(lung,-.55,2.6,.0,'sly'),(kid,.62,2.2,-.3,'happy')): o=f_((x,y,z),-.12*x);o.hd.set(md,look=(-.4*x,.0));o.legs();[o.arm(z_,(z_*.54,.0,.3),(z_*.45,-.1,.0),'open') for z_ in(-1,1)]
    k=pop(t*3.2);cam((0,-3.7+.75*k,1.06),(0,0,1.0),42,None)
def n4(t,d,tk):                     # ไอ้ด่างจ่ายสด
    street();shop();flags(-.95,2.62);pots(((-2.2,-.55),));a=ez((t-d*.42)*2.5)
    p=pa((-.02,.72,.02),.10);p.hd.e.rotation_euler=(.05,0,.30);p.hd.set('angry' if a<.5 else 'happy',talk=tk,look=(.6,.3));p.arm(1,(.60,-.25,.50),(.62,-.62,.36),'point',(math.pi*.5,0,-.4));p.arm(-1,(-.55,-.1,.3),(-.42,-.4,.1),'fist',(math.pi*.5,0,0))
    Dog((.80,-.10,.08+.05*abs(math.sin(t*7))),-.55,t,False,True,.95);tube([(.30,-.22,.085),(.30,-.22,.10)],.085,mat('#f1b91f',.2,.03,.15,sp=1),None,.007,24)
    m=ton((-.84,-.95,-.05),.75);m.hd.e.rotation_euler=(.02,0,.15);m.hd.set('cry' if a>.5 else 'shock',look=(.6,.2),t=t);m.arm(1,(.5,-.05,.3),(.42,-.2,.02),'open');m.arm(-1,(-.5,.0,.3),(-.44,-.1,.0),'open');m.legs()
    k=ez(t/d);cam((-.12+.10*k,-5.5+.9*k,1.08),(-.14+.10*k,0,.58+.05*k),36,None)
def horn(p,rz,t=0,k=1.,big=0):
    e=empty(p);e.rotation_euler=(0,0,rz);e.scale=(k*(1+big*.05*math.sin(t*50)),)*3;m=mat('#b8bec8',.3,.08,sp=1);R=[(.0,.05),(-.10,.07),(-.22,.12),(-.34,.20),(-.44,.31),(-.47,.33)]
    tube([(0,y,0) for y,_ in R],[r for _,r in R],m,e,.010,28,False);ball((0,-.12,0),(.10,.12,.10),mat('#3a3f4a',.4),e,0,18);tube([(0,.0,0),(0,.16,0)],.10,mat('#3a3f4a',.4),e,.008,18)
    if big:
        for i in range(3):
            q=(t*2.4+i/3)%1;tube([((.38+.5*q)*math.cos(a),-.55-.75*q,(.38+.5*q)*math.sin(a)) for a in [j*2*math.pi/36 for j in range(37)]],.016*(1-q)+.002,mat('#ffe25a',1,0,.7),e,0,8,False)
def book(p,l1,l2,rot=(0,0,0),s=1.,par=None,c='#7b2d26'):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3;box((0,0,0),(.56,.09,.72),mat(c,.6,.12),e,.010,.03);box((.02,0,0),(.55,.065,.68),mat('#fff4d8'),e,0,0);sign((0,-.052,.04),(.44,.010,.42),'<rect width="440" height="420" fill="#fff2cf"/>'+txt(l1,220,190,min(110,int(760/max(4,len(l1)))),c)+txt(l2,220,310,min(74,int(620/max(5,len(l2)))),'#c0392b',wt=700),440,420,(0,0,0),0,e,.004);return e
def soilung(t,tk,mood,shout=0,bk=False):
    street();poles();flags(3.4,2.75);house(-4.0,6,'#cfe3c4','#8a4b3a');house(4.1,7.5,'#f3c6b0','#4a7a8c');palm(-2.9,8.5,1.1);palm(2.9,9.5,1.2);bush(2.3,3.2,-1,.7);pots(((1.35,.9),(-1.55,1.6)))
    tube([(-.98,.55,-1.05),(-.98,.55,2.55)],.055,mat('#a9a396',.7,.2),None,.010,12);horn((-.98,.42,2.42),.35,t,1.,shout);horn((-.86,.60,2.02),-.75,t,.8,shout)
    box((.05,-.42,-.45),(1.25,.55,.09),mat(W2,.5,.15,k_='woodx'),None,.010);[box((x,-.42,-.76),(.08,.45,.58),mat(W3,.6,.15)) for x in(-.45,.55)];sign((.05,-.71,-.45),(1.1,.02,.30),'<rect width="880" height="240" fill="#2f6fb5"/>'+txt('เสียงตามซอย',440,165,130,'#fff'),880,240,(0,0,0),0,None,.006);box((.42,-.42,-.30),(.42,.30,.20),mat('#4b515e',.4,.06),None,.008,.03);[ball((.30+.12*k,-.58,-.28),.03,mat(['#e2483d','#ffd23f','#6cb84d'][k],.3,0,.5),None,.004,10) for k in range(3)]
    m=lung((0,.12,-.08),0);m.hd.e.rotation_euler=(-.04+.07*tk,.05*math.sin(t*2.2),.06*math.sin(t*1.7));m.hd.set(mood,talk=tk);m.arm(-1,(-.50,-.22,.42),(-.17,-.52,.66),'fist',(math.pi*.75,0,0));e=empty((-.15,-.56,.78),m.chest);tube([(0,.02,-.16),(0,0,.0)],.030,mat('#2a2d35',.4),e,.006,12);ball((0,0,.05),(.062,.062,.07),mat('#8e95a3',.4,.2),e,.006,18)
    return m
def a1(t,d,tk):                     # ประกาศว่าไม่มีอะไรจะประกาศ
    m=soilung(t,tk,'neutral',tk>.15);m.arm(1,(.56,-.12,.30),(.36,-.45,.20),'fist',(math.pi*.5,0,0))
    e=t>d*.80
    for f_,x,y,z,r_ in((win,1.02,2.1,-.05,-.25),(yai,-.55,2.9,-.10,.1),(kid,.62,1.6,-.47,-.2)): o=f_((x,y,z),r_);o.hd.set('tired' if e else 'neutral',look=(-.4*x,.1));o.legs();[o.arm(s_,(s_*.52,.0,.3),(s_*.44,-.1,.0),'open') for s_ in(-1,1)]
    k=ez(t/(d*.55));cam((-.45+.45*k,-3.6-1.35*k,2.0-.95*k),(-.80+.72*k,0,2.05-1.40*k),40,None)
def a2(t,d,tk):                     # ประจานออกลำโพง
    m=soilung(t,tk,'angry',1);m.arm(1,(.60,-.20,.55),(.66,-.55,.98+.05*math.sin(t*9)),'point',(math.pi*.95,0,0))
    for f_,x,y,z,r_ in((win,1.02,2.1,-.05,-.25),(yai,-.55,2.9,-.10,.1),(kid,.62,1.6,-.47,-.2)): o=f_((x,y,z),r_);o.hd.set('shock',look=(-.4*x,.1));o.legs();[o.arm(s_,(s_*.52,-.1,.4),(s_*.40,-.25,.75),'open',(math.pi,0,0)) for s_ in(-1,1)]
    k=pop(t*2);cam((-.1,-5.2+.55*k,1.0),(-.12,0,.80),38,None,.008*math.sin(t*44)*(tk>.2))
def a3(t,d,tk):                     # ค่าประกาศก็เซ็น
    m=soilung(t,tk,'smile',0);u=pop((t-d*.35)*3);m.arm(1,(.58,-.25,.45),(.36,-.60,.28+.42*max(0,u)),'hold',(math.pi*.9,0,0));book((.36,-.70,.42+.42*max(0,u)),'ค่าประกาศ','นายต้น',(.05,0,-.1),.62*max(.05,min(1.05,u)),m.chest,'#2f6fb5')
    k=ez(t/d);cam((.12,-4.0+.45*k,.95),(.10,0,.78),42,None)
def q1(t,d,tk):                     # ต้มหรือทอด
    street();shop();p=pa((0,.62,0),0);p.hd.e.rotation_euler=(.03,.12,-.05);p.hd.set('tired',talk=tk,look=(-.1,.1));p.arm(1,(.62,-.20,.36),(.34,-.60,.42),'fist',(math.pi*.85,0,0));e=empty((.33,-.66,.60),p.chest);e.rotation_euler=(0,.55*math.sin(t*9),0);ball((0,0,.22),(.23,.02,.23),mat('#f2b632',.7,.1,img=svg('<rect width="200" height="200" fill="#e9c98c"/>'+''.join(f'<path d="M0,{i*20} H200 M{i*20},0 V200" stroke="#b98a4a" stroke-width="5"/>' for i in range(11)),200,200)),e,.008,24);tube([(0,0,-.10),(0,0,.05)],.018,mat(W3),e,.004)
    p.arm(-1,(-.60,-.12,.32),(-.40,-.55,.28),'fist',(math.pi*.55,0,0));k=ez(t/d);cam((.05,-3.0+.3*k,1.08),(.03,.55,.98),46,None)
def q2(t,d,tk):                     # ฟักเอาไก่มาใช้หนี้
    street();shop();flags(-.95,2.62);m=ton((-.05,-1.0,-.05),.10);m.hd.e.rotation_euler=(.02+.04*tk,-.10,.10);m.hd.set('happy' if t>d*.72 else 'smile',talk=tk,look=(.25,-.2));w=.03*math.sin(t*9)
    m.arm(-1,(-.50,-.20,.28),(-.085+w,-.47,.25),'hold',(math.pi*.55,0,.35));m.arm(1,(.50,-.20,.28),(.085+w,-.47,.25),'hold',(math.pi*.55,0,-.35));m.legs();egg((w,-.585,.385),m.chest)
    u=pop((t-d*.22)*3)
    if u>0:
        e=empty((.40,-1.55,1.93),None);e.scale=(.82*max(.01,u),)*3;q=new('bub',[(-.62,0,-.44),(.62,0,-.44),(.62,0,.44),(-.62,0,.44)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);n=0 if t<d*.42 else 1 if t<d*.62 else 2
        A='<g fill="#fff" stroke="#2a1a14" stroke-width="9"><ellipse cx="310" cy="205" rx="285" ry="180"/></g>';eg='<ellipse cx="{x}" cy="205" rx="44" ry="58" fill="#f6dcc0" stroke="#2a1a14" stroke-width="7"/>';ck='<g transform="translate({x} 200)"><ellipse rx="62" ry="50" cy="18" fill="#fff" stroke="#2a1a14" stroke-width="7"/><circle cx="44" cy="-34" r="32" fill="#fff" stroke="#2a1a14" stroke-width="7"/><path d="M30,-62 q6,-20 14,-2 q8,-18 14,2 q12,-10 10,10 z" fill="#e2483d"/><path d="M74,-36 l26,8 l-24,12 z" fill="#f2b632"/><circle cx="54" cy="-40" r="6"/><path d="M-10,66 v28 M16,66 v28" stroke="#f2a02c" stroke-width="8"/></g>'
        o='<path d="M{x},205 h60 m-22,-20 l24,20 l-24,20" fill="none" stroke="#2a1a14" stroke-width="10"/>';b=A+[eg.format(x=310),eg.format(x=150)+o.format(x=215)+ck.format(x=400),eg.format(x=105)+o.format(x=160)+ck.format(x=310)+o.format(x=425)+txt('฿',530,250,120,'#2e9e4f')][n]
        m_=bpy.data.materials.new('b');m_.use_nodes=True;nt=m_.node_tree;bs=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(svg(b,620,440));nt.links.new(im.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.95;bs.inputs['Base Color'].default_value=(0,0,0,1);nt.links.new(im.outputs[1],bs.inputs['Alpha']);fin(q,m_,e,0);q.visible_shadow=False;[setattr(ball((.41+.05*i,-1.52,1.475+.065*i),.022+.012*i,mat('#ffffff',1,0,.8),None,.006,12),'visible_shadow',False) for i in range(2)]
    p=pa((1.0,.75,.02),-.35);p.hd.e.rotation_euler=(0,0,-.2);p.hd.set('tired' if t<d*.7 else 'angry',look=(-.6,0));[p.arm(s_,(s_*.55,-.1,.3),(s_*.42,-.4,.1),'fist',(math.pi*.5,0,0)) for s_ in(-1,1)]
    k=ez(t/d);cam((.02,-5.1+.35*k,1.18),(.08,0,1.02),40,None)
def ridesign(e,l1='ไปบรรทัดสุดท้าย',l2='20 บาท'): return sign((0,0,0),(.92,.03,.44),f'<rect width="920" height="440" fill="#fff"/><rect x="14" y="14" width="892" height="412" fill="none" stroke="#f47b20" stroke-width="22"/>'+txt(l1,460,195,112,'#2a2a33')+txt(l2,460,355,150,'#d3362b'),920,440,(0,0,0),0,e)
def r1(t,d,tk):                     # รับจ้างไปส่งท้ายบิล
    bgsoi();strip(x=-.75);bike((.62,.10,-1.05),.25);m=win((.46,.02,.02),.05);m.hd.e.rotation_euler=(-.02+.05*tk,.09*math.sin(t*4),.10);m.hd.set('smile',talk=tk,look=(-.4,.0));u=pop(t*2.6);m.arm(1,(.52,-.16,.34),(.30,-.40,.16),'fist',(math.pi*.5,0,0));m.legs(kn=((-.30,-.34,-.05),(.32,-.32,-.05)),ft=((-.38,-.18,-.92),(.38,-.16,-.92)));m.arm(-1,(-.56,-.22,.30),(-.52,-.52,.10+.25*u),'fist',(math.pi*.8,0,0));e=empty((-.42,-.60,.40+.30*u),m.chest);e.scale=(.86,)*3;e.rotation_euler=(0,.05*math.sin(t*6),0);ridesign(e)
    y=yai((-1.10,1.8,-.10),.35);y.hd.set('neutral',look=(.6,0));y.legs();[y.arm(s_,(s_*.46,.0,.3),(s_*.42,-.1,.0),'open') for s_ in(-1,1)];k=ez(t/d);cam((-.05,-4.5+.35*k,1.02),(.10,0,.66),40,None)
def r2(t,d,tk):                     # ขอเซ็นพี่วิน พี่วินก็มีสมุด
    bgsoi();strip(x=-1.2);a=pop((t-d*.60)*3.2);m=ton((-.52,-.10,-.05),.55);m.hd.e.rotation_euler=(.10,.12,.15);m.hd.set('smile' if a<=0 else 'shock',talk=tk,look=(.6,.0));[m.arm(s_,(s_*.46,-.25,.30),(s_*.05,-.50,.52),'open',(math.pi,0,s_*.1)) for s_ in(-1,1)];m.legs()
    w=win((.66,.05,-.02),-.35);w.legs();w.hd.set('neutral' if a<=0 else 'sly',look=(-.7,0));w.hd.e.rotation_euler=(0,0,-.10);w.arm(1,(.52,.0,.3),(.44,-.1,.0),'open');w.arm(-1,(-.54,-.20,.36),(-.30,-.55,.18+.36*max(0,a)),'hold',(math.pi*.85,0,0))
    if a>0: book((-.30,-.68,.30+.40*a),'สมุดเซ็น','สาขาวินมอไซค์',(.04,0,.05),.92*max(.05,a),w.chest,'#c8551b')
    k=ez(t/d);cam((.05,-4.4+.4*k,1.02),(.06,0,.80),42,None)
def r3(t,d,tk):                     # ซ้อนท้ายไปตามบิล ผ่านปีต่างๆ
    v=t*4.2;street();S_=8.4
    for i in range(-1,5):
        y=(i*3.2-v)%S_*1.0;pass
    e=empty((0,-v,0));L=[]
    for i,yr in enumerate(('2569','2560','2550','2540')):
        y=1.6+i*2.5;L.append(sign((-1.05,y,-.10),(.62,.05,.40),'<rect width="620" height="400" fill="#2e9e4f"/><rect x="14" y="14" width="592" height="372" fill="none" stroke="#fff" stroke-width="14"/>'+txt('บิลปี',310,150,100,'#fff',wt=600)+txt(yr,310,320,180,'#fff'),620,400,(0,0,.2),0,e));tube([(-1.05,y+.04,-1.05),(-1.05,y+.04,-.25)],.03,mat('#c9ced6'),e,.005)
    rr=random.Random(3);B=set(o.name for o in bpy.data.objects)
    for i in range(7): palm((-2.9 if i%2 else 3.0)+rr.uniform(-.3,.3),i*2.6+1,1.0)
    for i in range(5): house(-4.6 if i%2 else 4.7,i*3.4+2,['#cfe3c4','#f0d9a8','#f3c6b0','#d8d0ea','#cfe8ee'][i],['#8a4b3a','#c2553f','#4a7a8c'][i%3]);bush(2.1 if i%2 else -2.0,i*2.2+1,-1,.5)
    strip(-4,16,.75)
    for o in bpy.data.objects:
        if o.name not in B and o.parent is None and o.type=='MESH': o.location.y-=v
    bn=.03*abs(math.sin(t*19));bike((0,-1.6,-1.05+bn),math.pi/2+math.pi*0,'#c8352b');w=win((0,-1.72,.02+bn),0);w.hd.set('happy',look=(0,0));[w.arm(s_,(s_*.52,-.30,.34),(s_*.30,-.58,.12),'fist',(math.pi*.5,0,0)) for s_ in(-1,1)];w.legs(kn=((-.26,-.30,-.05),(.26,-.30,-.05)),ft=((-.28,-.05,-.80),(.28,-.05,-.80)))
    m=ton((.0,-1.02,.16+bn),0);m.hd.set('cry',t=t,look=(.3,-.2));m.hd.e.location.x=.34;m.hd.e.rotation_euler=(0,.22+.05*math.sin(t*12),.1);[m.arm(s_,(s_*.55,-.25,.5),(s_*.40,-.62,.42),'fist',(math.pi*.5,0,0)) for s_ in(-1,1)]
    cam((.55,-5.2,.75),(.0,-1.2,.42),36,None,.012*math.sin(t*23))
def c5(t,d,tk):                     # ลุง ไม่ต้องประกาศก็ได้
    bgsoi();sh=.012*math.sin(t*38);m=ton((sh,0,0),0);m.hd.e.rotation_euler=(-.05,sh*2,-.10);m.hd.set('shock',talk=.2+.8*tk,look=(.3,-.4));[m.arm(s_,(s_*.60,-.22,.55),(s_*(.42+.16*math.sin(t*22+s_)),-.62,.78),'open',(math.pi*.92,0,s_*.3)) for s_ in(-1,1)]
    m.legs()
    for f_,x,y,z,md in((win,-1.05,1.7,-.05,'happy'),(yai,1.0,1.5,-.10,'neutral'),(kid,.55,2.0,-.3,'happy')): o=f_((x,y,z),-.12*x);o.hd.set(md,look=(-.4*x,.0));o.legs();[o.arm(z_,(z_*.54,.0,.3),(z_*.45,-.1,.0),'open') for z_ in(-1,1)]
    k=pop(t*3.2);cam((0,-3.9+.7*k,1.06),(0,0,.98),42,None)
def z1(t,d,tk):                     # ยืมหมา หมาก็มีสมุดเซ็น
    street();shop();pots(((-2.2,-.55),));a=pop((t-d*.52)*2.8);m=ton((-.46,-1.25,-.55),.70);m.chest.rotation_euler=(.12,0,0);m.hd.e.rotation_euler=(.06,.08,.12);m.hd.set('smile' if a<=0 else 'shock',talk=tk*.8,look=(.6,.35));m.arm(-1,(-.50,-.1,.26),(-.34,-.36,.10),'fist',(math.pi*.5,0,0));m.arm(1,(.44,-.32,.52),(.20,-.50,.80),'open',(math.pi,0,-.4));m.legs(kn=((-.20,-.42,.12),(.20,-.42,.12)),ft=((-.18,-.10,-.45),(.18,-.10,-.45)))
    Dog((.62,-1.30,-1.05),-.45,t if a<=0 else 0,k=1.18)
    if a>0: book((.52,-1.95,-.66+.10*(1-min(1,a))),'สมุดเซ็น','ไอ้ด่าง',(-.10,0,.10),.90*max(.05,a),None,'#3f7f4f')
    p=pa((.30,.78,.02),0);p.hd.set('happy',look=(0,.4));[p.arm(s_,(s_*.55,-.1,.3),(s_*.42,-.4,.1),'fist',(math.pi*.5,0,0)) for s_ in(-1,1)]
    k=ez(t/d);cam((.08,-5.2+.7*k,.45),(.08,-.9,.02+.06*k),40,None)
def slats(x,ys,zs,bars,th=.06):
    """กำแพงมีช่องแสงอยู่นอกกล้อง ให้แสงลอดเป็นลาย"""
    m=mat('#222');y0,y1=ys;z0,z1=zs;L=[((x,-6+ (y0+6)/2,1),(.05,y0+6,8)),((x,(y1+8)/2,1),(.05,8-y1,8)),((x,(y0+y1)/2,(z1+6)/2),(.05,y1-y0,6-z1)),((x,(y0+y1)/2,(z0-3)/2),(.05,y1-y0,z0+3))]
    for i in range(bars): L.append(((x,(y0+y1)/2,z0+(z1-z0)*(i+.5)/bars),(.05,y1-y0,th)))
    for p,z in L: o=box(p,z,m,None,0,0);o.visible_camera=False
def kitchen(cool=1):
    world((.30,.42,.72),.26);sun((62,0,-62),3.6,(.80,.88,1),.012);slats(-2.7,(-2.6,.9),(1.1,3.2),2,.10);box((-2.7,-.85,2.15),(.05,.10,2.1),mat('#222'),None,0,0).visible_camera=False;area((-1.2,1.9,1.6),(0,0,.4),14,(.62,.78,1),1.2);area((2.4,-2.6,1.8),(0,0,.7),22,(1,.72,.48),1.2)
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
    world((.08,.11,.20),.22);sun((58,0,-40),1.15,(.50,.64,1),.006);slats(-2.3,(-3.2,.6),(.9,3.0),9,.12);area((1.6,-1.8,1.8),(0,1.2,.4),16,(.75,.85,1),.8);lamp((0,1.75,-.7),16*light,(.8,1,.85),.05)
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
