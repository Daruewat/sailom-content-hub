"""ร้านป้าแจ๋ว ตอนที่ 2: ป้าแจ๋วรับสแกนจ่าย"""
from sc import *
def qrs(x,y,s):
    """ลายคล้ายคิวอาร์ สุ่มขึ้นมา สแกนไม่ได้จริง"""
    r=random.Random(5);n=21;u=s/n;o=f'<rect x="{x-u}" y="{y-u}" width="{s+2*u}" height="{s+2*u}" fill="#fff"/>'
    for i in range(n):
        for j in range(n):
            if (i<8 and j<8) or (i>12 and j<8) or (i<8 and j>12) or (7<i<13 and 7<j<13): continue
            if r.random()<.48: o+=f'<rect x="{x+i*u:.1f}" y="{y+j*u:.1f}" width="{u+.6:.1f}" height="{u+.6:.1f}" fill="#1d1a2b"/>'
    for a,b in((0,0),(14,0),(0,14)): o+=f'<rect x="{x+(a+.5)*u}" y="{y+(b+.5)*u}" width="{6*u}" height="{6*u}" fill="none" stroke="#1d1a2b" stroke-width="{u}"/><rect x="{x+(a+2)*u}" y="{y+(b+2)*u}" width="{3*u}" height="{3*u}" fill="#1d1a2b"/>'
    c=x+s/2;d=y+s/2;return o+f'<g transform="translate({c} {d}) scale({s/400})" fill="#a8683a"><ellipse cy="14" rx="26" ry="21"/><ellipse cx="-30" cy="-10" rx="10" ry="13"/><ellipse cx="-11" cy="-26" rx="10" ry="13"/><ellipse cx="11" cy="-26" rx="10" ry="13"/><ellipse cx="30" cy="-10" rx="10" ry="13"/></g>'
def qr(p,rot=(0,0,0),s=1.,par=None,stand=False):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3
    sign((0,0,0),(.50,.03,.68),'<rect width="500" height="680" fill="#2f6fb5"/><rect x="14" y="14" width="472" height="652" fill="none" stroke="#ffd34a" stroke-width="12"/>'+txt('สแกนจ่าย',250,104,92,'#fff')+qrs(80,150,340)+'<rect x="30" y="540" width="440" height="108" rx="16" fill="#fff"/>'+txt('บัญชี ด.ช. ด่าง',250,615,62,'#d3362b'),500,680,(0,0,0),.12,e,.010)
    if stand: box((0,.06,-.36),(.34,.20,.05),mat(W3,.6,.1),e,.007,.01)
    return e
def spk(p,on=0,s=1.,t=0,rz=0):
    """ลำโพงแจ้งเงินเข้า"""
    e=empty(p);e.scale=(s*(1+.05*on*abs(math.sin(t*30))),)*3;e.rotation_euler=(0,0,rz);box((0,0,.15),(.34,.20,.30),mat('#e8503f',.35,.05,sp=.7),e,.009,.05);sign((0,-.104,.13),(.26,.012,.16),'<rect width="260" height="160" rx="20" fill="#3a1f24"/>'+''.join(f'<circle cx="{24+i*30}" cy="{26+j*27}" r="8" fill="#8d5a55"/>' for i in range(8) for j in range(5)),260,160,(0,0,0),0,e,0);ball((.11,-.10,.265),.018,mat('#7dff6a' if on>.1 else '#4b5a4a',.3,0,.9 if on>.1 else 0),e,.004,10)
    if on>.1:
        for i in range(3): q=(t*2+i/3)%1;tube([((.2+.42*q)*math.cos(a),-.12-.5*q,.14+(.2+.42*q)*math.sin(a)) for a in [j*2*math.pi/36 for j in range(37)]],.012*(1-q)+.002,mat('#ffe25a',1,0,.7),e,0,8,False)
    return e
