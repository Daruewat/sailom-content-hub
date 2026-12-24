"""สถานที่นอกถนน สำหรับเรื่องผีในชีวิตประจำวัน (แต่งขึ้นทั้งหมด ไม่มียี่ห้อ)
g_room act: rest dark closet window knock   g_hall act: walk door   g_lift act: ride open   g_store act: quiet guest
ใส่ hero (สีหน้า) lady ({'face','near'}) say ได้เหมือนฉากอื่น  ไฟดับ lights:false"""
import math,random
import cine as C
from motion import Sp,put,T,ease,flick,wob,TAU,D,Who,HM,GM,L_,G,OL
def lad(sc): L=L_(sc);return L,(GM.get(L.get('face'),'grin') if L else '')
def R(x,y,w,h,f,r=0,s=6,e=''): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" fill="{f}" stroke="{OL}" stroke-width="{s}" {e}/>'
def dim(W,H,a,c='#02070e'): return Sp(f'<rect width="{W}" height="{H}" fill="{c}" opacity="{a}"/>',W,H)
def eyes(): return Sp(''.join(f'<ellipse cx="{x}" cy="40" rx="15" ry="19" fill="#ff3b2e"/><circle cx="{x}" cy="40" r="6" fill="#fff2c8"/>' for x in(40,104))+'',150,80)
def s_room(w,sc,dur):
    """ห้องเช่าเล็ก: เตียง ตู้เสื้อผ้า หน้าต่าง พัดลม โคมไฟ"""
    W,H=D(w);act=sc.get('act','rest');fl=800 if w else 1360;L,gm=lad(sc);off=sc.get('lights')is False or act=='dark';r=random.Random(3)
    wall='#38566a';o=f'<rect width="{W}" height="{H}" fill="{wall}"/>'+''.join(f'<rect x="{x}" width="3" height="{fl}" fill="#2f4a5c"/>' for x in range(0,W,96))+f'<rect y="{fl-26}" width="{W}" height="26" fill="#22384a" stroke="{OL}" stroke-width="5"/><rect y="{fl}" width="{W}" height="{H}" fill="#4a3426"/>'+''.join(f'<path d="M0 {y} H{W}" stroke="#35241a" stroke-width="5"/>' for y in range(fl+54,H,66))
    # หน้าต่าง
    nx,ny,nw,nh=(150,130,360,390) if w else (70,330,330,440)
    o+=R(nx-22,ny-22,nw+44,nh+44,'#7a5a3e',10)+R(nx,ny,nw,nh,'#0d2a3c')+f'<circle cx="{nx+nw*.7:.0f}" cy="{ny+nh*.26:.0f}" r="44" fill="#eef6dc"/>'+f'<path d="M{nx} {ny+nh*.8:.0f} q{nw*.2:.0f} -70 {nw*.4:.0f} -20 q{nw*.3:.0f} -80 {nw*.6:.0f} 0 V{ny+nh} H{nx}Z" fill="#081a26"/>'
    # ตู้เสื้อผ้า
    cw,ch=(330,640) if w else (330,760);cx,cy=(W-cw-110,fl-ch+14) if w else (W-cw-40,fl-ch+14);o+=R(cx,cy,cw,ch,'#6e4a30',12,9)+R(cx+18,cy+22,cw-36,ch-70,'#0a0d12',6)+f'<rect x="{cx+26}" y="{cy+ch-34}" width="{cw-52}" height="10" fill="#55371f"/>'
    bar=f'<path d="M{nx+nw/2:.0f} {ny} V{ny+nh} M{nx} {ny+nh*.5:.0f} H{nx+nw}" stroke="#7a5a3e" stroke-width="16"/>'+''.join(f'<path d="M{x} {ny-50} q{q} {nh*.6:.0f} 0 {nh+110}  h{s_*96} q{-q*.6:.0f} -{nh*.6:.0f} 0 -{nh+110}Z" fill="#9b3d3a" stroke="{OL}" stroke-width="6"/>' for x,q,s_ in((nx-60,30,1),(nx+nw+60,-30,-1)))+f'<path d="M{nx-90} {ny-50} H{nx+nw+90}" stroke="#c9a878" stroke-width="14" stroke-linecap="round"/>'
    bg=Sp(o,W,H);win=Sp(bar,W,H);hw=(cw-36)/2
    dl,dr=[Sp(R(0,0,hw,ch-70,'#8a5f3d',4,6)+R(18,26,hw-36,(ch-70)*.4,'#7c5335',4,4)+R(18,(ch-70)*.5,hw-36,(ch-70)*.42,'#7c5335',4,4)+f'<circle cx="{hw-16 if k==0 else 16:.0f}" cy="{(ch-70)*.47:.0f}" r="9" fill="#e6c36a" stroke="{OL}" stroke-width="4"/>',int(hw)+4,ch-66) for k in(0,1)]
    # เตียงกับโต๊ะข้าง
    bx,by=(560,fl+20) if w else (-60,fl+90);bl=820 if w else 900
    bed=Sp(R(bx,by-60,bl,150,'#d8dde2',26,8)+R(bx-20,by+40,bl+40,150,'#5a3d28',12,8)+f'<path d="M{bx} {by+6} q{bl*.25:.0f} -50 {bl*.5:.0f} -14 t{bl*.5:.0f} 0 V{by+90} H{bx}Z" fill="#3f7d8c" stroke="{OL}" stroke-width="7"/>'+('' if w else R(bx-20,by+70,bl+40,H,'#3f7d8c',0,7)+''.join(f'<path d="M{q} {by+90} q14 260 -6 {H-by}" stroke="#336673" stroke-width="9" fill="none"/>' for q in range(110,int(bx+bl),170))),W,H)
    lampx,lampy=(1400-120,fl-40) if w else (930,fl+20);lamp=Sp(R(lampx-70,lampy,140,170,'#7a5236',8,7)+f'<path d="M{lampx-12} {lampy} v-70 h24 v70Z" fill="#c9a878" stroke="{OL}" stroke-width="5"/><path d="M{lampx-60} {lampy-66} L{lampx-34} {lampy-150} H{lampx+34} L{lampx+60} {lampy-66}Z" fill="{"#54606a" if off else "#ffd98a"}" stroke="{OL}" stroke-width="7"/>',W,H);gl=Sp(G(lampx,lampy-110,560,'warm',.8),W,H)
    dk=dim(W,H,.62 if off else .26);mo=Sp(G(nx+nw/2,ny+nh/2,620,'teal',.55),W,H);say=sc.get('say',{}).get('who');s=.78 if w else .98;x=(bx+bl*.42) if w else 380;hy=by-420*s if w else by-470*s
    m=Who('man',x,hy,s,W,H,HM.get(sc.get('hero'),'shock' if act!='rest' else 'tired'),look=1 if act in('closet','knock') else -1 if act=='window' else 0,seed=2)
    near=bool(L and L.get('near'));g=None
    if L:
        gx,gy,gs=(nx+nw/2,ny+nh*.52,.42) if act=='window' else (cx+cw/2,cy+190,.60) if act=='closet' else (W*.80,fl-(520 if w else 640),.56 if w else .62) if not near else (x+(420 if w else 330),hy-60,.92);g=Who('ghost',gx,gy,gs,W,H,gm,act in('rest','dark','knock') and not near,seed=5);ga=Sp(G(gx,gy+60,430*gs+120,'red' if gm=='grin' else 'teal',.9),W,H)
    ey=eyes();cp=(cx+18,cy+22,cx+cw-18,cy+ch-48)
    def draw(F,t,talk):
        put(F,bg);u=0
        if g and act=='window': b=F.copy();put(b,ga);g.draw(b,t,talk if say=='lady' else 0);F[ny:ny+nh,nx:nx+nw]=b[ny:ny+nh,nx:nx+nw]
        put(F,win,T(nx+nw/2,ny,0,0,.5*math.sin(t*.9)))
        if act=='closet':
            u=ease((t-dur*.18)/(dur*.5))*(.86 if g else .5)
            if g: b=F.copy();put(b,ga);g.draw(b,t,talk if say=='lady' else 0);F[cp[1]:cp[3],cp[0]:cp[2]]=b[cp[1]:cp[3],cp[0]:cp[2]]
            else: put(F,ey,T(75,40,cx+cw/2-75,cy+210,0,1,.15+.85*(1 if math.sin(t*2.6)>-.9 else 0)),ease((t-dur*.4)/.5))
        put(F,dl,T(0,0,cx+18,cy+22,0,max(.12,1-u),1));put(F,dr,T(hw,0,cx+18+hw,cy+22,0,max(.12,1-u),1));put(F,mo,None,.8+.1*math.sin(t))
        if g and act not in('window','closet') and not near: put(F,ga,None,.8+.2*math.sin(t*3));g.draw(F,t,talk if say=='lady' else 0,None,.94)
        put(F,bed) if w else None;put(F,lamp);f=1 if off else (.35+.65*abs(math.sin(t*23)) if act=='knock' and int(t*2)%3==0 else 1);m.draw(F,t,talk if say=='hero' else 0);w or put(F,bed)
        if not w: pass
        put(F,dk);off or put(F,gl,None,.9*f)
        if near and g: put(F,ga);g.draw(F,t,talk if say=='lady' else 0)
    if act=='closet': draw.focus=(cx+cw/2,cy+300)
    if act=='window': draw.focus=(nx+nw/2,ny+nh/2)
    draw.shake=act=='knock';return draw
