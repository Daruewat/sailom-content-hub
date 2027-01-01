"""ภาพตัวอย่างช่องเรื่องลึกลับ: เรือเที่ยวสุดท้าย"""
from cast3 import *
from sc import palm,ez
import t3
R=math.radians
WD='#5b4330';DK='#3a2b20'
def water(c='#0b1a22',r=.10):
    m=mat(c,r,0,sp=.6,k_='water9');n=m.node_tree;b=n.nodes['Principled BSDF']
    for x in list(b.inputs['Normal'].links): n.links.remove(x)
    tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1.1,3.4,1);T=n.nodes.new('ShaderNodeTexNoise');T.inputs['Scale'].default_value=1.5;T.inputs['Detail'].default_value=3;B=n.nodes.new('ShaderNodeBump');B.inputs['Strength'].default_value=.28;B.inputs['Distance'].default_value=.12
    n.links.new(tc.outputs['Object'],mp.inputs[0]);n.links.new(mp.outputs[0],T.inputs['Vector']);n.links.new(T.outputs[0],B.inputs['Height']);n.links.new(B.outputs[0],b.inputs['Normal'])
    fin(new('wat',[(-70,-14,0),(70,-14,0),(70,45,0),(-70,45,0)],[(0,1,2,3)]),m,None,0)
