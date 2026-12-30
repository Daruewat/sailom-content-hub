from t3 import *
import t3
rn=random.Random(4)
def plaid(a,b,c): return svg(f'<rect width="256" height="256" fill="{a}"/>'+''.join(f'<rect x="{i*64}" width="26" height="256" fill="{b}" opacity=".75"/><rect y="{i*64}" width="256" height="26" fill="{b}" opacity=".75"/><rect x="{i*64+42}" width="5" height="256" fill="{c}"/><rect y="{i*64+42}" width="256" height="5" fill="{c}"/>' for i in range(4)),256,256)
def flower(bg,f1,f2):
    r=random.Random(2);b=''
    for i in range(16):
        x,y,k_=32+64*(i%4)+(32 if i//4%2 else 0),32+64*(i//4),.8+.35*r.random();g_=''.join(f'<circle cx="{11*math.cos(k*1.257):.1f}" cy="{11*math.sin(k*1.257):.1f}" r="8" fill="{f1 if i%2 else f2}"/>' for k in range(5))+'<circle r="6" fill="#ffe08a"/>'
        for d in(-256,0,256): b+=f'<g transform="translate({x+d} {y}) scale({k_:.2f})">{g_}</g>'
    return svg(f'<rect width="256" height="256" fill="{bg}"/>'+b,768,768,None,'0 0 256 256')
class Man:
    """คนหนึ่งคน: สะโพกอยู่ที่ (x,y,z) หันหน้าไป -y"""
    def __init__(s,p,rz,skin,shirt,pants,hair,k=1.,build=1.,neck=.0,jaw=.16,hr=(.40,.38,.46),sleeve=None,dress=False,**fk):
        s.root=empty(p);s.root.rotation_euler=(0,0,rz);s.root.scale=(k,)*3;s.chest=empty((0,0,0),s.root);s.sk=skin;s.sh=shirt;b=build;s.b=b
        ms=mat('#fff',.85,.08,img=shirt,k_='cloth') if shirt.endswith('.png') else mat(shirt,.85,.10,k_='cloth');s.ms=ms;s.msl=ms if sleeve is None else mat(sleeve,.85,.1)
        loft([(-.09,.30*b,.22*b,0),(.12,.29*b,.21*b,0),(.36,.31*b,.21*b,0),(.56,.335*b,.20*b,0),(.68,.29*b,.17*b,.01),(.755,.15,.125,.02)],ms,s.chest)
        if dress: loft([(-.95,.50*b,.40*b,0),(-.5,.42*b,.33*b,0),(-.06,.31*b,.225*b,0)],ms,s.root)
        tube([(0,.02,.70),(0,.0,.90)],.092,mat(skin,.55,.07,sss=.10),s.chest)
        s.hd=Head(s.chest,skin,hr,jaw,**fk);s.hd.e.location=(0,-.02,1.16+neck);hair(s.hd)
        s.pants=pants
        s.parts=[]
    def arm(s,side,elbow,wrist,pose='open',rot=(0,0,0),long=False):
        a=(side*.30*s.b,0,.62);m=mat(s.sk,.55,.07,sss=.10);e,w=Vector(elbow),Vector(wrist);A=Vector(a);mid=(A+e)/2+(e-A).normalized()*.02
        if long: o=[tube(bez(a,elbow,tuple(e+(w-e)*.5),8)+[tuple(e+(w-e)*.93)],[.105,.10,.095,.09,.085,.08,.078,.075,.078],s.msl,s.chest)]
        else: o=[ball(tuple(A+Vector((side*-.01,0,-.005))),(.125,.12,.125),s.msl,s.chest,.010,18),tube(bez(a,tuple(mid),tuple(A+(e-A)*.80),7),[.10,.106,.11,.114,.118,.122,.125],s.msl,s.chest),tube(bez(tuple(A+(e-A)*.6),elbow,wrist,9),[.075,.073,.07,.068,.064,.060,.056,.052,.05],m,s.chest)]
        h=hand(s.chest,wrist,rot,s.sk,pose,1.25,side);ball(wrist,.052,m,s.chest,.0);return h
    def legs(s,kn=((-.15,-.02,-.5),(.15,-.02,-.5)),ft=((-.16,.0,-1.0),(.16,.0,-1.0)),shoe='#d9d2c4'):
        for i in(0,1):
            tube(bez((-.125+.25*i,0,-.03),kn[i],ft[i],9),[.115,.135,.14,.13,.125,.12,.115,.11,.11],mat(s.pants,.85,.12,k_='cloth'),s.root);x,y,z=ft[i];ball((x,y-.07,z-.045),(.10,.17,.065),mat(shoe,.7,.08),s.root)
def curls(c,n=95):
    def f(h):
        m=mat(c,.6,.25,sp=.4);r=random.Random(1)
        ball((0,.06,.11),(.425,.385,.43),m,h.e,0,32)
        k=0
        while k<n:
            a,z=r.uniform(-math.pi,math.pi),r.uniform(-.25,1);q=math.sqrt(1-z*z);x,y=q*math.sin(a),-q*math.cos(a)
            if y<.1 and z<.66-.25*abs(x): continue
            ball((x*.42,y*.38+.05,z*.45+.10),r.uniform(.085,.125),m,h.e,.009,14);k+=1
    return f
def rollers(c,rc):
    def f(h):
        m=mat(c,.5,.2,sp=.5);cap=lambda x,y,z:(x,y,z if (y>-.15 or z>.42) else .42);ball((0,.045,.05),(.435,.41,.475),m,h.e,.010,40,lambda x,y,z:(x,max(y,-.80 if z>.62 else -.12),z))
        ball((0,0,0),h.r,m,h.e,.006,72,lambda x,y,z:(lambda q,g:(q[0]*g,q[1]*g,q[2]*g))(h.sh(x,y,z),.965+.075*min(1,max(0,(z-(.60-.75*abs(x)**1.6 if y<0 else -.5)+.06)/.13))))
        for i in range(3):
            for j in range(4-(i==2)):
                a=(j-1.5+(.5 if i==2 else 0))*.52;b=1.02-i*-.0+i*.30;y,z=-.36*math.cos(b)*.9,.50*math.sin(b)+.045;x=math.sin(a)*.42*(1 if i==0 else .86-.2*i)
                y=[-.27,-.02,.22][i];z=[.43,.56,.50][i]-.32*x*x*1.4
                d=.095;o=tube([(x-d*.95,y,z-.10*x*(1 if 1 else 0)),(x+d*.95,y,z-.10*(x+d))],.088,mat(rc,.6,.08),h.e,.009,18);tube([(x-d*.99,y,z-.10*x),(x+d*.99,y,z-.10*(x+d))],.05,m,h.e,0,12)
        for s_ in(-1,1): ball((s_*.36,-.06,-.02),(.07,.10,.20),m,h.e,.009,16)
    return f
def flop(c):
    def f(h):
        m=mat(c,.45,.22,sp=.5);r=random.Random(7);ball((0,.05,.065),(.432,.40,.47),m,h.e,0,40,lambda x,y,z:(x,max(y,-.78 if z>.5 else -.05),z))
        for i in range(17):                                        # ปอยหน้าม้า
            a=(i/16-.5)*2.5;x=math.sin(a)*.40;y=-math.cos(a)*.355;w=.10;L=.13+.05*r.random()+.10*abs(math.sin(a))**4;top=(x*.45,y*.30,.52);md=(x*.98,y*1.12,.40);en=(x*1.08+.05*r.uniform(-1,1)+.03,y*1.08,.40-L);tube(bez(top,md,en,8),[.05,.075,.085,.085,.075,.058,.035,.006],m,h.e,.008,12)
        for i in range(16):
            a=math.pi*(.42+i/15*1.16);x=math.sin(a)*.42;y=-math.cos(a)*.39;tube(bez((x*.4,y*.4,.53),(x*1.1,y*1.1,.34),(x*1.02,y*1.04+.02,-.10-.08*r.random()),8),[.06,.09,.10,.10,.095,.08,.05,.008],m,h.e,.008,12)
    return f
def ton(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#d99b68',svg('<rect width="256" height="256" fill="#1f9c8f"/>'+''.join(f'<rect y="{i*64}" width="256" height="20" fill="#f3c33b"/>' for i in range(4)),256,256),'#33405f',curls('#241713'),build=.93,brow='#1b100c',**k)
    # ผ้าขาวม้าคล้องคอ
    pl=mat('#fff',.9,.08,img=svg('<rect width="128" height="128" fill="#f4ead8"/>'+''.join(f'<rect x="{i*32}" width="14" height="128" fill="#c8372d" opacity=".8"/><rect y="{i*32}" width="128" height="14" fill="#c8372d" opacity=".8"/>' for i in range(4)),128,128))
    P=[(-.20,-.235,.18),(-.21,-.235,.42),(-.20,-.17,.66),(-.15,.05,.80),(0,.15,.83),(.15,.05,.80),(.20,-.17,.66),(.21,-.235,.42),(.20,-.235,.26)]
    V=[];F=[];uv=[]
    Q=[]
    for i in range(len(P)-1): Q+=[tuple(Vector(P[i]).lerp(Vector(P[i+1]),t/5)) for t in range(5)]
    Q.append(P[-1])
    for i,q in enumerate(Q):
        t=i/(len(Q)-1);out=Vector((q[0],q[1]-.05,0));n=Vector((0,0,1)) if .3<t<.7 else Vector((1,0,0));wd=.07
        for s_ in(-1,1): v=Vector(q)+n*wd*s_;V.append(tuple(v));uv.append((.5+.5*s_,i*.16))
    F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(Q)-1)];o=new('pk',V,F,uv);x=o.modifiers.new('t','SOLIDIFY');x.thickness=.03;x.offset=0;x=o.modifiers.new('s','SUBSURF');x.render_levels=2;fin(o,pl,m.chest,0);return m