def door(W,x,y,dw,dh,no,c='#7b5234'): return R(x-16,y-16,dw+32,dh+16,'#2b3a46',4,6)+R(x,y,dw,dh,c,4,7)+R(x+dw*.14,y+dh*.08,dw*.72,dh*.34,'#6b452b',4,4)+R(x+dw*.14,y+dh*.52,dw*.72,dh*.38,'#6b452b',4,4)+f'<circle cx="{x+dw*.86:.0f}" cy="{y+dh*.5:.0f}" r="{dw*.05:.0f}" fill="#e6c36a" stroke="{OL}" stroke-width="4"/><text x="{x+dw/2:.0f}" y="{y+dh*.27:.0f}" font-size="{dw*.24:.0f}" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#f2e3bd">{no}</text>'
def s_hall(w,sc,dur):
    """ทางเดินหอพัก มองตรงเข้าไป ไฟนีออนติดๆ ดับๆ"""
    W,H=D(w);L,gm=lad(sc);act=sc.get('act','walk');off=sc.get('lights')is False;vx,vy=W/2,H*(.40 if w else .42);k0=.16;say=sc.get('say',{}).get('who')
    P=lambda x,y,k:(vx+(x-vx)*k,vy+(y-vy)*k);q=lambda a,b,k:' '.join(f'{u:.0f} {v:.0f}' for u,v in(P(a[0],a[1],1),P(b[0],b[1],1),P(b[0],b[1],k),P(a[0],a[1],k)))
    A,B,Cc,Dd=(0,0),(W,0),(W,H),(0,H);pg=lambda s,f:f'<polygon points="{s}" fill="{f}" stroke="{OL}" stroke-width="6"/>'
    o=f'<rect width="{W}" height="{H}" fill="#0a1620"/>'+pg(q(A,B,k0),'#31485a')+pg(q(Dd,Cc,k0),'#3f4a50')+pg(q(A,Dd,k0),'#476a78')+pg(q(B,Cc,k0),'#3d5e6c')
    ew,eh=W*k0,H*k0;ex,ey_=P(0,0,k0);o+=R(ex,ey_,ew,eh,'#12222e',0,5)
    K=[1.0,.62,.40,.27]
    for i,k in enumerate(K[:-1]):                                                     # ประตูสองข้าง และกระเบื้องพื้น
        a,b=k*.93,K[i+1]*1.12
        for sd in(0,W):
            t_=[P(sd,H*.20,a),P(sd,H*.20,b),P(sd,H,b),P(sd,H,a)];o+=f'<polygon points="{" ".join(f"{u:.0f} {v:.0f}" for u,v in t_)}" fill="#744b30" stroke="{OL}" stroke-width="{8*k+2:.0f}"/>';kx=b+(a-b)*.22;u,v=P(sd,H*.60,kx);o+=f'<circle cx="{u:.0f}" cy="{v:.0f}" r="{16*k:.0f}" fill="#e6c36a" stroke="{OL}" stroke-width="3"/>'
    for k in(.9,.7,.54,.42,.33,.26,.2): u,v=P(0,H,k);o+=f'<path d="M{u:.0f} {v:.0f} H{W-u:.0f}" stroke="#2c363c" stroke-width="{7*k:.0f}"/>'
    lt=''
    for k in(.80,.50,.32): (a,b),(c,d)=P(W*.40,0,k),P(W*.60,0,k*.86);lt+=f'<polygon points="{a:.0f} {b:.0f} {W-a:.0f} {b:.0f} {c:.0f} {d:.0f} {W-c:.0f} {d:.0f}" fill="#e9fff6" stroke="{OL}" stroke-width="4"/>'
    bg=Sp(o,W,H);li=Sp(lt+G(vx,vy*.45,W*.5 if w else 760,'teal',.55),W,H);dk=dim(W,H,.60 if off else .22);dd=dim(W,H,.45);s=.62 if w else .86;fy=H*.99 if w else 1690
    m=Who('man',W*(.30 if w else .29),fy-1190*s,s,W,H,HM.get(sc.get('hero'),'shock' if L else 'tired'),True,look=1,seed=2);g=None
    if L: gs0,gs1=(.16,.30) if not L.get('near') else (.42,.62);g=Who('ghost',0,0,gs1*(1 if w else 1.25),W,H,gm,True,seed=5);z=gs1*(1 if w else 1.25);ga=Sp(G(400,400,390,'red' if gm=='grin' else 'teal',.9),800,800)
    if L: g=Who('ghost',vx+(W*.16 if L.get('near') else 0),vy-430*z,z,W,H,gm,True,seed=5)
    def draw(F,t,talk):
        n=flick(t,dur) if not off else 0;n=n if isinstance(n,(int,float)) else 1;fz=1 if (math.sin(t*9)+math.sin(t*23.7))>-1.25 else .15;put(F,bg);off or put(F,li,None,fz)
        if g:
            e=ease(t/dur);x,y=vx+(W*.16 if L.get('near') else 0),vy;sc_=(gs0/gs1)+(1-gs0/gs1)*e if not L.get('near') else 1;put(F,ga,T(400,400,x-400,y-400+120*z,0,z*1.9*sc_),.8*max(.4,fz));g.draw(F,t,talk if say=='lady' else 0,T(x,y,0,0,0,sc_),.95*max(.5,fz))
        m.draw(F,t,talk if say=='hero' else 0);put(F,dk)
        if not off and fz<1: put(F,dd)
    draw.focus=(vx,vy) if act=='door' else None;return draw
