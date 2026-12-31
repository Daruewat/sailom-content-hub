"""ร้านป้าแจ๋ว ตอนที่ 3: หมาเปิดร้านแข่งป้าแจ๋ว"""
from ep2 import *
import bpy
VE={}                                                   # เวลาที่พูดจบของแต่ละฉาก (วินาที) เติมจากไฟล์งาน
def decal(p,w,h,body,vw,vh,s=1.,par=None,al=1.):
    q=new('dc',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);e=empty(p,par);e.scale=(max(.01,s),)*3
    m=bpy.data.materials.new('b');m.use_nodes=True;nt=m.node_tree;bs=nt.nodes['Principled BSDF'];im=nt.nodes.new('ShaderNodeTexImage');im.image=bpy.data.images.load(svg(body,vw,vh));nt.links.new(im.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=.95;bs.inputs['Base Color'].default_value=(0,0,0,1);nt.links.new(im.outputs[1],bs.inputs['Alpha']);fin(q,m,e,0);q.visible_shadow=False;return e
HEART='<path d="M100,176 C20,120 10,60 50,38 C80,24 98,46 100,62 C102,46 120,24 150,38 C190,60 180,120 100,176Z" fill="#ff5f8f" stroke="#2a1a14" stroke-width="9" stroke-linejoin="round"/>'
def bubble(p,body,s=1.): return decal(p,1.35,.92,'<ellipse cx="330" cy="215" rx="300" ry="185" fill="#fff" stroke="#2a1a14" stroke-width="10"/>'+body,660,450,s)
def bone(p,rot=(0,0,0),s=1.,par=None):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3;m=mat('#fdf3dc',.6,.08);tube([(-.13,0,0),(.13,0,0)],.034,m,e,.008,14);[ball((x,0,z),(.045,.038,.045),m,e,.008,14) for x in(-.145,.145) for z in(-.034,.034)];return e
def bag(p,rot=(0,0,0),s=1.,par=None):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3;box((0,0,0),(.36,.18,.42),mat('#58a9e0',.7,.08),e,.009,.03);sign((0,-.094,0),(.30,.008,.34),'<rect width="300" height="340" fill="#58a9e0"/><circle cx="150" cy="130" r="98" fill="#fff"/><g fill="#a8683a" transform="translate(150 134) scale(1.7)"><ellipse cy="14" rx="26" ry="21"/><ellipse cx="-30" cy="-10" rx="10" ry="13"/><ellipse cx="-11" cy="-26" rx="10" ry="13"/><ellipse cx="11" cy="-26" rx="10" ry="13"/><ellipse cx="30" cy="-10" rx="10" ry="13"/></g>'+txt('ร้านไอ้ด่าง',150,300,56,'#fff'),300,340,(0,0,0),0,e,0);tube(bez((-.10,0,.20),(0,0,.42),(.10,0,.20),9),.012,mat('#fff'),e,.005,8,False);return e
def dshop(promo=1):
    """ร้านไอ้ด่าง: แผงฟ้าขาว ฝั่งตรงข้ามร้านป้า"""
    for i in range(9): box((-2.4+i*.6,2.0,.8),(.58,.08,3.8),mat(['#bfe0f2','#d8eef8','#a9d3ec'][i%3],.8,.12,k_='wood'),None,.006,.01)
    box((0,0,-.52),(4.6,.62,1.0),mat('#3f86c9',.6,.12,k_='woodx'));box((0,-.03,.03),(4.8,.80,.09),mat('#f7efe0',.45,.1,sp=.5));lamp((.2,.75,2.0),26,(1,.92,.8),.4)
    for i in range(7): sign((-1.95+i*.65,-.325,-.52),(.5,.03,.75),'<rect width="200" height="300" fill="#58a9e0"/><g fill="#fff" transform="translate(100 150) scale(1.5)"><ellipse cy="14" rx="26" ry="21"/><ellipse cx="-30" cy="-10" rx="10" ry="13"/><ellipse cx="-11" cy="-26" rx="10" ry="13"/><ellipse cx="11" cy="-26" rx="10" ry="13"/><ellipse cx="30" cy="-10" rx="10" ry="13"/></g>',200,300,(0,0,0),0,None,.008)
    for r in range(3):
        z=.55+r*.62;box((0,1.72,z-.04),(4.8,.42,.06),mat('#e9dcc0',.6,.1,k_='woodx'));rr=random.Random(r+5)
        for i in range(13):
            x=-2.2+i*.37;k=rr.randrange(4)
            if k==0: [egg((x+a*.10,1.62,z+.10)) for a in(-1,0,1)]
            elif k==1: tube([(x,1.65,z),(x,1.65,z+.30)],.11,mat('#cfe9f5',.2,0,sp=.8),None,.008,16);bone((x,1.52,z+.15),(0,.9,0),.7)
            elif k==2: box((x,1.65,z+.17),(.26,.16,.34),mat(['#f2b632','#e2483d','#6cb84d'][i%3],.6,.08),None,.008,.02);bone((x,1.56,z+.17),(0,.4,0),.55)
            else: ball((x,1.65,z+.12),.12,mat(['#e2483d','#ffd23f','#3d8fd1'][i%3],.5,.05,sp=.6),None,.008,18)
    for x in(-1.55,-1.05): box((x,.0,.12),(.42,.42,.08),mat('#b9a68a',.9,.2,k_='cloth'),None,.007,.01);[egg((x-.13+a*.13,-.13+b*.13,.20)) for a in range(3) for b in range(3)]
    sign((0,-.45,2.78),(3.6,.10,.62),'<rect width="1160" height="200" fill="#2f6fb5"/><rect x="12" y="12" width="1136" height="176" fill="none" stroke="#fff" stroke-width="10"/>'+txt('ร้านไอ้ด่าง',580,142,140,'#ffe25a'),1160,200)
    if promo: sign((1.22,-.40,.62),(1.0,.04,.74),'<rect width="500" height="370" fill="#ffe25a"/><rect x="10" y="10" width="480" height="350" fill="none" stroke="#d3362b" stroke-width="12"/>'+txt('ถูกกว่าป้า',250,140,100,'#d3362b')+txt('1 บาท!',250,290,150,'#1d3f6e'),500,370,(-.05,0,-.05),0,None,.010)
    m1,m2=mat('#3f86c9',.7,.12),mat('#fff4e0',.7,.1)
    for i in range(12): x=-2.42+i*.44;o=new('aw',[(x-.22,.3,2.5),(x+.22,.3,2.5),(x+.22,-.9,2.18),(x-.22,-.9,2.18),(x+.22,-.92,1.98),(x-.22,-.92,1.98)],[(0,1,2,3),(3,2,4,5)]);fin(o,m1 if i%2 else m2,None,.008,False)
def ds(t,drop=1.,k=1.55,x=.0,sp=0,sx=-.72,cool=1,y=.52,promo=0):
    """ร้านไอ้ด่างพร้อมเจ้าของ ลำโพงแปลภาษาอยู่ข้างๆ"""
    street();dshop(promo);spk((sx,-.14,.075),sp,1.25,t,.12)
    return boss((x,y,-.22),0,t,k,drop) if cool else Dog((x,y,-.22),0,t,k=k)
def night():
    for l in bpy.data.lights:
        if l.type=='SUN': l.energy*=.20;l.color=(.42,.58,1)
        else: l.energy*=1.5;l.color=(1,.78,.45)
    world((.13,.20,.42),1.0)
    for o in list(bpy.data.objects):
        if o.name.startswith('sky'): bpy.data.objects.remove(o)
    r=random.Random(3);sk=svg('<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0c1740"/><stop offset="1" stop-color="#2d4c86"/></linearGradient></defs><rect width="1024" height="768" fill="url(#n)"/>'+''.join(f'<circle cx="{r.randrange(1024)}" cy="{r.randrange(520)}" r="{r.choice((1.5,2,3))}" fill="#fff6d0"/>' for _ in range(90))+'<circle cx="600" cy="330" r="40" fill="#fff3c4"/><circle cx="586" cy="320" r="8" fill="#eadca0"/><circle cx="612" cy="344" r="11" fill="#eadca0"/>',1024,768)
    q=new('nsky',[(-24,25.5,-3),(24,25.5,-3),(24,25.5,24),(-24,25.5,24)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#000',1,0,.92,img=sk),None,0)
def stache(h,c='#1d1512',s=1.):
    m=mat(c,.7,.25)
    for s_ in(-1,1): tube(bez((s_*.01,-.435,-.135),(s_*.14,-.44,-.10),(s_*.25,-.38,-.17),8),[.034*s,.045*s,.05*s,.048*s,.04*s,.028*s,.016*s,.004],m,h.e,.008,14)
def spec(o,s=1.): gl(o.hd);stache(o.hd,s=1.25*s)          # ชุดปลอมตัวของต้น
def gl(h,r=.150,z=-.035):
    m=mat('#1c1c22',.3,0,sp=.8)
    for x in(-.165,.165): tube([(x+r*math.cos(a),-.405-.012*math.sin(a),z+r*math.sin(a)) for a in [i*2*math.pi/26 for i in range(27)]],.014,m,h.e,0,8,False);tube([(x*1.9,-.36,z+.02),(x*2.45,-.15,z+.03),(x*2.5,.0,z+.02)],.012,m,h.e,0,8)
    tube([(-.02,-.42,z+.02),(.02,-.42,z+.02)],.014,m,h.e,0,8)
def shades(h):
    b=mat('#15161c',.12,.02,sp=1)
    for s_ in(-1,1): ball((s_*.165,-.385,-.035),(.150,.060,.105),b,h.e,.008,28);ball((s_*.165-.05,-.446,.005),(.030,.008,.016),mat('#fff',1,0,.9),h.e,0,10);tube([(s_*.30,-.33,-.02),(s_*.42,-.02,.0)],.018,b,h.e,0,8)
    tube([(-.03,-.42,-.02),(.03,-.42,-.02)],.022,b,h.e,0,10)
def cust(p,rz,t):
    """คุณลูกค้าปริศนา: ไอ้ด่างใส่หมวกกับเสื้อโค้ต"""
    e=empty(p);e.rotation_euler=(0,0,rz);c=mat('#b48a55',.85,.12,k_='cloth');loft([(-1.0,.40,.36,0),(-.4,.36,.34,0),(.10,.34,.31,0),(.36,.28,.25,-.02),(.46,.17,.17,-.04)],c,e,.012);box((0,-.35,-.25),(.03,.03,1.1),mat('#8a6334'),e,0,0);[ball((.07,-.345-.01*k,-.05-.28*k),.028,mat('#3a2a1a'),e,.005,10) for k in range(3)]
    [ball((s_*.36,-.04,.18),(.12,.13,.22),c,e,.010,18) for s_ in(-1,1)];tube(bez((0,.34,-.55),(0,.62,-.45),(.16*math.sin(t*18),.70,-.18),7),[.055,.055,.05,.045,.04,.035,.02],mat('#a8683a',.8,.2),e,.008,12)
    w,b=mat('#f4efe4',.8,.12,k_='cloth'),mat('#a8683a',.8,.2,k_='cloth');h=empty((0,-.08,.76),e);h.scale=(1.5,)*3;h.rotation_euler=(0,.08*math.sin(t*3),0);ball((0,0,0),(.215,.20,.195),w,h,.010,28);ball((.10,-.06,.05),(.13,.15,.13),b,h,0,18);ball((0,-.17,-.055),(.105,.12,.08),w,h,.008,20);ball((0,-.285,-.015),(.042,.032,.032),mat('#1d1512',.2,0,sp=1),h,0,14)
    for x in(-1,1): ball((x*.21,.02,.03),(.05,.085,.14),b,h,.008,16).rotation_euler=(0,x*.6,0);ball((x*.082,-.178,.05),(.036,.022,.044),mat('#120c0a',.1,0,sp=1),h,0,14);ball((x*.082+.012,-.198,.066),.0115,mat('#fff',1,0,1),h,0,8);tube(bez((x*.01,-.30,-.055),(x*.07,-.305,-.03),(x*.13,-.25,-.075),7),[.018,.024,.027,.025,.02,.012,.002],mat('#1d1512',.7,.2),h,.006,12)
    f=mat('#4a3a2c',.7,.12,k_='cloth');tube([(0,0,.135),(0,0,.150)],.30,f,h,.009,30);tube([(0,.01,.15),(0,.01,.31)],[.185,.155],f,h,.009,28);tube([(0,.01,.155),(0,.01,.195)],.192,mat('#d3362b'),h,0,28);return e
def tel(o,side=1,ph=None):
    """ยกมือถือแนบหู"""
    o.arm(side,(side*.64,-.22,.60),(side*.50,-.40,.96),'hold',(math.pi*.98,0,-side*.3));phone((side*.50,-.36,1.12),(0,side*.20,side*.9),o.chest,WALLET,.72)
def idle(o,md,look=(0,0),t=0,legs=1,**k): o.hd.set(md,look=look,t=t,**k);legs and o.legs();[o.arm(z,(z*.54,.0,.3),(z*.45,-.1,.0),'open') for z in(-1,1)];return o
def folk(L,md,t=0):
    for f_,x,y,z in L: idle(f_((x,y,z),-.14*x),md,(-.4*x,.1),t)
def pabg(rz=0,x=0,y=.55): street();shop();return pa((x,y,.02),rz)
def cut(u,f): return u>=f
# ---------------- องก์ 1 หมาเปิดร้านแข่ง
def a1(t,d,tk):
    c=cut(t/d,.42);p=pabg();p.hd.set('shock' if not c else 'angry',talk=tk,look=(0,0));p.hd.e.rotation_euler=(.04,.03*math.sin(t*30)*tk,0);p.arm(1,(.62,-.22,.50),(.50,-.66,.62),'point',(math.pi*.5,0,-.2));p.arm(-1,(-.62,-.14,.40),(-.44,-.50,.24),'fist',(math.pi*.55,0,0));k=pop(t*2.5)
    if not c: cam((0,-3.9+.8*k,1.05),(0,.5,.88),42)
    else: cam((.05,-2.35,1.18),(0,.5,1.14),44,None,.05)
def a2(t,d,tk):
    ds(t,1.,sp=tk,promo=1);flags(-.95,2.62,n=13);k=ez(t/(d*.55))
    for i in range(16): a=(t*.5+i*.063)%1;e=empty((-1.6+.22*i+.1*math.sin(t*3+i),-.9-.05*(i%3),2.4-3.2*a));e.rotation_euler=(t*3+i,t*2+i,i);box((0,0,0),(.09,.05,.006),mat(['#e2483d','#ffd23f','#6cb84d','#f08bb0'][i%4]),e,.003,0)
    cam((.0+.28*k,-2.7-3.0*k,.95+.2*k),(0+.28*k,.3,.78-.02*k),40)
def a3(t,d,tk):
    m=soilung(t,tk,'smile',tk>.15);m.arm(1,(.58,-.18,.5),(.62,-.40,.98),'fist',(math.pi*.95,0,0));folk(((win,1.02,2.1,-.05),(yai,-.55,2.9,-.10),(kid,.62,1.6,-.47)),'neutral',t);c=cut(t/d,.45);k=t/d
    cam(*(((-.1,-5.1+.4*k,1.0),(-.12,0,.80),38) if not c else ((.12,-3.1+.2*k,1.05),(.02,0,.98),42)))
def lsol(t,md,tk): bgsoi();m=lung((0,0,-.05),0);m.hd.set(md,talk=tk,look=(.5*math.sin(t*3),.1),t=t);m.hd.e.rotation_euler=(.03,.06*math.sin(t*2),.08);return m
def a4(t,d,tk):
    m=lsol(t,'sly',tk);u=pop((t-d*.18)*3);m.arm(-1,(-.60,-.24,.60),(-.30,-.52,.92),'open',(math.pi*1.0,0,.7));m.arm(1,(.60,-.20,.32),(.46,-.56,.05+.32*max(0,u)),'fist',(math.pi*.5,0,0));bag((.46,-.66,-.18+.32*max(0,u)),(0,.08*math.sin(t*6),0),.9,m.chest);k=ez(t/d);cam((.05,-3.7+.4*k,1.0),(.04,0,.80),42)
def a5(t,d,tk):
    ds(t,1.,x=.62,sx=1.35);m=yai((-.38,-1.0,-.06),.12);m.hd.set('happy' if t<d*.45 else 'smile',talk=tk,look=(.6,.1));m.hd.e.rotation_euler=(0,.10*math.sin(t*4),.10);[m.arm(z,(z*.52,-.26,.44),(z*.20,-.56,.62),'open',(math.pi,0,-z*.3)) for z in(-1,1)];m.legs()
    for i in range(5): a=(t*.7+i*.2)%1;decal((-.9+.36*i+.06*math.sin(t*4+i),-1.35,1.25+.75*a),.26,.26,HEART,200,200,(1-a)*1.2)
    k=ez(t/d);cam((.05,-4.7+.5*k,1.05),(.10,-.3,.84),42)
def a6(t,d,tk):
    bgsoi();bike((.62,.10,-1.05),.25);m=win((.46,.02,.02),.05);m.hd.e.rotation_euler=(-.02+.05*tk,.09*math.sin(t*4),.10);m.hd.set('smile',talk=tk,look=(-.3,.0));u=pop(t*2.6);m.arm(1,(.52,-.16,.34),(.30,-.40,.16),'fist',(math.pi*.5,0,0));m.legs(kn=((-.30,-.34,-.05),(.32,-.32,-.05)),ft=((-.38,-.18,-.92),(.38,-.16,-.92)));m.arm(-1,(-.56,-.22,.30),(-.52,-.52,.10+.25*u),'fist',(math.pi*.8,0,0));e=empty((-.42,-.60,.40+.30*u),m.chest);e.scale=(.86,)*3;e.rotation_euler=(0,.05*math.sin(t*6),0);ridesign(e,'ไปร้านหมา','ฟรี!')
    p=pa((-1.0,1.5,.0),.35);p.hd.set('angry',look=(.7,0));hips(p);k=ez(t/d);cam((-.05,-4.5+.35*k,1.02),(.06,0,.68),40)
def a7(t,d,tk):
    p=pabg();p.chest.rotation_euler=(.10,0,0);p.hd.set('angry',talk=.15+.85*tk);p.hd.e.rotation_euler=(-.04,.025*math.sin(t*34)*tk,0);[p.arm(z,(z*.62,-.24,.56),(z*.30,-.56,.92),'open',(math.pi,0,-z*.55)) for z in(-1,1)];k=pop(t*3);cam((0,-3.6+.95*k,1.08),(0,.4,.98),44)
def a8(t,d,tk):
    bgsoi();s=.012*math.sin(t*36);m=ton((s,0,-.05),0);m.hd.set('shock',talk=tk,look=(.2*math.sin(t*6),0));m.hd.e.rotation_euler=(-.04,s*2,.06);[m.arm(z,(z*.58,-.18,.52),(z*.52,-.42,.98),'open',(math.pi,0,z*.15)) for z in(-1,1)];m.legs();k=pop(t*2.6);cam((.04,-4.4+.7*k,1.02),(0,0,.86),42)
def a9(t,d,tk):
    c=cut(t/d,.46);street();shop();m=ton((-.62,-.72,-.05),.85);m.hd.set('neutral' if not c else 'happy',look=(.6,.0));m.hd.e.rotation_euler=(.02,.05,.10);m.legs();[m.arm(z,(z*.5,.0,.3),(z*.42,-.12,.0),'open') for z in(-1,1)]
    p=pa((.34,.42,.02),-.45);p.chest.rotation_euler=(.12,-.06,0);p.hd.set('sly',talk=tk,look=(-.6,.1));p.arm(-1,(-.60,-.26,.58),(-.36,-.56,.88),'open',(math.pi,0,.7));p.arm(1,(.60,-.14,.32),(.40,-.52,.26),'fist',(math.pi*.55,0,0));k=t/d
    if not c: cam((.0,-4.4+.4*k,1.12),(-.06,0,.84),42)
    else:
        e=empty((.05,-1.0,1.0)) and None;cam((-.35,-2.7,1.12),(-.05,.1,1.04),40)
def a10(t,d,tk):
    bgsoi();u=E((t-.12)/.25);m=ton((0,0,-.05),0);m.hd.set('smile',talk=tk);h=m.hd;m.hd.e.rotation_euler=(-.06,.04,0);shades(h);m.arm(1,(.66,-.14,.92-.3*(1-u)),(.34,-.36,1.32-.5*(1-u)),'open',(math.pi*.9,-.9,0));m.arm(-1,(-.60,.02,.36),(-.36,-.24,.10),'fist',(math.pi*.5,0,0));m.legs(kn=((-.22,-.02,-.5),(.22,-.02,-.5)),ft=((-.30,0,-1.0),(.30,0,-1.0)))
    k=pop(t*2.4);cam((.35-.3*k,-4.6+.9*k,.35),(0,0,.78),40,None,.10*(1-k))
def a11(t,d,tk):
    p=pabg();p.chest.rotation_euler=(.10,0,0);p.hd.set('sly',talk=tk,look=(.4*math.sin(t*3.5),0));p.arm(1,(.56,-.28,.52),(.10,-.62,.72),'point',(math.pi*.98,0,-.1));p.arm(-1,(-.60,-.14,.32),(-.42,-.50,.26),'fist',(math.pi*.55,0,0));k=ez(t/d);cam((0,-3.0+.45*k,1.12),(0,.45,1.02),44)
def a12(t,d,tk):
    m=soilung(t,tk,'happy',1);m.arm(1,(.60,-.20,.55),(.66,-.50,1.0+.06*math.sin(t*9)),'point',(math.pi*.95,0,0));folk(((win,1.02,2.1,-.05),(yai,-.55,2.9,-.10),(kid,.62,1.6,-.47)),'shock',t);k=pop(t*2);cam((-.1,-5.2+.55*k,1.0),(-.12,0,.80),38,None,.008*math.sin(t*44)*(tk>.2))
def a13(t,d,tk):
    bgsoi();s=.012*math.sin(t*38);m=ton((s,0,0),0);shades(m.hd) if t<d*.0 else None;m.hd.set('angry',talk=.2+.8*tk,look=(.3,-.4));[m.arm(z,(z*.62,-.10,.66),(z*.40,-.26,1.10),'open',(math.pi,0,-z*.5)) for z in(-1,1)];m.legs();folk(((win,-1.05,1.7,-.05),(yai,1.0,1.5,-.10),(kid,.55,2.0,-.3)),'happy',t);k=pop(t*3.2);cam((0,-3.9+.7*k,1.06),(0,0,.98),42)
# ---------------- องก์ 2 สายลับสมัครงานกับหมา
def dis(t,md,tk,p=(-.55,-.95,-.05),rz=.45,look=(.4,.0)): m=ton(p,rz);m.hd.set(md,talk=tk,look=look,t=t);spec(m);return m
def b1(t,d,tk):
    c=cut(t/d,.52);ds(t,1.,x=.62,sx=1.32);m=dis(t,'smile',tk,(-.42,-1.0,-.05),.28,(.2 if not c else .7*math.sin(t*9),0));m.hd.e.rotation_euler=(.02,.05*math.sin(t*4),.06);m.arm(1,(.54,-.22,.50),(.36,-.50,.96+.05*math.sin(t*14)),'open',(math.pi,0,0));m.arm(-1,(-.52,.0,.3),(-.44,-.1,.0),'open');m.legs()
    cam(*(((.05,-4.9+.4*t/d,1.08),(.06,-.2,.82),42) if not c else ((-.38,-3.25,1.12),(-.38,-.9,1.06),44)))
def b2(t,d,tk):
    bgsoi();m=kid((0,0,-.47),0);m.hd.set('neutral' if t<d*.7 else 'smile',talk=tk,look=(.1,-.6));m.hd.e.rotation_euler=(-.10,.06*math.sin(t*3),.14);m.legs();m.arm(-1,(-.48,-.20,.35),(-.24,-.50,.62),'hold',(math.pi*.9,0,0));m.arm(1,(.52,-.24,.52),(.36,-.60,.80),'point',(math.pi*.8,0,0));box((-.155,-.36,.02),(.07,.04,.15),mat('#ff7fa6',.3,0,sp=.8),None,.006,.02);k=ez(t/d);cam((.05,-3.1+.3*k,.55),(0,0,.10),42)
def b3(t,d,tk):
    bgsoi();m=dis(t,'neutral',tk,(0,0,-.05),0,(.8*math.sin(t*7),0));m.hd.e.rotation_euler=(.06,.03*math.sin(t*20),0);m.arm(-1,(-.56,-.24,.56),(-.26,-.54,.86),'open',(math.pi,0,.7));m.arm(1,(.5,.0,.3),(.42,-.1,.0),'open');m.legs();decal((.52,-.55,1.62),.22,.30,'<path d="M100,10 q-70,110 -70,170 a70,70 0 0 0 140,0 q0,-60 -70,-170Z" fill="#8fd6ff" stroke="#2a1a14" stroke-width="10"/>',200,270,.8+.2*math.sin(t*10));k=pop(t*2.5);cam((0,-3.9+.8*k,1.08),(0,0,1.02),42)
def b4(t,d,tk):
    ds(t,1.,x=.12,sx=-.70,sp=tk);sign((.55,-.20,.10),(.42,.015,.52),'<rect width="420" height="520" fill="#fff"/>'+txt('ใบสมัครงาน',210,80,62,'#1d3f6e')+''.join(f'<rect x="40" y="{130+i*52}" width="{340-60*(i%3)}" height="16" fill="#b9c4d2"/>' for i in range(6)),420,520,(-1.25,0,0),0,None,.005);k=ez(t/d);cam((.0,-3.0+.35*k,.92),(-.05,.2,.62),42)
def b5(t,d,tk):
    c=cut(t/d,.5);ds(t,1.,x=.62,sx=1.32);m=dis(t,'happy' if c else 'smile',tk,(-.36,-1.0,-.05),.22,(.4,0));m.hd.e.rotation_euler=(-.05,.05*math.sin(t*3),.05);m.arm(1,(.52,-.24,.42),(.10,-.40,.50),'open',(math.pi*.8,-.9,0));m.arm(-1,(-.60,.0,.34),(-.38,-.24,.10),'fist',(math.pi*.5,0,0));m.legs();cam(*(((.02,-4.5+.4*t/d,1.08),(.0,-.3,.86),42) if not c else ((-.30,-3.1,1.14),(-.32,-.9,1.08),44)))
def b6(t,d,tk):
    ds(t,1.,x=.12,sx=-.70,sp=tk);u=pop((t-d*.45)*3);y=-.22-.18*max(0,u)
    if u>0: tube([(.42,y,.085),(.42,y,.10)],[.24,.28],mat('#fff',.3,0,sp=.8),None,.008,26);bone((.36,y-.04,.15),(0,0,.4),.95*max(.05,u));bone((.50,y,.19),(0,.2,-.5),.95*max(.05,u))
    k=ez(t/d);cam((.05,-3.3+.4*k,.98),(-.02,.2,.62),42)
def b7(t,d,tk):
    v=VE.get('b7',d*.55)
    if t<v+.25:
        ds(t,1.,x=.62,sx=1.32);m=dis(t,'smile',tk,(-.36,-1.0,-.05),.22,(.5,.1));[m.arm(z,(z*.50,-.26,.36),(z*.14,-.54,.42),'hold',(math.pi*.6,0,-z*.3)) for z in(-1,1)];bone((-.0,-.66,.55),(0,.3,0),1.1,m.chest);m.legs();cam((-.2,-3.5,1.10),(-.22,-.8,1.0),43)
    else: ds(0 if t%1.4<1.2 else t,1.,x=.0,sx=-.78);cam((0,-2.35+.12*(t-v),.80),(0,.3,.72),44)
# ---------------- องก์ 3 โทรรายงานป้า
def spyphone(t,tk,md,eat=0,look=(.5,0)):
    ds(t,1.,x=.75,sx=1.42);m=dis(t,md,tk,(-.25,-1.0,-.50),0,look);m.hd.e.rotation_euler=(.03,.04*math.sin(t*3),.05);tel(m,-1);squat(m)
    if eat: j=.03*math.sin(t*16);m.arm(1,(.54,-.26,.46),(.20,-.54,.86+j),'fist',(math.pi*.9,0,-.4));bone((.06,-.62,.98+j),(0,.5,0),1.0,m.chest)
    else: m.arm(1,(.54,-.26,.50),(.24,-.54,.86),'open',(math.pi,0,-.75))
    return m
def c1(t,d,tk): spyphone(t,tk,'neutral',0,(.7*math.sin(t*4),0));k=ez(t/d);cam((-.12,-4.7+.4*k,.75),(-.16,-.5,.46),42)
def paphone(t,tk,md,look=(.4,.1)): p=pabg();tel(p,1);p.arm(-1,(-.62,-.12,.32),(-.42,-.48,.26),'fist',(math.pi*.55,0,0));p.hd.set(md,talk=tk,look=look,t=t);p.hd.e.rotation_euler=(.02,.10,.04);return p
def c2(t,d,tk): paphone(t,tk,'tired');k=ez(t/d);cam((.05,-3.3+.3*k,1.10),(.05,.5,.94),43)
def c3(t,d,tk): spyphone(t,tk,'happy',1);k=ez(t/d);cam((-.22,-3.9+.2*k,.74),(-.24,-.8,.54),44)
def c4(t,d,tk): p=paphone(t,.15+.85*tk,'angry',(0,0));k=pop(t*3);cam((.04,-3.1+.8*k,1.15),(.02,.45,1.10),44,None,.05+.01*math.sin(t*40)*tk)
def c5(t,d,tk):
    spyphone(t,tk,'neutral',0,(.7,.0));y=yai((1.18,-.75,-.10),-.45);idle(y,'happy',(.2,0));k=ez(t/d);cam((.12-.2*k,-4.2+.3*k,.86),(.10-.1*k,-.4,.62),42)
def c6(t,d,tk):
    v=VE.get('c6',d*.6);p=pabg()
    if t<v+.15: hips(p);p.hd.set('tired',talk=tk,look=(.2,0));p.hd.e.rotation_euler=(-.06,.03,.0);cam((0,-3.2,1.10),(0,.5,.94),43)
    else:                                           # ยิ้มที่ไม่ควรให้เด็กเห็น
        u=E((t-v-.15)/.5);p.hd.set('shock',talk=0,look=(0,0));h=p.hd.e;h.rotation_euler=(.10,0,.0)
        decal((0,-.47,-.215),.50*u+.1,.24,'<path d="M8,20 Q250,60 492,20 Q470,225 250,230 Q30,225 8,20Z" fill="#7a1420" stroke="#1b1210" stroke-width="12"/><path d="M26,40 Q250,78 474,40 L462,104 Q250,140 38,104Z" fill="#fff" stroke="#1b1210" stroke-width="7"/><path d="M52,170 Q250,130 448,170 Q400,218 250,220 Q100,218 52,170Z" fill="#fff" stroke="#1b1210" stroke-width="7"/>'+''.join(f'<path d="M{x},56 V112" stroke="#1b1210" stroke-width="6"/>' for x in range(90,440,54)),500,240,1,h)
        for l in bpy.data.lights: l.energy*=.35
        lamp((0,-1.1,.25),30,(.75,1,.65),.1);[p.arm(z,(z*.62,-.16,.42),(z*.46,-.50,.62),'open',(math.pi,0,0)) for z in(-1,1)];cam((0,-2.9+.9*(t-v)/(d-v),1.06),(0,.4,1.08),44,None,.06)
def c7(t,d,tk):
    street();shop();s=.014*math.sin(t*44);p=pa((.45,.62,.02),-.1);p.hd.set('happy',look=(-.3,.6));hips(p);m=kid((-.22+s,-1.35-.18*t/d,-.47),0);m.hd.set('shock',talk=tk,look=(.2*math.sin(t*8),0),t=t);m.hd.e.rotation_euler=(.03,s*3,0);m.legs();[m.arm(z,(z*.50,-.20,.40),(z*.16,-.50,.62),'fist',(math.pi*.9,0,0)) for z in(-1,1)];k=ez(t/d);cam((.0,-4.3+.2*k,.80),(.04,-.4,.42),42)
# ---------------- องก์ 4 คืนล้วงความลับ
def bushton(t,tk,md,look=(.5,0)):
    m=ton((0,0,-.42),0);m.hd.set(md,talk=tk,look=look,t=t);m.hd.e.rotation_euler=(.03,.05*math.sin(t*2.6),.03);[m.arm(z,(z*.52,-.24,.40),(z*.34,-.54,.60),'open',(math.pi,0,0)) for z in(-1,1)]
    for x,z in((-.24,.38),(.20,.42),(.0,.50)): tube([(x,-.05,z),(x*1.5,-.05,z+.22)],.014,mat(W3),m.hd.e,.004,8);[ball((x*1.3+.06*q,-.07,z+.14+.05*q),(.075,.03,.045),mat('#4aa556',.8,.2),m.hd.e,.006,12) for q in(-1,0,1)]
    bush(-.62,-.42,-.72,.62);bush(.62,-.42,-.72,.62,'#3b8f5a');bush(0,-.62,-.95,.62,'#57b061');lamp((.9,-1.8,1.6),26,(.7,.82,1),.5);return m
def d1(t,d,tk): bgsoi();night();bushton(t,tk,'neutral',(.7*math.sin(t*2.4),0));k=ez(t/d);cam((.0,-4.3+.7*k,.80),(0,0,.52),42)
def dm(t,d,tk):
    bgsoi();night();lamp((0,-1.2,2.4),70,(1,.82,.5),.3);x=-1.55+3.0*t/d;b=.05*abs(math.sin(t*9));e=cust((x,.0,-.05+b),1.15,t);w=empty((x+.80,-.05,-1.05));w.rotation_euler=(0,.04*math.sin(t*9),0);box((0,0,.52),(.80,.56,.16),mat(W2,.6,.15,k_='woodx'),w,.010,.02);tube([(.12,-.32,.26),(.12,-.26,.26)],.26,mat('#2a2a30'),w,.009,24);tube([(-.40,-.2,.56),(-.78,-.2,.86)],.025,mat(W3),w,.006);[egg((-.28+.14*a,-.18+.12*c,.68),w) for a in range(5) for c in range(3)];cam((0,-4.7,.55),(0,0,.18),40)
def d2(t,d,tk): bgsoi();night();m=bushton(t,tk,'shock',(.6,0));k=pop(t*3);cam((0,-3.7+1.0*k,.82),(0,0,.66),43)
def d3(t,d,tk):
    street();shop();night();lamp((0,-1.9,2.3),75,(1,.84,.55),.4);lamp((-.9,-3.0,1.2),60,(1,.86,.62),.5);p=pa((.42,.62,.02),-.25);p.hd.set('happy' if t<d*.4 else 'smile',talk=tk,look=(-.7,.1));p.hd.e.rotation_euler=(.02,.08*math.sin(t*3),-.12);[p.arm(z,(z*.60,-.24,.46),(z*.14,-.54,.66),'open',(math.pi,0,-z*.2)) for z in(-1,1)];cust((-.62,-1.0,-.02),.55,t)
    for x in(-.12,.34): box((x-.1,-.18,.12),(.42,.36,.08),mat('#b9a68a',.9,.2,k_='cloth'),None,.007,.01);[egg((x-.23+a*.13,-.28+b_*.12,.20)) for a in range(3) for b_ in range(3)]
    c=cut(t/d,.55);k=t/d;cam(*(((.0,-4.7+.3*k,1.05),(-.04,-.1,.74),42) if not c else ((-.30,-3.1,.98),(-.42,-.6,.80),42)))
def d4(t,d,tk):
    bgsoi();night();m=bushton(t,tk,'neutral',(.3,-.6));c=cut(t/d,.55);u=pop((t-.1)*3);bubble((.20,-.75,1.60),(txt('ซื้อ 5 บาท',330,250,100,'#d3362b') if not c else txt('ขาย 4 บาท',330,250,100,'#2f6fb5')),.85*(u if not c else pop((t-d*.55)*4)));k=ez(t/d);cam((.06,-3.9+.25*k,1.0),(.06,0,.82),42)
def d5(t,d,tk): bgsoi();night();bushton(t,tk,'tired',(0,0));k=ez(t/d);cam((0,-2.9+.25*k,.80),(0,0,.72),44)
# ---------------- องก์ 5 เฉลย
def e1(t,d,tk):
    c=cut(t/d,.45);ds(t,1.,x=.55,sx=1.30);folk(((lung,-1.45,-.15,.0),),'neutral');m=pa((-.42,-1.05,.0),.55 if not c else .15);m.hd.set('angry' if not c else 'cry',talk=tk,look=(.5,0),t=t);m.arm(1,(.62,-.24,.54),(.56,-.66,.66),'point',(math.pi*.5,0,-.1));m.arm(-1,(-.62,-.12,.32),(-.42,-.48,.26),'fist',(math.pi*.55,0,0));cam(*(((.05,-5.0+.4*t/d,1.10),(.0,-.2,.80),42) if not c else ((-.32,-3.45,1.14),(-.36,-.9,1.04),44)))
def e2(t,d,tk):
    c=cut(t/d,.44)
    if not c: q=E((t-.15)/.5);Dg=ds(t,1.-q,x=.0,sx=-.76,sp=tk);k=ez(t/d);cam((0,-2.9+.5*k,.86),(0,.3,.64),43)
    else:                                          # ภาพความหลัง ป้าให้ข้าว
        street();shop();[setattr(l,'color',(1,.78,.55)) for l in bpy.data.lights if l.type=='SUN'];p=pa((-.52,-1.05,-.32),.75);p.chest.rotation_euler=(.16,0,0);p.hd.set('happy',look=(.6,.6));p.hd.e.rotation_euler=(.10,0,.08);p.arm(1,(.52,-.34,.40),(.26,-.74,.18),'hold',(math.pi*.5,0,0));p.arm(-1,(-.56,-.2,.34),(-.10,-.66,.22),'hold',(math.pi*.5,0,0));Dog((.62,-1.35,-1.05),-.85,t,k=1.12);tube([(.22,-1.75,-1.03),(.22,-1.75,-.90)],[.17,.23],mat('#e2483d',.4,0,sp=.6),None,.008,24);ball((.22,-1.75,-.89),(.19,.19,.09),mat('#fff8ea',.9,.1),None,.006,20)
        for i in range(3): a=((t*.6)+i*.33)%1;decal((.55+.12*math.sin(t*3+i*2),-1.8,.0+.9*a),.24,.24,HEART,200,200,1-a)
        k=t/d;cam((.05,-5.0+.5*k,.55),(.04,-.9,.12),40)
def e3(t,d,tk): 
    ds(t,0.,x=1.15,sx=1.75);p=pa((-.1,-1.05,.0),.05);p.hd.set('cry',talk=tk,look=(.4,.0),t=t);p.hd.e.rotation_euler=(.05,.05*math.sin(t*3),.10);[p.arm(z,(z*.60,-.24,.44),(z*.12,-.54,.62),'open',(math.pi,0,-z*.1)) for z in(-1,1)];k=ez(t/d);cam((0,-4.0+.5*k,1.12),(-.02,-.6,.98),43)
def e4(t,d,tk): m=soilung(t,tk,'cry',tk>.15);m.arm(1,(.58,-.24,.60),(.30,-.44,1.02),'fist',(math.pi*.9,0,-.4));k=ez(t/d);cam((.05,-4.1+.4*k,1.02),(-.02,0,.90),41)
def e5(t,d,tk):
    bgsoi();folk(((win,-.95,1.2,.0),(ton,.95,1.25,.0),(kid,.36,.9,-.47)),'cry',t);y=yai((-.05,0,-.10),0);y.hd.set('neutral',talk=tk,look=(.7*math.sin(t*2.6),0));y.hd.e.rotation_euler=(0,.05,.12*math.sin(t*2.6));y.arm(1,(.54,-.22,.52),(.44,-.30,.98),'open',(math.pi,0,-.2));y.arm(-1,(-.5,.0,.3),(-.42,-.1,.0),'open');y.legs();k=ez(t/d);cam((0,-4.2+.4*k,1.0),(0,0,.76),42)
def e6(t,d,tk):
    c=cut(t/d,.55);ds(t,0.,x=.85,sx=1.5);m=ton((-.25,-1.0,-.05),.12);m.hd.set('cry' if not c else 'happy',talk=tk,look=(.3,0),t=t);m.hd.e.rotation_euler=(.04,.04*math.sin(t*4),.05);[m.arm(z,(z*.52,-.26,.42),(z*(.10 if c else .24),-.54,.62 if c else .80),'open',(math.pi,0,-z*.1)) for z in(-1,1)];m.legs();cam(*(((0,-4.2,1.08),(-.08,-.6,.92),43) if not c else ((-.2,-3.2,1.12),(-.24,-.9,1.06),44)))
def e7(t,d,tk):
    ds(t,0.,x=1.15,sx=1.75);p=pa((-.1,-1.05,.0),.0);p.hd.set('smile',talk=tk,look=(-.4,.0));p.hd.e.rotation_euler=(.04,.06,.0);w=math.sin(t*11);p.arm(1,(.62,-.20,.52),(.58+.08*w,-.48,.92),'open',(math.pi,.3*w,0));p.arm(-1,(-.62,-.12,.32),(-.42,-.48,.26),'fist',(math.pi*.55,0,0));k=ez(t/d);cam((0,-3.7+.3*k,1.10),(0,-.6,.98),43)
def e8(t,d,tk):
    bgsoi();j=.34*abs(math.sin(t*6.5));m=ton((0,0,-.05+j),.12*math.sin(t*6.5));m.hd.set('happy',talk=.3+.7*tk);[m.arm(z,(z*.58,-.06,.92),(z*.56,-.16,1.36),'fist',(math.pi,0,0)) for z in(-1,1)];m.legs(kn=((-.22,-.22,-.45),(.22,-.22,-.45)),ft=((-.24,.10,-.85),(.24,.10,-.85)))
    for i in range(22): a=(t*.6+i*.045)%1;e=empty((-1.3+.125*i+.1*math.sin(t*3+i),-.4+.05*(i%5),2.3-3.1*a));e.rotation_euler=(t*4+i,t*3+i,i);box((0,0,0),(.10,.06,.006),mat(['#e2483d','#ffd23f','#6cb84d','#3d8fd1','#f08bb0'][i%5]),e,.003,0)
    folk(((win,-1.05,1.7,-.05),(yai,1.05,1.6,-.10)),'happy');cam((0,-4.8,.40),(0,0,.80),40)
def e9(t,d,tk):
    q=E((t-.05)/.22);ds(t,q,x=.0,sx=-.78,sp=tk);k=pop(t*2.5);cam((0,-3.1+.75*k,.80),(0,.3,.70),44)
def bstack(x,y,n,z=.09,s=.66):
    C_=['#7b2d26','#2f6fb5','#3f7f4f','#c8551b','#6b4a8c']
    for i in range(n): e=empty((x+.02*((i*7)%3-1),y,z+.055+i*.105));e.rotation_euler=(0,0,.12*((i*5)%3-1));box((0,0,0),(.80*s,.60*s,.095),mat(C_[i%5],.6,.12),e,.009,.012);sign((0,-.302*s,0),(.62*s,.01,.07),'<rect width="620" height="100" fill="#fff2cf"/>'+txt(f'สมุดเซ็น เล่ม {i+1}',310,76,78,'#7b2d26'),620,100,(0,0,0),0,e,0)
def e10(t,d,tk):
    n=int(min(9,1+9*max(0,(t-.35)/(d*.42))));ds(t,1.,x=.42,sx=1.18,sp=tk);bstack(-.45,-.12,n);k=ez(t/(d*.6));cam((-.05,-2.9-.9*k,.86+.12*k),(-.02,.1,.60),42)
def e11(t,d,tk):
    p=pabg();p.hd.set('smile' if t<d*.6 else 'happy',talk=tk,look=(.5,-.3));p.hd.e.rotation_euler=(.0,.08*math.sin(t*3),.08);w=.03*math.sin(t*14);[p.arm(z,(z*.60,-.22,.38),(z*.16,-.56,.44+z*w),'hold',(math.pi*.6,0,-z*.3)) for z in(-1,1)]
    for i in range(3): e=empty((-.02+.04*i,-.10-.02*i,.46+.08*i+w));e.rotation_euler=(1.2,.15*(i-1),.1*(i-1));box((0,0,0),(.42,.22,.012),mat('#8fd39a',.8,.08),e,.005,0)
    cash([(-.62,-.08,.15,.1),(-.62,-.08,.29,-.08),(.66,-.1,.15,-.1)],.9);k=ez(t/d);cam((0,-3.2+.3*k,1.10),(0,.5,.88),43)
def e12(t,d,tk): bgsoi();folk(((lung,-.95,1.2,.0),(yai,.95,1.25,-.10),(kid,.45,.8,-.47)),'shock',t);m=win((0,0,0),0);s=.01*math.sin(t*38);m.hd.set('shock',talk=tk);m.hd.e.rotation_euler=(-.02,s*2,0);[m.arm(z,(z*.60,-.16,.60),(z*.46,-.30,1.05),'open',(math.pi,0,-z*.3)) for z in(-1,1)];m.legs();k=pop(t*2.8);cam((0,-4.2+.8*k,1.06),(0,0,.94),42)
# ---------------- จบแบบวนกลับประโยคแรกของเรื่อง
def f1(t,d,tk):
    ds(t,1.,x=.72,sx=1.45);bstack(-1.45+.0,.10,0);m=ton((-.30,-1.0,-.05),.30);m.hd.set('smile',talk=tk,look=(.6,.0));m.hd.e.rotation_euler=(.10,.06*math.sin(t*3),.14);u=pop((t-d*.42)*3)
    if t<d*.42: [m.arm(z,(z*.46,-.28,.42),(z*.05,-.54,.64),'open',(math.pi,0,z*.08)) for z in(-1,1)]
    else: m.arm(-1,(-.58,-.14,.40),(-.46,-.46,.30+.50*u),'hold',(math.pi*.97,0,0));m.arm(1,(.48,-.22,.34),(.20,-.50,.40),'open',(math.pi*.8,-.5,0));egg((-.44,-.55,.47+.50*u),m.chest)
    m.legs();k=ez(t/d);cam((.0,-5.1+.4*k,1.08),(-.02,-.2,.82),41)
def f2(t,d,tk):
    v=VE.get('f2',d*.4);ds(t,1.,x=.36,sx=1.62,sp=tk);u=pop((t-.15)*3);book((.98,-.42,.10+.26*u),'สมุดเซ็น','(เล่มที่ 10)',(-.10,0,0),.95*max(.05,u),None,'#2f6fb5');m=ton((-.52,-1.0,-.05),.62);m.hd.set('shock' if t<v+.5 else 'cry',look=(.5,0) if t<v+.9 else (-.3,0),t=t);m.hd.e.rotation_euler=(.04,0,.10 if t<v+.9 else -.35);[m.arm(z,(z*.52,-.0,.3),(z*.44,-.12,.02),'open') for z in(-1,1)];m.legs();k=ez(t/d);cam((.10,-5.2+.5*k,1.05),(.12,-.2,.78),41)