def phone(p,rot,par,scr,s=1.):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3;box((0,0,0),(.25,.035,.48),mat('#23262f',.25,.03,sp=1),e,.008,.03);sign((0,-.020,0),(.22,.008,.44),scr,440,880,(0,0,0),.35,e,0);return e
SLIP='<rect width="440" height="880" fill="#eef7f0"/><rect width="440" height="190" fill="#2e9e6a"/>'+txt('โอนเงินสำเร็จ',220,120,64,'#fff')+'<circle cx="220" cy="280" r="58" fill="#2e9e6a"/><path d="M192,282 l20,22 l38,-44" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"/>'+txt('ไปยัง',220,410,40,'#667',wt=600)+txt('ข้าวมันไก่',220,490,74,'#1d3f6e')+txt('40 บาท',220,610,92,'#d3362b')+'<rect x="24" y="680" width="392" height="150" rx="20" fill="#ffe9a8"/>'+txt('เมื่อ 3 ปีที่แล้ว',220,778,58,'#7b2d26')
WALLET='<rect width="440" height="880" fill="#e9f1fb"/><rect width="440" height="170" fill="#2f6fb5"/>'+txt('เงินคงเหลือ',220,112,62,'#fff')+txt('3.50',220,420,170,'#d3362b')+txt('บาท',220,530,70,'#445')
def cash(L,s=1.):
    c='<rect width="400" height="180" fill="#8fd39a"/><rect x="10" y="10" width="380" height="160" fill="none" stroke="#2f7d46" stroke-width="8"/><circle cx="200" cy="90" r="52" fill="#d9f4d6"/><path d="M168,90 h64" stroke="#2f7d46" stroke-width="20" stroke-linecap="round"/><g fill="#2f7d46"><circle cx="164" cy="80" r="14"/><circle cx="164" cy="101" r="14"/><circle cx="236" cy="80" r="14"/><circle cx="236" cy="101" r="14"/></g>'
    for i,(x,y,z,rz) in enumerate(L):
        e=empty((x,y,z));e.rotation_euler=(0,0,rz);e.scale=(s,)*3;box((0,0,0),(.46,.24,.13),mat('#cfeccb',.8,.12),e,.008,.012);sign((0,-.123,0),(.44,.008,.115),c,400,110,(0,0,0),0,e,0);box((0,0,.002),(.10,.25,.136),mat('#f2b632',.6,.05),e,.004,.004);q=new('nt',[(-.22,-.115,.068),(.22,-.115,.068),(.22,.115,.068),(-.22,.115,.068)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',.8,.05,img=svg(c,400,180)),e,0)
def pile(x,y,z0=-1.05):
    L=[]
    for r,n in enumerate((5,4,3)):
        for i in range(n):
            for j in range(2): L.append((x+(i-(n-1)/2)*.45+.04*((i*7+r*3+j)%3-1),y+(j-.5)*.30,z0+.07+r*.145,.10*((i*5+r+j*2)%5-2)*.5))
    cash(L);g=mat('#f1b91f',.2,.03,.12,sp=1)
    for i in range(16): a=i*2.4;tube([(x+math.cos(a)*(1.15+.18*(i%3)),y-.35+.32*math.sin(a),z0+.015+.02*(i%2)),(x+math.cos(a)*(1.15+.18*(i%3)),y-.35+.32*math.sin(a),z0+.035+.02*(i%2))],.075,g,None,.006,18)
def boss(p,rz,t,k=1.35,drop=1.):
    """ไอ้ด่างเวอร์ชันเสี่ย แว่นดำ สร้อยทอง"""
    d=Dog(p,rz,t,k=k);h=empty((0,-.16,.62),d.r);h.rotation_euler=(0,.10*math.sin(t*3),0);z=.055+.55*(1-drop);b=mat('#15161c',.12,.02,sp=1)
    for s_ in(-1,1): o=ball((s_*.088,-.200,z),(.078,.030,.060),b,h,.006,24);ball((s_*.088-.025,-.232,z+.022),(.018,.006,.010),mat('#ffffff',1,0,.9),h,0,8);tube([(s_*.15,-.18,z+.01),(s_*.20,.0,z+.02)],.012,b,h,0,8)
    tube([(-.03,-.215,z+.01),(.03,-.215,z+.01)],.014,b,h,0,8);g=mat('#f1b91f',.18,.03,.12,sp=1)
    tube([(.205*math.cos(a),-.06+.10*math.sin(a),-.215+.05*math.sin(a)) for a in [i*2*math.pi/20 for i in range(21)]],.030,g,h,.006,10,False);tube([(0,-.185,-.30),(0,-.205,-.30)],.070,g,h,.007,24);return d
def crowd(L,md,f=1.):
    for f_,x,y,z in L: o=f_((x,y,z),-.14*x);o.hd.set(md,look=(-.4*x*f,.0));o.legs();[o.arm(z_,(z_*.54,.0,.3),(z_*.45,-.1,.0),'open') for z_ in(-1,1)]
def hips(p): [p.arm(z,(z*.62,-.10,.32),(z*.40,-.42,.12),'fist',(math.pi*.5,0,0)) for z in(-1,1)]
def squat(m): m.legs(kn=((-.20,-.42,.12),(.20,-.42,.12)),ft=((-.18,-.10,-.45),(.18,-.10,-.45)))
def e1(t,d,tk):
    m=soilung(t,tk,'smile',tk>.15);u=pop((t-d*.28)*3);m.arm(1,(.60,-.22,.52),(.60,-.55,.62+.30*max(0,u)),'hold',(math.pi*.95,0,0))
    if u>0: qr((.62,-.66,1.02+.30*u),(.04,0,-.08+.04*math.sin(t*5)),.80*max(.05,min(1.05,u)),m.chest)
    e=t>d*.72
    for f_,x,y,z,r_ in((win,1.02,2.1,-.05,-.25),(yai,-.55,2.9,-.10,.1),(kid,.62,1.6,-.47,-.2)): o=f_((x,y,z),r_);o.hd.set('shock' if e and f_ is win else 'smile',look=(-.4*x,.1));o.legs();[o.arm(s_,(s_*.52,.0,.3),(s_*.44,-.1,.0),'open') for s_ in(-1,1)]
    k=ez(t/(d*.6));cam((-.30+.35*k,-4.0-1.0*k,1.6-.55*k),(-.45+.45*k,0,1.35-.62*k),39,None)
def e2(t,d,tk):
    street();shop();flags(-.95,2.62);pots(((-2.2,-.55),));palm(-3.6,6);house(3.8,8,'#f0d9a8','#c2553f');qr((.02,-.18,.48),(-.05,0,.05),.92,None,True);spk((.58,-.14,.075))
    m=ton((-.78,-1.0,-.05),.62);m.hd.e.rotation_euler=(.02+.04*tk,.05*math.sin(t*4),.10);m.hd.set('smile' if t<d*.72 else 'sly',talk=tk,look=(.6,.1));u=pop(t*2.8);m.arm(1,(.46,-.30,.38),(.24,-.62,.30+.34*u),'hold',(math.pi*.9,0,0));phone((.24,-.70,.52+.34*u),(-.1,.05,.1),m.chest,WALLET,.8);m.arm(-1,(-.52,.0,.3),(-.44,-.1,.0),'open');m.legs()
    p=pa((1.02,.72,.02),-.35);p.hd.e.rotation_euler=(.02,0,-.18);p.hd.set('tired',look=(-.7,.1));hips(p);k=ez(t/d);cam((.0,-5.6+.7*k,1.15),(.02,0,.62+.08*k),35,None)
def e3(t,d,tk):
    street();shop();spk((-.50,-.18,.075),0,1.35,t,.2);u=pop((t-.05)*3);p=pa((.10,.55,0),.10);p.chest.rotation_euler=(.10*u,-.16*u,0);p.hd.e.rotation_euler=(.05,-.20*u,.10);p.hd.set('tired',talk=tk,look=(-.8,.6));p.arm(-1,(-.62,-.10,.70),(-.52,-.12,.66+.40*u),'open',(math.pi*1.0,-.2,.5));p.arm(1,(.60,-.14,.32),(.42,-.52,.26),'fist',(math.pi*.55,0,0))
    k=ez(t/d);cam((-.10,-3.35+.3*k,1.10),(-.08,.5,.90),44,None)
def e4(t,d,tk,lady=0):
    street();shop();spk((.62,-.16,.075));qr((-.95,-.18,.40),(-.05,0,.12),.72,None,True);m=ton((0,-1.15,-.58),0);w=.03*math.sin(t*10);m.hd.e.rotation_euler=(.04,.06*math.sin(t*5),.05)
    m.hd.set('smile' if lady else 'sly',talk=tk,look=(.5*math.sin(t*3),.5),**(dict(fem=True) if lady else {}));[m.arm(s_,(s_*.54,-.26,.36),(s_*(.30+.03*tk),-.50,.84),'open',(math.pi*1.0,0,-s_*.55)) for s_ in(-1,1)];squat(m)
    if lady:
        r=mat('#ff6fa0',.5,.08);h=m.hd.e
        for s_ in(-1,1): ball((-.26+s_*.10,-.20,.50),(.10,.05,.075),r,h,.007,18,lambda x,y,z,s_=s_:(x,y,z*(.45+.55*abs(x)))).rotation_euler=(0,.25,0)
        ball((-.26,-.24,.50),.040,r,h,.006,14)
    p=pa((.22,.72,.02),0);p.chest.rotation_euler=(.05,0,0);p.hd.e.rotation_euler=(0,.05*math.sin(t*2),.35*math.sin(t*2.2));p.hd.set('tired' if lady else 'neutral',look=(0,.8) if lady else (.7*math.sin(t*2.2),.2));hips(p)
    k=ez(t/d);cam((.05,-5.0+.5*k,.50),(.05,-.4,.36),39 if not lady else 42,None)
def e6(t,d,tk): e4(t,d,tk,1)
def e5(t,d,tk):
    street();shop();spk((.88,-.18,.075),0,1.1);p=pa((.18,.55,.02),0);p.chest.rotation_euler=(.12,0,0);p.hd.e.rotation_euler=(.10,-.06,-.08);p.hd.set('tired' if t<d*.6 else 'angry',talk=tk,look=(-.35,.7));u=pop(t*3);p.arm(1,(.62,-.20,.42),(.66,-.55,.44),'point',(math.pi*.5,0,-.5));p.arm(-1,(-.60,-.12,.32),(-.42,-.50,.26),'fist',(math.pi*.55,0,0))
    m=ton((-.62,-.92,-1.02+.20*u),.35);m.hd.e.rotation_euler=(-.18,.05,.15);m.hd.set('shock',look=(.6,-.7));[m.arm(s_,(s_*.54,-.2,.36),(s_*.40,-.45,.55),'open',(math.pi,0,0)) for s_ in(-1,1)]
    k=ez(t/d);cam((-.05,-3.9+.35*k,1.0),(-.02,.2,.72),42,None)
def e7(t,d,tk):
    street();shop();flags(-.95,2.62);m=yai((-.05,-1.0,-.06),.0);m.hd.e.rotation_euler=(.02,.06*math.sin(t*2.4),.05);m.hd.set('happy' if t>d*.75 else 'smile',talk=tk,look=(.5,.2));qr((.70,-1.62,.72),(-.02,0,-.42),.85);m.arm(1,(.58,-.22,.40),(.52,-.56,.52),'hold',(math.pi*.8,0,0));m.arm(-1,(-.56,-.24,.50),(-.24,-.60,.62),'open',(math.pi,0,.3));m.legs()
    z=1.12+.42*math.sin(t*4.2);box((-.05,-1.50,z),(.86,.012,.022),mat('#ff3b30',1,0,1),None,0,0);o=new('sc',[(-.50,-1.505,z),(.40,-1.505,z),(.40,-1.505,z-.20*math.copysign(1,math.cos(t*4.2))),(-.50,-1.505,z-.20*math.copysign(1,math.cos(t*4.2)))],[(0,1,2,3)]);fin(o,mat('#ff5b4a',1,0,.8,alpha=.16),None,0);o.visible_shadow=False
    p=pa((.95,.75,.02),-.3);p.hd.set('shock',look=(-.6,.1));hips(p);k=pop(t*2.2);cam((.12,-4.35+.45*k,1.02),(.10,-1.0,.88),43,None)
def e8(t,d,tk):
    street();shop();flags(-.95,2.62);u=pop((t-.1)*2.6);m=win((-.10,-1.0,.0),.05);m.hd.e.rotation_euler=(-.02+.05*tk,.08*math.sin(t*3),.10);m.hd.set('sly',talk=tk,look=(-.2,.0));m.legs();m.arm(1,(.56,-.12,.32),(.42,-.44,.14),'fist',(math.pi*.5,0,0));m.arm(-1,(-.54,-.30,.44),(-.44,-.72,.34+.36*u),'hold',(math.pi*.95,0,0));phone((-.44,-.82,.58+.36*u),(-.06,.06*math.sin(t*4),.12),m.chest,SLIP,.92)
    p=pa((.92,.72,.02),-.30);p.hd.set('tired',look=(-.7,.1));hips(p);m2=ton((-1.35,.0,-.05) if 0 else (-1.18,-.45,-.05),.35);m2.hd.set('happy',look=(.6,.1));m2.legs();[m2.arm(s_,(s_*.5,.0,.3),(s_*.42,-.1,.0),'open') for s_ in(-1,1)]
    k=ez(t/d);cam((-.02,-4.9+.45*k,1.08),(-.04,-.5,.80),40,None)
def e9(t,d,tk):
    street();shop();p=pa((.0,.55,.02),0);p.hd.e.rotation_euler=(.04,.03*math.sin(t*9),0);p.hd.set('angry',talk=tk,look=(-.1,.6));u=pop(t*2.8);z=-.62+.62*u;p.arm(-1,(-.62,-.20,.30),(-.50,-.62,.22),'hold',(math.pi*.8,0,0));p.arm(1,(.64,-.22,.55),(.58,-.62,.62),'point',(math.pi*.5,0,-1.0))
    phone((-.02,-.55,.02+z*.5),(-.10,0,.03*math.sin(t*7)),None,SLIP,1.75);k=ez(t/d);cam((0,-3.7+.45*k,1.0),(0,.1,.66),44,None)
def e10(t,d,tk):
    bgsoi();m=kid((0,-.05,-.47),0);m.hd.e.rotation_euler=(.06,.05*math.sin(t*3),0);m.hd.set('smile',talk=tk,look=(0,.5 if t<d*.45 else -.05),blink=1 if .6<t<.74 else 0);m.legs();[m.arm(s_,(s_*.54,-.22,.30),(s_*.40,-.52,.18),'hold',(math.pi*.72,0,0)) for s_ in(-1,1)];qr((0,-.66,-.36),(-.12,0,0),1.05)
    a=t>d*.62
    for s_,f_,x in((-1,ton,-1.0),(1,win,1.02)): o=f_((x,1.25,-.04),-s_*-.2);o.hd.set('shock' if a else 'neutral',look=(-.4*s_,.5));o.legs();[o.arm(z_,(z_*.54,.0,.3),(z_*.45,-.1,.0),'open') for z_ in(-1,1)]
    k=ez((t-d*.35)/(d*.5));cam((.06*(1-k),-3.7+.75*k,.42-.22*k),(0,0,.16-.26*k),42,None)
def e11(t,d,tk):
    bgsoi();pile(0,.35);q=E((t-.55)/.35);boss((0,.10,-.60),.10,t,1.45,q);spk((-1.02,-.35,-1.05),tk,1.5,t,.25)
    for i in range(12): a=(t*.55+i*.083)%1;x=-1.15+.21*i;e=empty((x+.12*math.sin(t*3+i),.75-.12*(i%4),2.5-3.3*a));e.rotation_euler=(t*3+i,t*2+i*.7,i);box((0,0,0),(.26,.13,.006),mat(['#8fd39a','#a9e0b0'][i%2],.8,.05),e,.004,0)
    k=pop(t*1.6);cam((.10,-4.7+.75*k,.35),(0,0,.10+.06*k),40,None)
def e12(t,d,tk):
    bgsoi();sh=.010*math.sin(t*40);crowd(((lung,-.98,1.3,.02),(yai,.98,1.35,-.08),(win,-.45,2.1,.0),(ton,.50,2.0,.0)),'shock');p=pa((sh,0,.0),0);p.hd.e.rotation_euler=(.02,sh*2,0);p.hd.set('shock',talk=.2+.8*tk);[p.arm(s_,(s_*.62,-.10,.62),(s_*.48,-.30,1.02),'open',(math.pi,0,s_*.4)) for s_ in(-1,1)]
    k=pop(t*3.2);cam((0,-3.9+.8*k,1.08),(0,0,1.0),42,None)
def e13(t,d,tk):
    bgsoi();a=pop((t-d*.60)*2.8);pile(.55,.45);boss((.60,.20,-.60),-.42,t,1.18,1.);m=ton((-.62,-.75,-.55),.72);m.chest.rotation_euler=(.18,0,0);m.hd.e.rotation_euler=(.12,.05,.10);m.hd.set('smile' if a<=0 else 'cry',talk=tk,look=(.6,.1),t=t);[m.arm(s_,(s_*.44,-.30,.42),(s_*.05,-.54,.62),'open',(math.pi,0,s_*.08)) for s_ in(-1,1)];squat(m)
    if a>0: s=max(.05,min(1.06,a));e=empty((.42,-.72,-.78+.22*s));e.rotation_euler=(-.06,0,.05);e.scale=(s,)*3;sign((0,0,0),(1.02,.04,.52),'<rect width="1020" height="520" fill="#fff2cf"/><rect x="16" y="16" width="988" height="488" fill="none" stroke="#a8683a" stroke-width="22"/>'+txt('ให้ยืม โฮ่ง!',510,215,170,'#7b2d26')+txt('ดอกร้อยละ 20',510,410,150,'#d3362b'),1020,520,(0,0,0),0,e)
    crowd(((pa,-.95,1.9,.0),(kid,1.45,1.6,-.47)),'happy');k=ez(t/d);cam((.02,-5.3+.65*k,.62),(.04,-.1,.12),40,None)