def s_lift(w,sc,dur):
    """ในลิฟต์ เลขชั้นวิ่ง ประตูเปิดเมื่อ act=open"""
    W,H=D(w);L,gm=lad(sc);act=sc.get('act','ride');off=sc.get('lights')is False;say=sc.get('say',{}).get('who');fw=900 if w else 820;x0=W/2-fw/2;y0=190 if w else 400;yb=930 if w else 1480;fh=yb-y0
    o=f'<rect width="{W}" height="{H}" fill="#56707c"/>'+''.join(f'<rect x="{x}" width="6" height="{H}" fill="#48606c"/>' for x in range(30,W,150))+f'<rect y="{yb}" width="{W}" height="{H}" fill="#2a343b" stroke="{OL}" stroke-width="7"/>'+R(x0-34,y0-34,fw+68,fh+34,'#3c4d57',8,9)
    hall=R(x0,y0,fw,fh,'#0c1a25',0,0)+f'<path d="M{x0} {yb} L{x0+fw*.3:.0f} {y0+fh*.62:.0f} H{x0+fw*.7:.0f} L{x0+fw} {yb}Z" fill="#1d2a33"/>'+R(x0+fw*.3,y0+fh*.12,fw*.4,fh*.5,'#12232f',0,4)+f'<ellipse cx="{W/2}" cy="{y0+fh*.4:.0f}" rx="{fw*.4:.0f}" ry="{fh*.4:.0f}" fill="url(#teal)" opacity=".5"/>'
    pw,ph=(170,330) if w else (150,330);px,py=(W/2+fw/2+90,430) if w else (W-190,820);n=[8,7,6,5,4,3,2,1]
    pan=R(px,py,pw,ph,'#c7d0d4',14,7)+''.join(f'<circle cx="{px+pw*(.3 if i%2==0 else .7):.0f}" cy="{py+44+i//2*70}" r="24" fill="{"#ffcf5a" if v==4 else "#eef3f4"}" stroke="{OL}" stroke-width="5"/><text x="{px+pw*(.3 if i%2==0 else .7):.0f}" y="{py+55+i//2*70}" font-size="30" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#1b2733">{v}</text>' for i,v in enumerate(n)) if w else ''
    bg=Sp(o+hall,W,H);pn=Sp(pan+R(W/2-120,y0-160,240,104,'#10161c',14,7),W,H);num=[Sp(f'<text x="100" y="84" font-size="88" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#ff5a3c">{v}</text>',200,110) for v in(1,2,3,4)]
    dr=Sp(R(0,0,fw/2,fh,'#93a7b0',0,7)+f'<rect x="30" y="20" width="26" height="{fh-40}" fill="#aebfc6" opacity=".7"/>',int(fw/2)+4,fh+4);s=.66 if w else .92;fy=(1130 if w else 1800)
    m=Who('man',W*(.27 if w else .30),fy-1190*s,s,W,H,HM.get(sc.get('hero'),'shock' if L else 'tired'),True,look=1,seed=2);g=ga=None
    if L:
        z=(.52 if w else .74) if act=='open' else (.62 if w else .84);gx=W/2 if act=='open' else W*.72;gy=(yb-10 if act=='open' else fy-20)-1190*z;g=Who('ghost',gx,gy,z,W,H,gm,True,seed=5);ga=Sp(G(gx,gy+480*z,560*z+100,'red' if gm=='grin' else 'teal',.9),W,H)
    dk=dim(W,H,.58 if off else .20);li=Sp(f'<rect x="{W*.2:.0f}" width="{W*.6:.0f}" height="34" fill="#f2fff8" stroke="{OL}" stroke-width="5"/>'+G(W/2,0,W*.45 if w else 800,'teal',.5),W,H);X0,X1=int(x0),int(x0+fw)
    def draw(F,t,talk):
        put(F,bg);u=ease((t-dur*.22)/(dur*.4)) if act=='open' else 0
        if g and act=='open': put(F,ga);g.draw(F,t,talk if say=='lady' else 0)
        if act!='open' or u<1:
            b=F.copy();put(b,dr,T(0,0,x0-u*fw/2,y0));put(b,dr,T(0,0,W/2+u*fw/2,y0));F[y0:yb,X0:X1]=b[y0:yb,X0:X1]
        j=min(3,int(t/dur*4.2)) if act!='open' else 3;fz=1 if off or (math.sin(t*11)+math.sin(t*27))>-1.4 else .2;put(F,pn);off or put(F,num[j],T(100,55,W/2-100,y0-163+(6*math.sin(t*20) if j==3 and act!='open' else 0)));off or put(F,li,None,fz)
        if g and act!='open': a=ease((t-dur*.35)/.5);put(F,ga,None,a);g.draw(F,t,talk if say=='lady' else 0,None,a*.95)
        m.draw(F,t,talk if say=='hero' else 0,T(0,0,0,0 if act=='open' else 2*math.sin(t*31)));put(F,dk)
    draw.push=.07;return draw