def pa(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#eab78d',flower('#7a3f93','#ffb3c7','#fff1d6'),'#7a3f93',rollers('#3a2320','#ff7fa6'),build=1.18,jaw=.05,hr=(.43,.39,.44),dress=True,fem=True,brow='#4a2a22',bw=9,lip='#c92f45',**k)
    tube([(.16*math.sin(a),-.20*math.cos(a)*1.0-.02,.70-.10*math.cos(a)) for a in [i*2*math.pi/24 for i in range(25)]],.014,mat('#f2b705',.25,0,sp=1),m.chest,.004,8,False);return m
def nat(p=(0,0,0),rz=0,**k): return Man(p,rz,'#f0c39d','#d59a2f','#3b4660',flop('#2b1c1a'),build=.95,brow='#2b1c1a',**k)

# ---------------- ชาวบ้านในซอย
def glasses(h,c='#2b2b33',r=.135):
    m=mat(c,.3,0,sp=.8)
    for x in(-.158,.158): tube([(x+r*math.cos(a),-.40-.012*math.sin(a)+.10*abs(x)*0,.035+r*math.sin(a)) for a in [i*2*math.pi/22 for i in range(23)]],.013,m,h.e,0,8,False)
    tube([(-.03,-.415,.05),(.03,-.415,.05)],.012,m,h.e,0,8);[tube([(x*.29,-.385,.05),(x*.40,-.15,.05),(x*.41,.0,.03)],.011,m,h.e,0,8) for x in(-1,1)]
def capf(c,c2):
    def f(h):
        m=mat(c,.6,.1,k_='cloth');ball((0,.05,.03),(.425,.40,.46),mat('#1d1614',.6,.2),h.e,0,30,lambda x,y,z:(x,max(y,-.55 if z>.5 else -.02),z));ball((0,.03,.20),(.435,.42,.36),m,h.e,.010,32,lambda x,y,z:(x,y,max(z,.02)))
        V=[];n=14
        for i in range(n+1): a=(i/n-.5)*2.0;V+=[(math.sin(a)*.42,.03-math.cos(a)*.41,.215),(math.sin(a)*.47,.03-math.cos(a)*.70,.17-.05*abs(a))]
        o=new('brim',V,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]);x=o.modifiers.new('s','SOLIDIFY');x.thickness=.03;fin(o,mat(c2,.6,.1),h.e,0);ball((0,.03,.56),.03,mat(c2),h.e,.006,12)
    return f