def sky(day=0):
    r=random.Random(5);g='<stop offset="0" stop-color="#060b18"/><stop offset=".62" stop-color="#12283a"/><stop offset="1" stop-color="#2a5058"/>' if not day else '<stop offset="0" stop-color="#e9b06a"/><stop offset=".6" stop-color="#f6d79c"/><stop offset="1" stop-color="#fdeec6"/>'
    b=f'<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1">{g}</linearGradient><radialGradient id="h"><stop offset="0" stop-color="#cfe6e0" stop-opacity=".55"/><stop offset="1" stop-color="#cfe6e0" stop-opacity="0"/></radialGradient></defs><rect width="2048" height="1024" fill="url(#n)"/>'
    if not day: b+=''.join(f'<circle cx="{r.randrange(2048)}" cy="{r.randrange(780)}" r="{r.choice([.7,.9,1.3])}" fill="#dfe9f2" opacity="{r.uniform(.25,.8):.2f}"/>' for _ in range(420))+'<ellipse cx="1160.0" cy="708" rx="69.6" ry="120" fill="url(#h)"/><ellipse cx="1160.0" cy="708" rx="13.3" ry="23" fill="#eef3e2"/><ellipse cx="1156.5" cy="703" rx="2.6" ry="4.5" fill="#d3dcc9"/><ellipse cx="1164.1" cy="715" rx="3.5" ry="6" fill="#d3dcc9"/>'
    q=new('nsky',[(-100,44,-2),(100,44,-2),(100,44,56),(-100,44,56)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#000',1,0,.95,img=svg(b,4096,2048,None,'0 0 2048 1024')),None,0)
def mist(n=5,c='#6f929a',a=.10,y0=5,z=1.1):
    t3.S.cycles.transparent_max_bounces=24
    for i in range(n):
        g=svg(f'<defs><linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}" stop-opacity="0"/><stop offset=".7" stop-color="{c}" stop-opacity="1"/><stop offset="1" stop-color="{c}" stop-opacity=".9"/></linearGradient></defs><rect width="64" height="256" fill="url(#f)"/>',64,256)
        m=bpy.data.materials.new('mist');m.use_nodes=True;N=m.node_tree;N.nodes.clear();o=N.nodes.new('ShaderNodeOutputMaterial');t=N.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(g,check_existing=True);e=N.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(*hx(c),1);e.inputs[1].default_value=.5;tr=N.nodes.new('ShaderNodeBsdfTransparent');mx=N.nodes.new('ShaderNodeMixShader');mu=N.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=a*4
        N.links.new(t.outputs['Alpha'],mu.inputs[0]);N.links.new(mu.outputs[0],mx.inputs[0]);N.links.new(tr.outputs[0],mx.inputs[1]);N.links.new(e.outputs[0],mx.inputs[2]);N.links.new(mx.outputs[0],o.inputs[0])
        y=y0+i*4;h=z*(1+.35*i);q=new('mist',[(-70,y,0),(70,y,0),(70,y,h),(-70,y,h)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);q.data.materials.append(m);q.visible_shadow=False
def bank(y=19,c='#0d1b1a',day=0,lit=1):
    r=random.Random(8);m=mat(c,.95,.25)
    fin(new('bk',[(-40,y-1,0),(40,y-1,0),(40,y+8,1.6),(-40,y+8,1.6)],[(0,1,2,3)]),m,None,0)
    for i in range(80):
        x=-46+i*1.18+r.uniform(-.5,.5);s=r.uniform(.8,2.2);a,b_,c_=(r.uniform(0,6) for _ in range(3));f=lambda X,Y,Z,a=a,b_=b_,c_=c_:(lambda g:(X*g,Y*g,Z*g))(1+.11*math.sin(7*X+a)*math.sin(6*Z+b_)+.07*math.sin(15*X+b_)*math.cos(14*Z+c_)+.09*math.sin(37*X+c_)*math.sin(33*Z+a))
        ball((x,y+2+r.uniform(-1,2),.5+s*.5),(s,s*.8,s*r.uniform(.8,1.5)),m,None,0,40,f)
    for i in range(70): x=-26+i*.75+r.uniform(-.3,.3);h=r.uniform(.5,1.3);tube([(x,y-1.1,0),(x+r.uniform(-.15,.15),y-1.1,h)],[.05,.01],m,None,0,5)
    for i in range(15):
        x=-36+i*5.1+r.uniform(-1.4,1.4);h=r.uniform(4.5,7);tp=(x+r.uniform(-.8,.8),y+2,h);tube(bez((x,y+2,0),(x,y+2,h*.6),tp),.10,m,None,0,6)
        for k in range(13): a=k*.49;tube(bez(tp,(tp[0]+math.cos(a)*.9,tp[1],tp[2]+.7),(tp[0]+math.cos(a)*2.0,tp[1]+math.sin(a)*.4,tp[2]-.25+.5*math.sin(a)),6),[.05,.14,.17,.14,.08,.02],m,None,0,6)
    if lit: box((-6.2,y-1.3,2.1),(2.6,1.6,1.5),m,None,0);box((-6.2,y-1.3,3.1),(3.3,2.1,.16),m,None,0);[box((-6.2+x,y-1.3,.6),(.14,.14,1.6),m,None,0) for x in(-1,1)];box((-6.5,y-2.13,2.2),(.55,.03,.6),mat('#ffb04a',1,0,2.4),None,0,0)
def boat(p=(0,0,0),rz=0,L=3.3,rr=0):
    e=empty(p);e.rotation_euler=(rr,0,rz);V=[];F=[];n=28;q=8
    for i in range(n+1):
        u=i/n*2-1;w=.66*(1-abs(u)**2.8)+.03;z=.36+.55*abs(u)**3.2;bt=-.10+.62*abs(u)**3.2
        for j in range(q+1): a=(j/q-.5)*2;V.append((u*L,a*w,bt+(z-bt)*abs(a)**2.2))
    F=[(i*(q+1)+j,(i+1)*(q+1)+j,(i+1)*(q+1)+j+1,i*(q+1)+j+1) for i in range(n) for j in range(q)];o=new('boat',V,F);x=o.modifiers.new('t','SOLIDIFY');x.thickness=.05;x.offset=0;fin(o,mat(WD,.8,.3,k_='woodx'),e,.014)
    for s in(-1,1): tube([(V[i*(q+1)+(q if s>0 else 0)]) for i in range(n+1)],.045,mat('#7a5a3c',.7,.25,k_='woodx'),e,.010,10)
    for x in(-1.7,-.55,.6,1.75): box((x,0,.24),(.34,1.02 if abs(x)<1 else .84,.06),mat('#6d4f36',.8,.3,k_='wood'),e,.010,.02)
    return e
def lantern(p,par=None,e=120,c=(1,.62,.26)):
    k=empty(p,par);m=mat('#2b2622',.5,.1,sp=.7);tube([(0,0,-.16),(0,0,-.11)],.11,m,k,.007,16);tube([(0,0,.12),(0,0,.17)],.10,m,k,.007,16);ball((0,0,.0),(.085,.085,.125),mat('#ffc266',1,0,7),k,0,16);[tube([(.10*math.cos(a),.10*math.sin(a),-.13),(.10*math.cos(a),.10*math.sin(a),.14)],.008,m,k,0,6) for a in(.6,2.2,3.7,5.3)];tube([(-.10,0,.14),(0,0,.32),(.10,0,.14)],.009,m,k,0,6)
    if e: l=lamp((0,0,0),e,c,.09);l.parent=k;l.location=(0,-.16,.02)
    return k
def hat(h):
    m=mat('#b08a4e',.9,.3,k_='cloth');loft([(.20,.66,.66,.03),(.30,.52,.52,.03),(.47,.28,.28,.03),(.64,.06,.06,.03),(.66,.01,.01,.03)],m,h.e,.012)
def crop(c):
    def f(h):
        m=mat(c,.5,.25,sp=.4);ball((0,.05,.06),(.425,.395,.455),m,h.e,0,40,lambda x,y,z:(x,max(y,-.72 if z>.55 else -.04),z));r=random.Random(3)
        for i in range(13): a=(i/12-.5)*2.1;x=math.sin(a)*.39;y=-math.cos(a)*.35;l=.10+.05*r.random();tube(bez((x*.5,y*.4,.51),(x,y*1.06,.43),(x*1.04+.04,y*1.09,.37-l),7),[.05,.065,.07,.065,.055,.04,.01],m,h.e,.005,10)
    return f
def longhair(c,hide=.5):
    def f(h):
        m=mat(c,.28,.2,sp=.9);r=random.Random(5);ball((0,.06,.06),(.435,.40,.47),m,h.e,0,40,lambda x,y,z:(x,max(y,-.70 if z>.5 else -.02),z))
        for i in range(44):
            a=(i/43-.5)*2*2.75;x=math.sin(a)*.42;y=-math.cos(a)*.40;
            if abs(a)<.34*(1-hide)*2: continue
            d=r.uniform(.95,1.35);tube(bez((x*.35,y*.35,.52),(x*1.12,y*1.12,.30),(x*(1.0+.1*r.random()),y*1.04,-d*.62),9),[.05,.06,.065,.062,.06,.055,.045,.03,.008],m,h.e,.003,8)
    return f
IND='#2e4666'
def mek(p,rz,par=None,**k):
    m=Man(p,rz,'#b97a4f',IND,'#3c3328',crop('#15100e'),k=.80,build=.80,brow='#15100e',lip='#8a4a3a',bw=11,sz=.86,**k);m.root.parent=par;return m
def chuen(p,rz,par=None,**k):
    m=Man(p,rz,'#8f5a3a','#4b4a3c','#2f3a33',bald('#b9b4aa'),k=.86,build=.92,old=True,brow='#c9c3b8',stache='#c9c3b8',sz=.84,**k);hat(m.hd);m.root.parent=par;return m
def ghost(p,rz,par=None,hide=.5,**k):
    m=Man(p,rz,'#8fa39b','#b9c2b6','#8d978c',longhair('#0a0c0e',hide),k=.80,build=.80,brow='#2b2f2f',lip='#4d5c5c',bw=7,sz=.8,**k);m.root.parent=par;return m
def sit(m,fw=.42): m.legs(((-.24,-fw,.03),(.24,-fw,.03)),((.10,-fw*.8,-.16),(-.10,-fw*.8,-.16)),'#8a5a3c')
def lap(m): [m.arm(s,(s*.42,-.08,.24),(s*.13,-.42,.06),'open',(-1.1,0,0)) for s in(-1,1)]
def crowd(e,wom=1,gz=.55):
    a=Man((-.55,.02,.36),.35,'#a86f4a','#6b3d3d','#3a3f4a',bun('#3a3330'),k=.76,build=.95,brow='#2b1c1a',sz=.82,bw=8);a.root.parent=e;a.hd.set('tired',look=(.2,.4));sit(a);lap(a)
    b=Man((.6,.05,.36),.15,'#9a6242','#7a7f6a','#3b3a34',capf('#4d4638','#3a342a'),k=.80,build=1.,brow='#17100c',stache='#1d1512',sz=.82);b.root.parent=e;b.hd.set('neutral',look=(-.3,.4),blink=.3);sit(b);lap(b)
    if wom: g=ghost((1.72,.05,.36),-.25,e,.9);g.hd.set('neutral',look=(0,.6),blink=.5);g.hd.e.rotation_euler=(.35,0,.1);sit(g);lap(g)
def nightset(): 
    world((.05,.11,.16),.9);sky();water();bank();mist();sun((62,0,-168),.55,(.50,.72,1),.25);sun((50,0,25),.75,(.38,.58,.88),.2)
def reeds(x,y,n=16,c='#050b0d',w=1.2,h=1.9,seed=2):
    r=random.Random(seed);m=mat(c,.9,.2)
    for i in range(n):
        a=x+r.uniform(-w,w)/2;l=r.uniform(.5,1)*h;k=r.uniform(-.5,.5);b=y+r.uniform(-.2,.2);tube(bez((a,b,-.1),(a+k*.2,b,l*.6),(a+k,b,l),7),[.022,.022,.02,.018,.014,.009,.003],m,None,0,6)
        if i%4==0: tube([(a+k*.5,b,l*.8),(a+k*.62,b,l*.98)],.035,mat('#1a120c',.9,.2),None,0,8)
def f1(t,d,tk):   # เรือกลางแม่น้ำ
    nightset();e=boat((0,0,0),.10);crowd(e)
    m=mek((-1.72,.0,.36),.75,e);m.hd.set('neutral',look=(.7,0));sit(m);lap(m)
    u=chuen((2.55,.1,1.18),-.45,e);u.hd.set('tired',look=(-.5,.2));u.legs();u.arm(-1,(-.42,-.20,.42),(-.10,-.44,.62),'hold',(1.2,0,0));u.arm(1,(.44,-.20,.30),(.02,-.46,.34),'hold',(1.2,0,0));tube([(2.35,-.55,3.0),(3.0,-.25,-.3)],.032,mat('#8a7048',.7,.2),e,.008,10)
    tube([(-2.95,0,.75),(-2.95,0,1.75),(-2.65,0,1.85)],.028,mat(DK),e,.008,8);lantern((-2.62,-.02,1.52),e,70);lantern((1.15,.42,.62),e,26)
    l=lamp((2.0,-1.1,2.35),16,(1,.66,.34),.2);reeds(-3.9,-4.4,30,h=2.2);reeds(1.9,-5.2,18,h=1.25,seed=5)
    cam((-1.9,-9.2,2.0),(.05,0,1.25),47)
def f2(t,d,tk):   # เมฆนับคน
    nightset();e=boat((0,0,0),.10);crowd(e)
    m=mek((-1.72,-.1,.36),.15,e);m.hd.set('shock',look=(.75,.05));sit(m);m.arm(1,(.44,-.18,.30),(.20,-.52,.60),'point',(2.3,0,.3));m.arm(-1,(-.42,-.08,.24),(-.13,-.42,.06),'open',(-1.1,0,0))
    lantern((-2.35,-.62,.95),e,26);lamp((.2,-1.5,1.7),9,(1,.66,.36),.2);cam((-2.5,-3.0,1.50),(-1.05,0,1.25),44,2.9,0,1.6)
def f3(t,d,tk):   # ป้ายกฎที่ท่า
    world((.05,.11,.16),.8);sky();water();bank();mist()
    for i in range(9): box((-.2+.02*(i%3),-2.2+i*.42,.52),(3.1,.37,.07),mat('#54402f',.85,.35,k_='woodx'),None,.010,.02)
    for x in(-1.55,1.35): [tube([(x,y,-.5),(x,y,1.25)],.085,mat(DK,.9,.3),None,.010,12) for y in(-2.0,1.2)]
    for x in(-.95,.95): tube([(x,.5,.5),(x,.5,2.75)],.07,mat('#4a3727',.9,.3,k_='wood'),None,.010,12)
    F='font-family="Kanit" font-weight="600"';L=['๑. เที่ยงคืนแล้ว ใครเรียก ต้องรับทุกคน','๒. นับคนตอนลง กับตอนขึ้นฝั่ง ต้องเท่ากัน','๓. ถ้าเกิน อย่าหันไปมองท้ายเรือ','๔.']
    b='<rect width="1000" height="720" fill="#6a4d35"/>'+''.join(f'<path d="M0,{i*120+r*9} q250,{14-r*9} 500,0 t500,0" stroke="#4d3625" stroke-width="{3+r%3}" fill="none" opacity=".7"/>' for i in range(7) for r in range(4))+''.join(f'<rect y="{i*240-4}" width="1000" height="8" fill="#2d1f15"/>' for i in(1,2))
    b+=txt('เรือเที่ยวสุดท้าย',500,110,84,'#efe2c2')+''.join(txt(x,70,225+i*118,49,'#e7d9b8',a='start',wt=500) for i,x in enumerate(L))+''.join(f'<path d="M{130+k*14},{545+k*13%50} L{860-k*9},{600-k*17%60}" stroke="#24170f" stroke-width="{9+k%4*3}" stroke-linecap="round"/>' for k in range(9))
    sign((0,.42,1.95),(2.25,.08,1.55),b,1000,720,(R(-3),0,R(1.5)),0,None,.014,'#54402f');lantern((-1.12,.05,2.35),None,30);lamp((-.1,-1.0,2.6),34,(1,.72,.42),.3);tube([(-1.12,.5,2.72),(-1.12,.05,2.68)],.02,mat(DK),None,0,8);sun((58,0,-155),.5,(.5,.72,1),.05);cam((.45,-4.0,1.75),(-.02,.4,1.86),43)
def f4(t,d,tk):   # คนท้ายเรือ
    nightset();e=boat((0,0,0),.0);g=ghost((.3,.05,.36),-.05,e,.35);g.hd.set('neutral',look=(0,-.15));g.hd.e.rotation_euler=(.16,.10,0);sit(g);lap(g);lantern((-.75,-.45,.75),e,9);area((1.8,-2.6,3),(.3,0,1.2),26,(.45,.75,.85),1.2)
    for i in range(10): ball((.3+.3*math.sin(i*2.4),-.45-.05*(i%3),.28),(.05,.04,.012),mat('#9fc3c6',.05,0,sp=1),e,0,10)
    cam((-.15,-2.55,1.20),(.28,0,1.22),43,2.5,0,1.8)
def f5(t,d,tk):   # ความทรงจำ ลุงสอนพายเรือ
    world((1,.80,.55),.9);sky(1);water('#8a7a50',.14);bank(19,'#8b8a52',1,0);mist(5,'#ffe4ae',.13);sun((52,0,-140),3.2,(1,.78,.48),.06);sun((48,0,30),1.5,(1,.86,.66),.2)
    e=boat((0,0,0),.08);u=chuen((.75,.05,.36),.55,e);u.hd.set('happy',look=(-.6,.2));sit(u);u.arm(-1,(-.55,-.16,.36),(-.80,-.40,.62),'open',(1.7,0,-.5));u.arm(1,(.42,-.08,.24),(.13,-.42,.06),'open',(-1.1,0,0))
    m=mek((-.75,.02,.36),-.50,e);m.hd.set('happy',look=(.6,-.1));sit(m);m.arm(-1,(-.52,-.20,.40),(-.56,-.42,.66),'hold',(1.4,0,0));m.arm(1,(.30,-.26,.22),(-.30,-.50,.28),'hold',(1.2,0,.4));tube([(-1.52,-.20,1.55),(-1.10,-.95,-.1)],.026,mat('#a5814e',.7,.2),e,.008,10)
    cam((-.9,-5.6,1.65),(.0,0,1.02),47)