def s_store(w,sc,dur):
    """ร้านสะดวกซื้อกะดึก: เคาน์เตอร์ ชั้นของ ประตูกระจก"""
    W,H=D(w);L,gm=lad(sc);act=sc.get('act','quiet');off=sc.get('lights')is False;say=sc.get('say',{}).get('who');fl=760 if w else 1260;r=random.Random(5);c=['#e0564e','#f2b33d','#4fae7a','#4a8fd0','#c77bc2','#eee6cf']
    o=f'<rect width="{W}" height="{H}" fill="#d9e6e2"/><rect y="{fl}" width="{W}" height="{H}" fill="#8fa3a6"/>'+''.join(f'<path d="M{x} {fl} L{W/2+(x-W/2)*2.1:.0f} {H}" stroke="#7b8f93" stroke-width="5"/>' for x in range(0,W+1,120))
    sx,sw,sy,rows=(70,760,150,4) if w else (40,560,430,5);sh=(fl-sy)/rows
    for q in range(rows):
        y=sy+q*sh;o+=R(sx,y,sw,sh,'#f5f1e6',0,6);x=sx+18
        while x<sx+sw-60: bw=r.randint(34,62);bh=sh*r.uniform(.45,.72);k=r.choice(c);o+=R(x,y+sh-bh-8,bw,bh,k,8 if r.random()<.5 else 3,4)+f'<rect x="{x+7:.0f}" y="{y+sh-bh*.62-8:.0f}" width="{bw-14}" height="{bh*.22:.0f}" fill="#fff" opacity=".75"/>';x+=bw+10
    dx,dw,dy=(1130,560,130) if w else (650,390,430);o+=R(dx-20,dy-20,dw+40,fl-dy+20,'#4c6a72',4,8)+R(dx,dy,dw,fl-dy,'#0c2231',0,5)+f'<circle cx="{dx+dw*.8:.0f}" cy="{dy+90}" r="34" fill="#eef6dc"/><path d="M{dx} {fl-90} h{dw} v90 h-{dw}Z" fill="#13222c"/>'
    glass=f'<path d="M{dx+dw/2:.0f} {dy} V{fl}" stroke="#4c6a72" stroke-width="16"/><path d="M{dx+40} {fl} L{dx+dw*.36:.0f} {dy} h50 L{dx+90} {fl}Z" fill="#fff" opacity=".10"/>'+R(dx+dw*.12,dy+40,dw*.76,70,'#10303a',12,5)+f'<text x="{dx+dw/2:.0f}" y="{dy+91}" font-size="{44 if w else 38}" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#ffe27a">เปิดตลอดคืน</text>'
    ty=850 if w else 1430;ct=R(-20,ty,W+40,H,'#6f8a90',0,9)+f'<rect y="{ty+10}" width="{W}" height="26" fill="#2f9a8a"/><rect y="{ty+70}" width="{W}" height="18" fill="#f2b33d"/>'+R(W*.68,ty-150,230,150,'#39464e',10,8)+R(W*.68+24,ty-126,182,80,'#9fe8d8',6,5)
    bg=Sp(o,W,H);gs=Sp(glass,W,H);co=Sp(ct,W,H);s=.86 if w else 1.12;m=Who('man',W*(.36 if w else .36),ty-560*s,s,W,H,HM.get(sc.get('hero'),'shock' if L else 'tired'),look=1,seed=2);g=ga=None
    if L:
        inn=bool(L.get('near')) or act=='guest';z=(.86 if w else 1.06) if inn else (.46 if w else .60);gx,gy=(W*.70,ty-600*z) if inn else (dx+dw*.42,fl-1060*z);g=Who('ghost',gx,gy,z,W,H,gm,not inn,seed=5);ga=Sp(G(gx,gy+160*z,480*z,'red' if gm=='grin' else 'teal',.9),W,H)
    tb=Sp(''.join(f'<rect x="{W*q-150:.0f}" y="{30 if w else 230}" width="300" height="34" rx="10" fill="#fff" stroke="{OL}" stroke-width="5"/>' for q in(.28,.72)),W,H);dk=dim(W,H,.66 if off else .30);dd=dim(W,H,.5);bx=(int(dx),int(dy),int(dx+dw),int(fl))
    def draw(F,t,talk):
        put(F,bg);fz=off or (math.sin(t*8)+math.sin(t*21.3))>-1.5
        if g and not inn: b=F.copy();put(b,ga);g.draw(b,t,talk if say=='lady' else 0);F[bx[1]:bx[3],bx[0]:bx[2]]=b[bx[1]:bx[3],bx[0]:bx[2]]
        put(F,gs);put(F,dk)
        if g and inn: a=ease(t/.6) if sc.get('appear') else 1;put(F,ga,None,a);g.draw(F,t,talk if say=='lady' else 0,None,a)
        m.draw(F,t,talk if say=='hero' else 0);put(F,co);off or put(F,tb,None,1 if fz else .2)
        if not fz: put(F,dd)
    draw.push=.06;return draw
SHOTS={'g_room':s_room,'g_hall':s_hall,'g_lift':s_lift,'g_store':s_store}