def bun(c):
    def f(h):
        m=mat(c,.6,.22,sp=.4);ball((0,.045,.05),(.43,.40,.465),m,h.e,.010,40,lambda x,y,z:(x,max(y,-.80 if z>.66 else -.12),z));ball((0,.12,.56),(.17,.16,.15),m,h.e,.010,20);tube([(-.22,.12,.60),(.22,.12,.56)],.014,mat('#c23b2e'),h.e,.005,8)
    return f
def twin(c,rb):
    def f(h):
        m=mat(c,.5,.22,sp=.5);ball((0,.05,.065),(.43,.40,.47),m,h.e,.010,40,lambda x,y,z:(x,max(y,-.78 if z>.42 else -.05),z))
        for s_ in(-1,1): ball((s_*.42,.10,.34),(.16,.15,.16),m,h.e,.010,20);ball((s_*.33,.07,.29),.06,mat(rb),h.e,.007,14)
        for i in range(9): a=(i/8-.5)*1.9;x=math.sin(a)*.40;y=-math.cos(a)*.372;tube(bez((x*.5,y*.5,.50),(x,y*1.05,.42),(x*1.05,y*1.08,.21),7),[.05,.075,.085,.085,.08,.065,.02],m,h.e,.006,10)
    return f
def bald(c):
    def f(h):
        m=mat(c,.7,.25)
        for s_ in(-1,1):
            for k in range(4): ball((s_*(.395-.01*k),.06+.09*k,.02+.03*(k%2)),(.055,.09,.11),m,h.e,.008,14)
        tube(bez((-.05,-.05,.46),(.0,-.02,.62),(.16,-.02,.60),7),.007,m,h.e,0,6)
    return f
CHK=lambda a,b,c:svg(f'<rect width="256" height="256" fill="{a}"/>'+''.join(f'<rect x="{i*64}" width="30" height="256" fill="{b}" opacity=".7"/><rect y="{i*64}" width="256" height="30" fill="{b}" opacity=".7"/><rect x="{i*64+44}" width="6" height="256" fill="{c}"/><rect y="{i*64+44}" width="256" height="6" fill="{c}"/>' for i in range(4)),256,256)
def win(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#c98a58','#e9e6dc','#39435a',capf('#2f6fb5','#1f4c82'),build=1.02,brow='#17100c',stache='#1d1512',**k);v=mat('#f47b20',.7,.08,k_='cloth')
    loft([(-.07,.325,.245,0),(.12,.315,.235,0),(.36,.335,.235,0),(.56,.35,.225,0),(.67,.30,.19,.01)],v,m.chest,.012);box((0,-.245,.33),(.03,.02,.66),mat('#fff3c4'),m.chest,0,0);sign((.17,-.255,.46),(.17,.012,.17),'<rect width="200" height="200" rx="20" fill="#fff"/>'+txt('9',100,155,170,'#d3362b'),200,200,(0,0,.0),0,m.chest,.004);[box((x,-.235,.14),(.14,.02,.05),mat('#ffe95a',.4,0,.3),m.chest,0,0) for x in(-.18,.18)];return m
def yai(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#dba37a',flower('#3f7f8f','#ffe0c2','#ffffff'),'#7d2f3f',bun('#e9e6e0'),k=.88,build=.98,jaw=.10,fem=False,old=True,brow='#cfc9c0',bw=9,lip='#a5493c',**k);loft([(-.95,.36,.30,0),(-.5,.345,.28,0),(-.06,.31,.23,0)],mat('#fff',.85,.08,img=CHK('#7d2f3f','#d8a24a','#f7e3b5'),k_='cloth'),m.root);return m
def kid(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#efbd93',svg('<rect width="256" height="256" fill="#ffd23f"/>'+''.join(f'<circle cx="{32+64*(i%4)}" cy="{32+64*(i//4)}" r="13" fill="#fff"/>' for i in range(16)),256,256),'#d9546e',twin('#2a1a16','#ef5b7b'),k=.62,build=.98,hr=(.46,.43,.48),jaw=.05,brow='#2a1a16',bw=9,**k);glasses(m.hd,'#d3362b');return m
def lung(p=(0,0,0),rz=0,**k):
    m=Man(p,rz,'#c78c5f','#f1ede2','#4b5a86',bald('#cfcac2'),build=1.16,old=True,brow='#d8d3ca',stache='#e6e1d8',sleeve='#c78c5f',**k);loft([(-.92,.42,.34,0),(-.5,.40,.32,0),(-.03,.36,.265,0)],mat('#fff',.85,.08,img=CHK('#2f5d8c','#7fb3d9','#e8c15a'),k_='cloth'),m.root);return m
class Dog:
    def __init__(s,p,rz,t=0,up=False,coin=False,k=1.):
        s.r=empty(p);s.r.rotation_euler=(0,0,rz);s.r.scale=(k,)*3;w,b=mat('#f4efe4',.8,.12,k_='cloth'),mat('#a8683a',.8,.2,k_='cloth');bd=empty((0,0,.42),s.r);bd.rotation_euler=(-1.05 if up else 0,0,0)
        ball((0,.18,0),(.19,.36,.185),w,bd,.010,24);ball((.06,.30,.05),(.15,.18,.15),b,bd,0,18);tail=bez((0,.50,.06),(0,.66,.18),(.12*math.sin(t*16),.66,.36),7);tube(tail,[.055,.05,.047,.043,.04,.035,.02],b,bd,.008,10)
        for x in(-.11,.11): tube([(x,-.02,-.05),(x,-.04,-.36)] if not up else [(x,-.02,-.05),(x*1.1,-.22,-.24)],[.06,.05],w,bd,.008,12);tube([(x,.36,-.05),(x,.38,-.36)] if not up else [(x,.40,-.02),(x,.46,-.22)],[.075,.055],w,bd,.008,12)
        h=empty((0,-.16,.62) if not up else (0,-.05,.94),s.r);h.rotation_euler=(.0,.10*math.sin(t*3),0);ball((0,0,0),(.215,.20,.195),w,h,.010,28);ball((.10,-.06,.05),(.13,.15,.13),b,h,0,18);ball((0,-.17,-.055),(.105,.12,.08),w,h,.008,20);ball((0,-.285,-.015),(.042,.032,.032),mat('#1d1512',.2,0,sp=1),h,0,14)
        for x in(-1,1): ball((x*.20,.02,.07),(.05,.085,.15),b,h,.008,16).rotation_euler=(0,x*.35,0);ball((x*.082,-.178,.05),(.036,.022,.044),mat('#120c0a',.1,0,sp=1),h,0,14);ball((x*.082+.012,-.198,.066),.0115,mat('#fff',1,0,1),h,0,8)
        tube([(.17*math.cos(a),.05+.0*a-.02,-.18+.05*math.sin(a)) for a in [i*2*math.pi/16 for i in range(17)]],.022,mat('#d3362b',.5),h,.005,8,False)
        if coin: tube([(0,-.33,-.10),(0,-.36,-.10)],.085,mat('#f1b91f',.2,.03,.15,sp=1),h,.007,24)
        else: ball((0,-.235,-.115),(.035,.05,.014),mat('#e8788a',.4),h,.004,12)
def bike(p,rz,c='#c8352b'):
    e=empty(p);e.rotation_euler=(0,0,rz);bk=mat('#1c1c20',.6,.1);mt=mat('#b9bec6',.25,.05,sp=1);r=mat(c,.3,.05,sp=.8)
    for x in(-.62,.62): tube([(x+.27*math.cos(a),0,.30+.27*math.sin(a)) for a in [i*2*math.pi/24 for i in range(25)]],.062,bk,e,.008,12,False);tube([(x,-.05,.30),(x,.05,.30)],.10,mt,e,.006,16)
    tube([(-.62,0,.30),(-.48,0,.72),(-.44,0,.98)],.035,mt,e,.008);tube([(-.44,-.30,1.02),(-.44,.30,1.02)],.026,bk,e,.006);ball((-.56,0,.86),(.10,.12,.11),r,e,.008,20);ball((-.655,0,.86),(.03,.08,.08),mat('#fff6cf',.1,0,.7),e,.005,16)
    loft([(.36,.34,.11,0),(.52,.40,.14,0),(.66,.30,.13,0)],r,e);box((.22,0,.72),(.78,.26,.11),bk,e,.010,.05);tube([(.05,-.12,.28),(.75,-.14,.26)],[.045,.055],mt,e,.007);box((.60,0,.50),(.36,.16,.16),r,e,.010,.05);[tube([(-.44,y,1.02),(-.42,y*1.15,1.22)],.010,mt,e,0,8) for y in(-.24,.24)];[ball((-.42,y,1.27),(.02,.07,.05),mt,e,.006,14) for y in(-.28,.28)];return e
