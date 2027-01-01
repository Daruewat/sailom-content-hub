"""สถานที่นอกถนน สำหรับเรื่องผีในชีวิตประจำวัน (แต่งขึ้นทั้งหมด ไม่มียี่ห้อ)
g_room act: rest dark closet window knock   g_hall act: walk door   g_lift act: ride open touch   g_store act: quiet guest
g_lift act: out = มองจากนอกลิฟต์  item:"helmet" (ห้อง/ลิฟต์)  floor: เลขชั้น   g_desk ป้าเจ้าของหอ   g_panel act: three four   g_note line1 line2
ผีเลือกตัวได้: lady.who = ไม่ใส่ (ผมยาว) | chang ลุงช่าง | yai คุณยาย
ใส่ hero (สีหน้า) lady ({'face','near'}) say ได้เหมือนฉากอื่น  ไฟดับ lights:false"""
import math,random
import cine as C,people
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
    hel=Sp(people.helmet(bx+bl*.80 if w else 700,by-4 if w else by+6,.62 if w else .8,-8),W,H) if sc.get('item')=='helmet' else None
    dk=dim(W,H,.62 if off else .26);mo=Sp(G(nx+nw/2,ny+nh/2,620,'teal',.55),W,H);say=sc.get('say',{}).get('who');s=.78 if w else .98;x=(bx+bl*.42) if w else 380;hy=by-420*s if w else by-470*s
    m=Who('man',x,hy,s,W,H,HM.get(sc.get('hero'),'shock' if act!='rest' else 'tired'),look=1 if act in('closet','knock') else -1 if act=='window' else 0,seed=2)
    near=bool(L and L.get('near'));g=None
    if L:
        gx,gy,gs=(nx+nw/2,ny+nh*.52,.42) if act=='window' else (cx+cw/2,cy+190,.60) if act=='closet' else (W*.80,fl-(520 if w else 640),.56 if w else .62) if not near else (x+(420 if w else 330),hy-60,.92);g=Who('ghost',gx,gy,gs,W,H,gm,act in('rest','dark','knock') and not near,seed=5,who=L.get('who',''));ga=Sp(G(gx,gy+60,430*gs+120,'red' if gm=='grin' else 'teal',.9),W,H)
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
        put(F,bed) if w else None;put(F,lamp);f=1 if off else (.35+.65*abs(math.sin(t*23)) if act=='knock' and int(t*2)%3==0 else 1);m.draw(F,t,talk if say=='hero' else 0);w or put(F,bed);hel and put(F,hel)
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
    if L: gs0,gs1=(.16,.30) if not L.get('near') else (.42,.62);g=Who('ghost',0,0,gs1*(1 if w else 1.25),W,H,gm,True,seed=5,who=L.get('who',''));z=gs1*(1 if w else 1.25);ga=Sp(G(400,400,390,'red' if gm=='grin' else 'teal',.9),800,800)
    if L: g=Who('ghost',vx+(W*.16 if L.get('near') else 0),vy-430*z,z,W,H,gm,True,seed=5,who=L.get('who',''))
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
    pw,ph=(170,330) if w else (150,330);px,py=(W/2+fw/2+90,430) if w else (W-190,820);n=[3,2,1]
    pan=R(px,py,pw,ph,'#c7d0d4',14,7)+''.join(f'<circle cx="{px+pw/2:.0f}" cy="{py+64+i*96}" r="34" fill="#eef3f4" stroke="{OL}" stroke-width="5"/><text x="{px+pw/2:.0f}" y="{py+75+i*96}" font-size="30" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#1b2733">{v}</text>' for i,v in enumerate(n)) if w else ''
    if act=='out': hall=R(x0,y0,fw,fh,'#8fa7ae',0,0)+f'<path d="M{x0} {yb} L{x0+fw*.16:.0f} {yb-fh*.13:.0f} H{x0+fw*.84:.0f} L{x0+fw} {yb}Z" fill="#46545c" stroke="{OL}" stroke-width="5"/>'+R(x0+fw*.16,y0+fh*.06,fw*.68,fh*.81,'#b8c9cd',0,5)+f'<path d="M{x0+fw*.16:.0f} {y0+fh*.55:.0f} h{fw*.68:.0f}" stroke="#6d828a" stroke-width="16"/><path d="M{x0+fw*.28:.0f} {y0+fh*.08:.0f} h{fw*.44:.0f} v22 h-{fw*.44:.0f}Z" fill="#fffbe0" stroke="{OL}" stroke-width="4"/>'+(people.helmet(x0+fw*(.71 if not w else .62),yb-fh*.09,.72 if w else .74,-10) if sc.get('item')=='helmet' else '')
    bg=Sp(o+hall,W,H);pn=Sp(pan+R(W/2-120,y0-160,240,104,'#10161c',14,7),W,H);num=[Sp(f'<text x="100" y="84" font-size="88" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#ff5a3c">{v}</text>',200,110) for v in(1,2,3,4)]
    dr=Sp(R(0,0,fw/2,fh,'#93a7b0',0,7)+f'<rect x="30" y="20" width="26" height="{fh-40}" fill="#aebfc6" opacity=".7"/>',int(fw/2)+4,fh+4);s=.66 if w else .92;fy=(1130 if w else 1800)
    m=Who('man',W*(.27 if w else .30),fy-1190*s,s,W,H,HM.get(sc.get('hero'),'shock' if L else 'tired'),True,look=1,seed=2);g=ga=None;op=False
    if L:
        op=act in('open','out');z=(.52 if w else .74) if op else (.62 if w else .84);gx=W*(.5 if act=='open' else .58) if op else W*(.49 if act=='touch' and w else .72);gy=(yb-10 if op else fy-20)-1190*z;g=Who('ghost',gx,gy,z,W,H,gm,True,seed=5,who=L.get('who',''));ga=Sp(G(gx,gy+480*z,560*z+100,'red' if gm=='grin' else 'teal',.9),W,H)
    th=None
    if act=='touch' and L:
        mx,my,zz=W*(.27 if w else .30),fy-1190*s,(.62 if w else .84);sx,sy=mx+178*s,my+292*s;ax,ay=W*(.49 if w else .72)-205*zz,(fy-20)-1190*zz+330*zz;sl,hn=('#6a5a4a','#a9b6c0') if L.get('who')=='yai' else ('#dfe9f2','#9fb2c2') if L.get('who')!='takian' else ('#c9a07c','#d3b592')
        k_=s;cx_,cy_=(sx+ax)/2+34*k_,(sy+ay)/2+74*k_;q_=f'M{ax+70:.0f} {ay+34:.0f} Q{cx_:.0f} {cy_:.0f} {sx+44*k_:.0f} {sy-6*k_:.0f}';fg=''.join(f'<path d="M{sx+(40-i*3)*k_:.0f} {sy+(-34+i*17)*k_:.0f} q{-52*k_:.0f} {(-26+i*7)*k_:.0f} {-96*k_:.0f} {(14+i*9)*k_:.0f}" fill="none" stroke="{OL}" stroke-width="{25*k_:.0f}" stroke-linecap="round"/>' for i in range(4))
        fh_=''.join(f'<path d="M{sx+(40-i*3)*k_:.0f} {sy+(-34+i*17)*k_:.0f} q{-52*k_:.0f} {(-26+i*7)*k_:.0f} {-96*k_:.0f} {(14+i*9)*k_:.0f}" fill="none" stroke="{hn}" stroke-width="{15*k_:.0f}" stroke-linecap="round"/><path d="M{sx+(-4-i*3)*k_:.0f} {sy+(-48+i*21)*k_:.0f} q{-8*k_:.0f} {-3*k_:.0f} {-15*k_:.0f} {2*k_:.0f}" stroke="#5d6b78" stroke-width="{4*k_:.0f}" fill="none"/><ellipse cx="{sx+(-57-i*3)*k_:.0f}" cy="{sy+(-18+i*26)*k_:.0f}" rx="{7*k_:.0f}" ry="{5*k_:.0f}" fill="#4b5563"/>' for i in range(4))
        th=Sp(f'<path d="{q_}" fill="none" stroke="{OL}" stroke-width="{78*k_:.0f}" stroke-linecap="round"/><path d="{q_}" fill="none" stroke="{sl}" stroke-width="{64*k_:.0f}" stroke-linecap="round"/>'+fg+f'<ellipse cx="{sx+40*k_:.0f}" cy="{sy-6*k_:.0f}" rx="{44*k_:.0f}" ry="{40*k_:.0f}" fill="{hn}" stroke="{OL}" stroke-width="6"/>'+fh_+f'<path d="M{sx+62*k_:.0f} {sy-30*k_:.0f} q{-14*k_:.0f} {22*k_:.0f} {-2*k_:.0f} {46*k_:.0f} M{sx+44*k_:.0f} {sy-34*k_:.0f} q{-12*k_:.0f} {20*k_:.0f} {-4*k_:.0f} {42*k_:.0f}" stroke="#6d7c8a" stroke-width="{5*k_:.0f}" fill="none" stroke-linecap="round"/>',W,H)
    dk=dim(W,H,.58 if off else .20);li=Sp(f'<rect x="{W*.2:.0f}" width="{W*.6:.0f}" height="34" fill="#f2fff8" stroke="{OL}" stroke-width="5"/>'+G(W/2,0,W*.45 if w else 800,'teal',.5),W,H);X0,X1=int(x0),int(x0+fw)
    def draw(F,t,talk):
        put(F,bg);u=ease((t-dur*.22)/(dur*.4)) if act in('open','out') else 0
        if g and op: put(F,ga);g.draw(F,t,talk if say=='lady' else 0)
        if act not in('open','out') or u<1:
            b=F.copy();put(b,dr,T(0,0,x0-u*fw/2,y0));put(b,dr,T(0,0,W/2+u*fw/2,y0));F[y0:yb,X0:X1]=b[y0:yb,X0:X1]
        j=int(sc['floor'])-1 if sc.get('floor') in(1,2,3,4) else 2 if act=='out' else min(3,int(t/dur*4.2)) if act!='open' else 3;fz=1 if off or (math.sin(t*11)+math.sin(t*27))>-1.4 else .2;put(F,pn);off or put(F,num[j],T(100,55,W/2-100,y0-163+(6*math.sin(t*20) if j==3 and act=='ride' else 0)));off or put(F,li,None,fz)
        if g and not op: a=ease((t-dur*.35)/.5);put(F,ga,None,a);g.draw(F,t,talk if say=='lady' else 0,None,a*.95)
        m.draw(F,t,talk if say=='hero' else 0,T(0,0,0,0 if act!='ride' else 2*math.sin(t*31)))
        if th: u=ease((t-dur*.18)/.9);put(F,th,T(0,0,(1-u)*260*s,(1-u)*130*s),min(1,u*3))
        put(F,dk)
    draw.push=.07
    if th: draw.focus=(sx,sy-90*s)
    return draw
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
        inn=bool(L.get('near')) or act=='guest';z=(.86 if w else 1.06) if inn else (.46 if w else .60);gx,gy=(W*.70,ty-600*z) if inn else (dx+dw*.42,fl-1060*z);g=Who('ghost',gx,gy,z,W,H,gm,not inn,seed=5,who=L.get('who',''));ga=Sp(G(gx,gy+160*z,480*z,'red' if gm=='grin' else 'teal',.9),W,H)
    tb=Sp(''.join(f'<rect x="{W*q-150:.0f}" y="{30 if w else 230}" width="300" height="34" rx="10" fill="#fff" stroke="{OL}" stroke-width="5"/>' for q in(.28,.72)),W,H);dk=dim(W,H,.66 if off else .30);dd=dim(W,H,.5);bx=(int(dx),int(dy),int(dx+dw),int(fl))
    def draw(F,t,talk):
        put(F,bg);fz=off or (math.sin(t*8)+math.sin(t*21.3))>-1.5
        if g and not inn: b=F.copy();put(b,ga);g.draw(b,t,talk if say=='lady' else 0);F[bx[1]:bx[3],bx[0]:bx[2]]=b[bx[1]:bx[3],bx[0]:bx[2]]
        put(F,gs);put(F,dk)
        if g and inn: a=ease(t/.6) if sc.get('appear') else 1;put(F,ga,None,a);g.draw(F,t,talk if say=='lady' else 0,None,a)
        m.draw(F,t,talk if say=='hero' else 0);put(F,co);off or put(F,tb,None,1 if fz else .2)
        if not fz: put(F,dd)
    draw.push=.06;return draw
def s_desk(w,sc,dur):
    """เคาน์เตอร์หอพักตอนกลางวัน ป้าเจ้าของหอนั่งหลังโต๊ะ pa = สีหน้าป้า  say.who = hero|pa"""
    W,H=D(w);fl=760 if w else 1240;ty=800 if w else 1330;say=sc.get('say',{}).get('who');r=random.Random(7)
    o=f'<rect width="{W}" height="{H}" fill="#efdcb4"/>'+''.join(f'<rect x="{x}" width="44" height="{fl}" fill="#e6cf9f" opacity=".7"/>' for x in range(0,W,132))+f'<rect y="{fl*.66:.0f}" width="{W}" height="{H}" fill="#8fb3a1" stroke="{OL}" stroke-width="6"/><rect y="{fl*.66:.0f}" width="{W}" height="22" fill="#fbf4e0"/><rect y="{fl}" width="{W}" height="{H}" fill="#b9906a"/>'
    kx,ky,kw,kh=(1130,90,600,330) if w else (500,300,520,430);o+=R(kx,ky,kw,kh,'#8a5f3d',12,8)+R(kx+16,ky+16,kw-32,56,'#5a3d28',6,4)+f'<text x="{kx+kw/2}" y="{ky+58}" font-size="40" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#ffe9b8">กุญแจห้อง</text>'
    for a in range(3):
        for b in range(5):
            x,y=kx+60+b*(kw-120)/4,ky+110+a*(kh-150)/3;o+=f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#f3e3bd"/>'
            if r.random()<.75: o+=f'<circle cx="{x:.0f}" cy="{y+18:.0f}" r="12" fill="none" stroke="#e6c36a" stroke-width="6"/><path d="M{x:.0f} {y+30:.0f} v34 h12 m-12 -12 h10" fill="none" stroke="#e6c36a" stroke-width="7"/>'
    nx,ny,nw,nh=(150,110,420,330) if w else (70,330,330,400);o+=R(nx-18,ny-18,nw+36,nh+36,'#fbf4e0',8)+R(nx,ny,nw,nh,'#9bd4ee',0,5)+f'<circle cx="{nx+nw*.75:.0f}" cy="{ny+nh*.24:.0f}" r="42" fill="#fff3a8"/><path d="M{nx} {ny+nh*.8:.0f} q{nw*.25:.0f} -90 {nw*.5:.0f} -20 t{nw*.5:.0f} -10 V{ny+nh} H{nx}Z" fill="#6fae8a"/><path d="M{nx+nw/2:.0f} {ny} v{nh}" stroke="#fbf4e0" stroke-width="15"/>'
    ct=R(W*.42,ty,W,H,'#a26b3f',0,9)+R(W*.42-24,ty-26,W,46,'#d59a5e',10,8)+''.join(R(W*.46+i*(W*.2),ty+60,W*.17,H*.2,'#8a5632',8,5) for i in range(3))+R(W*.52,ty-70,190,44,'#eef2f4',6,6)+R(W*.52+14,ty-96,160,30,'#5aa9c8',5,5)+P_cup(W*.90,ty-26)
    s=.72 if w else .92;bg=Sp(o,W,H);co=Sp(ct,W,H);pm=HM.get(sc.get('pa'),sc.get('pa') or 'tired');pm=pm if pm in('shock','tired','smile','sad') else 'tired'
    pa=Who('man',W*(.70 if w else .73),ty-(520 if w else 560)*s-20,s,W,H,pm,who='pa',look=-1,seed=6);m=Who('man',W*(.25 if w else .25),(1160 if w else 1840)-1190*s,s,W,H,HM.get(sc.get('hero'),'tired'),True,look=1,seed=2);sh=dim(W,H,.10,'#2a1500')
    def draw(F,t,talk): put(F,bg);pa.draw(F,t,talk if say=='pa' else 0);put(F,co);m.draw(F,t,talk if say=='hero' else 0);put(F,sh)
    draw.push=.05
    if say=='pa': draw.focus=(W*(.66 if w else .62),ty-420*s)
    return draw
def P_cup(x,y): return f'<path d="M{x-34:.0f} {y-80:.0f} h68 l-8 80 h-52Z" fill="#e06a5c" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M{x-34:.0f} {y-80:.0f} h68" stroke="#fff" stroke-width="7"/>'
def s_panel(w,sc,dur):
    """โคลสอัพแผงปุ่มลิฟต์ act: three มีสามปุ่ม | four ปุ่มเลข 4 ค่อยๆ โผล่ขึ้นมาแล้วติดไฟเอง"""
    W,H=D(w);act=sc.get('act','four');off=sc.get('lights')is False;pw,ph=(620,960) if w else (640,1240);x0,y0=(W-pw)/2,(60 if w else 210);bh=ph/(4.6 if w else 4.9)
    o=f'<rect width="{W}" height="{H}" fill="#56707c"/>'+''.join(f'<rect x="{x}" width="8" height="{H}" fill="#48606c"/>' for x in range(30,W,150))+R(x0,y0,pw,ph,'#c7d0d4',34,10)+R(x0+26,y0+26,pw-52,ph-52,'#dfe6e8',22,5)+''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="13" fill="#8fa0a8" stroke="{OL}" stroke-width="4"/>' for x in(x0+52,x0+pw-52) for y in(y0+52,y0+ph-52))
    def bt(v,on): y=y0+bh*(4.5-v)+34;q=bh*.36;return f'<circle cx="{W/2}" cy="{y:.0f}" r="{q+20:.0f}" fill="#7f9098" stroke="{OL}" stroke-width="7"/><circle cx="{W/2}" cy="{y:.0f}" r="{q:.0f}" fill="{"#ff5a3c" if on else "#f6f9fa"}" stroke="{OL}" stroke-width="7"/><text x="{W/2}" y="{y+q*.42:.0f}" font-size="{q*1.25:.0f}" text-anchor="middle" font-family="Kanit" font-weight="700" fill="{"#fff" if on else "#1b2733"}">{v}</text>'
    bg=Sp(o+''.join(bt(v,False) for v in(1,2,3)),W,H);b4,b4on=Sp(bt(4,False),W,H),Sp(bt(4,True),W,H);yy=y0+bh*.5+34;gl=Sp(G(W/2,yy,430,'red',1),W,H);dk=dim(W,H,.50 if off else .24)
    def draw(F,t,talk):
        put(F,bg)
        if act=='four': u=ease((t-dur*.22)/(dur*.3));put(F,b4,None,u)
        put(F,dk)
        if act=='four':
            v=ease((t-dur*.48)/.25)*(.75+.25*math.sin(t*9));put(F,gl,None,v*.8);put(F,b4on,None,v)
    if act=='four': draw.focus=(W/2,yy+bh*.9)
    return draw
def s_note(w,sc,dur):
    """ของที่เจอในปล่องลิฟต์: กล่องเครื่องมือ หมวก และกระดาษลายมือ line1 line2 (ไม่ใส่ = เห็นแค่ของ)"""
    W,H=D(w);fl=640 if w else 1080;tx=[sc.get('line1'),sc.get('line2')];has=bool(tx[0]);hat=sc.get('act')=='hat'
    o=f'<rect width="{W}" height="{H}" fill="#1d2a32"/>'+''.join(f'<path d="M0 {y} H{W}" stroke="#141e25" stroke-width="7"/>' for y in range(70,fl,120))+''.join(f'<path d="M{x} 0 V{fl}" stroke="{c}" stroke-width="{q}"/>' for x,c,q in((W*.16,'#59686f',34),(W*.84,'#59686f',34),(W*.47,'#8a949a',13),(W*.53,'#8a949a',13)))+f'<rect y="{fl}" width="{W}" height="{H}" fill="#39474f" stroke="{OL}" stroke-width="8"/>'+''.join(f'<path d="M0 {y} H{W}" stroke="#2c383f" stroke-width="6"/>' for y in range(fl+70,H,90))
    cx,cy,k=(W*.30,fl+190,1.0) if w else (W*.36,fl+230,1.25);o+='' if hat else f'<ellipse cx="{cx:.0f}" cy="{cy+6:.0f}" rx="{270*k:.0f}" ry="34" fill="#000" opacity=".45"/><g transform="translate({cx:.0f},{cy:.0f}) scale({k})"><path d="M-90 -196 v-58 h180 v58" fill="none" stroke="{OL}" stroke-width="34"/><path d="M-90 -196 v-58 h180 v58" fill="none" stroke="#c9d2d6" stroke-width="18"/>'+R(-230,-196,460,196,'#c23b32',14,9)+R(-230,-196,460,58,'#e2574c',14,9)+R(-34,-164,68,60,'#e6c36a',6,6)+'</g>'
    if hat: o=f'<rect width="{W}" height="{H}" fill="#8fa7ae"/>'+''.join(f'<path d="M{x} 0 V{fl}" stroke="#71878f" stroke-width="7"/>' for x in range(90,W,180))+f'<path d="M0 {fl*.55:.0f} H{W}" stroke="#5d727a" stroke-width="24"/><rect y="{fl}" width="{W}" height="{H}" fill="#46545c" stroke="{OL}" stroke-width="8"/><ellipse cx="{W/2}" cy="{fl+290}" rx="390" ry="44" fill="#000" opacity=".4"/>'
    o+=people.helmet(*((W*.5,fl+250,1.5) if hat and w else (W*.5,fl+270,1.8) if hat else (W*.60,fl+190,.95) if w else (W*.76,fl+250,.9)),-7 if hat else 9)
    bg=Sp(o,W,H);gl=Sp(G(W/2,fl*.8,(900 if w else 1000),'warm',.55),W,H);dk=dim(W,H,.16);pp=None;px,py=(W*.5,H*.40) if w else (W*.5,H*.36);q=1 if w else 1.05
    if has:
        from cover import tw
        z=min([112]+[660/max(.1,tw(str(t),1)) for t in tx if t]);pp=Sp(f'<g transform="translate({px:.0f},{py:.0f}) scale({q})"><path d="M-400 -240 L396 -250 L404 226 L300 250 L-392 244Z" fill="#fbf3d6" stroke="{OL}" stroke-width="9" stroke-linejoin="round"/><path d="M404 226 L300 250 L316 176Z" fill="#dccf9f" stroke="{OL}" stroke-width="6"/>'+''.join(f'<path d="M-350 {y} H350" stroke="#a9c4d6" stroke-width="4"/>' for y in(-130,-50,30,110,190))+''.join(f'<text x="0" y="{y}" font-size="{z:.0f}" text-anchor="middle" font-family="Kanit" font-weight="700" fill="{c}">{t}</text>' for t,y,c in((tx[0],-40,'#1d2c4d'),(tx[1] or '',118,'#c22a22')))+'<path d="M-360 -200 q60 -20 90 20 q-20 50 -80 30Z" fill="#6b5230" opacity=".35"/></g>',W,H)
    def draw(F,t,talk):
        put(F,bg);put(F,gl,None,.85+.15*math.sin(t*5));put(F,dk)
        if pp: u=ease(t/.5);put(F,pp,T(px,py,0,(1-u)*500,(1-u)*14+.6*math.sin(t*1.3),.7+.3*u))
    draw.push=.06;return draw
# ---------------- ฉากหลังในอาคาร ใช้กับโคลสอัพ โทรศัพท์ และกระจก เมื่อเรื่องอยู่ในตึก
NEON=lambda t:1 if (math.sin(t*9)+math.sin(t*23.7))>-1.3 else .45
def inner(k,W,H):
    """ภาพหลังเบลอง่ายๆ ตามสถานที่"""
    v=''.join
    if k=='lift': return f'<rect width="{W}" height="{H}" fill="#5b7682"/>'+v(f'<rect x="{x}" width="9" height="{H}" fill="#4a636f"/>' for x in range(40,W,190))+R(W*.5-6,0,12,H,'#2f424c',0,0)+f'<rect x="{W*.15:.0f}" width="{W*.7:.0f}" height="40" fill="#f2fff8"/><rect y="{H*.72:.0f}" width="{W}" height="26" fill="#9db1ba" stroke="{OL}" stroke-width="6"/>'+R(W*.80,H*.30,W*.13,H*.24,'#c7d0d4',14,6)+v(f'<circle cx="{W*.865:.0f}" cy="{H*(.35+i*.07):.0f}" r="{W*.022:.0f}" fill="{"#ff5a3c" if i==0 else "#eef3f4"}" stroke="{OL}" stroke-width="4"/>' for i in range(3))
    if k=='hall': return f'<rect width="{W}" height="{H}" fill="#3d5e6c"/><path d="M0 0 L{W*.36:.0f} {H*.26:.0f} H{W*.64:.0f} L{W} 0Z" fill="#31485a"/><path d="M0 {H} L{W*.36:.0f} {H*.62:.0f} H{W*.64:.0f} L{W} {H}Z" fill="#3f4a50"/>'+R(W*.36,H*.26,W*.28,H*.36,'#16242f',0,5)+v(f'<path d="M{W*a:.0f} {H*b:.0f} L{W*c:.0f} {H*d:.0f} V{H*e:.0f} L{W*a:.0f} {H*f_:.0f}Z" fill="#7b5234" stroke="{OL}" stroke-width="6"/>' for a,b,c,d,e,f_ in((.04,.20,.17,.25,.80,.93),(.24,.28,.31,.30,.68,.73),(.96,.20,.83,.25,.80,.93),(.76,.28,.69,.30,.68,.73)))+f'<path d="M{W*.40:.0f} 20 H{W*.60:.0f} L{W*.56:.0f} 70 H{W*.44:.0f}Z" fill="#e9fff6"/>'
    if k=='store': return f'<rect width="{W}" height="{H}" fill="#cfdedb"/>'+v(R(x*W/7+8,H*(.10+q*.17),W/7-22,H*.13,c,10,5) for q in range(5) for x,c in enumerate(random.Random(q+3).sample(['#e0564e','#f2b33d','#4fae7a','#4a8fd0','#c77bc2','#eee6cf','#e58a3c'],7)))+v(f'<rect y="{H*(.235+q*.17):.0f}" width="{W}" height="14" fill="#8ba3a6"/>' for q in range(5))
    if k=='bath': return f'<rect width="{W}" height="{H}" fill="#9fb9bd"/>'+v(f'<path d="M0 {y} H{W}" stroke="#86a2a7" stroke-width="5"/>' for y in range(60,H,110))+v(f'<path d="M{x} 0 V{H}" stroke="#86a2a7" stroke-width="5"/>' for x in range(50,W,110))+R(W*.66,H*.12,W*.30,H*.9,'#5d8790',6,8)+f'<circle cx="{W*.70:.0f}" cy="{H*.55:.0f}" r="14" fill="#dfe7ea" stroke="{OL}" stroke-width="4"/>'
    if k=='hosp': return f'<rect width="{W}" height="{H}" fill="#a9c6c2"/><rect y="{H*.60:.0f}" width="{W}" height="{H}" fill="#7fa49f"/><rect y="{H*.585:.0f}" width="{W}" height="22" fill="#e9f3f0"/>'+R(W*.06,H*.16,W*.24,H*.9,'#dfe9e6',4,7)+R(W*.11,H*.22,W*.14,H*.14,'#3a5a63',4,5)+R(W*.72,H*.20,W*.20,H*.12,'#f5faf8',8,6)+f'<path d="M{W*.82:.0f} {H*.225:.0f} v{H*.07:.0f} M{W*.82-H*.035:.0f} {H*.26:.0f} h{H*.07:.0f}" stroke="#2f9a8a" stroke-width="18"/>'
    if k=='stair': return f'<rect width="{W}" height="{H}" fill="#6c7a80"/>'+v(f'<path d="M0 {H*.95-i*H*.075:.0f} H{W*(.62-i*.045):.0f} v{H*.075:.0f}" fill="none" stroke="#4b585e" stroke-width="12"/>' for i in range(11))+f'<path d="M{W*.66:.0f} {H*.9:.0f} L{W*.16:.0f} {H*.02:.0f}" stroke="#c23b2e" stroke-width="22"/>'+R(W*.72,H*.16,W*.18,H*.10,'#e9efe9',6,6)+f'<text x="{W*.81:.0f}" y="{H*.235:.0f}" font-size="{H*.06:.0f}" text-anchor="middle" font-family="Kanit" font-weight="800" fill="#c23b2e">4</text>'
    if k=='temple': return f'<rect width="{W}" height="{H}" fill="#3b2a26"/>'+v(R(x*W,0,W*.07,H,'#8c3a2c',0,7)+f'<path d="M{x*W:.0f} {H*.16:.0f} h{W*.07:.0f} M{x*W:.0f} {H*.19:.0f} h{W*.07:.0f}" stroke="#e6b84a" stroke-width="12"/>' for x in(.05,.88))+f'<path d="M{W*.24:.0f} {H*.62:.0f} V{H*.24:.0f} Q{W*.5:.0f} {H*.04:.0f} {W*.76:.0f} {H*.24:.0f} V{H*.62:.0f}Z" fill="#a8792c" stroke="{OL}" stroke-width="8"/>'+v(f'<path d="M{W*x:.0f} {H*.62:.0f} v-{H*.10:.0f}" stroke="#f3ead2" stroke-width="16"/><ellipse cx="{W*x:.0f}" cy="{H*.50:.0f}" rx="11" ry="24" fill="#ffd257"/>' for x in(.30,.38,.62,.70))
    nx=W*.10;return f'<rect width="{W}" height="{H}" fill="#38566a"/>'+v(f'<rect x="{x}" width="3" height="{H}" fill="#2f4a5c"/>' for x in range(0,W,96))+R(nx,H*.12,W*.28,H*.32,'#0d2a3c',0,10)+f'<circle cx="{nx+W*.19:.0f}" cy="{H*.20:.0f}" r="44" fill="#eef6dc"/><path d="M{nx+W*.14:.0f} {H*.12:.0f} v{H*.32:.0f}" stroke="#7a5a3e" stroke-width="14"/>'+R(W*.68,H*.10,W*.27,H*.95,'#8a5f3d',10,9)+f'<path d="M{W*.815:.0f} {H*.11:.0f} V{H}" stroke="{OL}" stroke-width="7"/>'
class Inn:
    """ฉากหลังในอาคารแทนป่า มี draw(F,t) เหมือน Forest"""
    def __init__(s,W,H,k):
        import cv2,motion as M
        b=M.raster(inner(k,W,H),W,H)[...,:3];s.b=cv2.GaussianBlur(b.copy(),(0,0),7);s.d=dim(W,H,.42 if k!='temple' else .30);s.g=Sp(G(W/2,0,W*.8,'warm' if k in('room','temple') else 'teal',.45),W,H);s.k=k
    def draw(s,F,t): F[:]=s.b;put(F,s.d);put(F,s.g,None,NEON(t) if s.k!='temple' else .8+.2*math.sin(t*7))
INN={'g_lift':'lift','g_panel':'lift','g_hall':'hall','g_room':'room','g_store':'store','g_desk':'hall','g_bath':'bath','g_hosp':'hosp','g_stair':'stair','g_temple':'temple'}
OUT=('drive','pass','pov','cabin','shrine','talk')
def where(L):
    """ฉากโคลสอัพ โทร กระจก ไม่ได้บอกสถานที่ ให้ดูฉากใกล้สุดก่อนหน้า (ไม่มีค่อยดูถัดไป) อยู่ในตึกก็ใช้ฉากหลังในตึก"""
    o=[]
    for i,s in enumerate(L):
        if s.get('shot') in('close','call','mirror') and 'in' not in s:
            n=next((x.get('shot') for x in [*L[:i][::-1],*L[i+1:]] if x.get('shot') in INN or x.get('shot') in OUT),None)
            if n in INN: s={**s,'in':INN[n]}
        o.append(s)
    return o
def s_glass(w,sc,dur):
    """กระจกติดผนังในตึก (ลิฟต์ ห้องน้ำ ห้องพัก): เจ๋งยืนหน้ากระจก เงาผีอยู่ข้างหลัง"""
    import numpy as np
    W,H=D(w);L,gm=lad(sc);say=sc.get('say',{}).get('who');mw,mh=(1240,860) if w else (920,1330);x,y=int((W-mw)/2),(80 if w else 190);bg=Inn(W,H,sc.get('in','lift'));ins=Inn(mw,mh,sc.get('in','lift'));b=np.zeros((mh,mw,3),np.uint8)
    fr=Sp(R(x-30,y-30,mw+60,mh+60,'#8d9aa1',16,9)+R(x-12,y-12,mw+24,mh+24,'#39464e',8,5),W,H);gl=Sp(f'<path d="M60 {mh} L{mw*.34:.0f} 0 H{mw*.44:.0f} L{60+mw*.12:.0f} {mh}Z M{mw*.70:.0f} {mh} L{mw*.98:.0f} 0 h34 L{mw*.74:.0f} {mh}Z" fill="#fff" opacity=".10"/>',mw,mh)
    s=.92 if w else 1.10;hx,hy=(mw*.30,mh*.52) if L else (mw*.5,mh*.42);h=Who('man',hx,hy,s,mw,mh+900,HM.get(sc.get('hero'),'shock' if L else 'tired'),look=1 if L else 0,seed=2);g=None
    if L: z=1.02 if w else 1.20;g=Who('ghost',mw*.70,mh*.40,z,mw,mh+900,gm,seed=5,who=L.get('who',''),sway=1.1);ga=Sp(G(mw*.70,mh*.42,mh*.60,'red' if gm=='grin' else 'teal',.85),mw,mh)
    rise='stinger' in str(sc.get('sfx'));sh=dim(W,H,.12)
    def draw(F,t,talk):
        bg.draw(F,t);put(F,fr);ins.draw(b,t)
        if g: u=1-(1-min(1,t/.35))**3 if rise else ease(t/(dur*.35));put(b,ga,None,u);g.draw(b,t,talk if say=='lady' else 0,T(0,0,0,(1-u)*(mh*.6 if rise else 0)),1. if rise else u)
        h.draw(b,t,talk if say=='hero' else 0);put(b,gl,T(0,0,26*math.sin(t*.7)));F[y:y+mh,x:x+mw]=b;put(F,sh)
    draw.push=.08;draw.shake=rise and bool(g);return draw
# ---------------- สถานที่เพิ่ม: บันไดหนีไฟ ห้องน้ำรวม โรงพยาบาล ศาลาวัด
def stage(w,sc,dur,bg,mp,far,near,fg='',light=None,dark=.24,look=1):
    """โครงกลาง: mp/far/near = (x,y หน้า,สเกล,เต็มตัว)"""
    W,H=D(w);L,gm=lad(sc);off=sc.get('lights')is False;say=sc.get('say',{}).get('who');B=Sp(bg,W,H);fgs=Sp(fg,W,H) if fg else None;dk=dim(W,H,.62 if off else dark);li=Sp(light,W,H) if light else None
    m=Who('man',mp[0],mp[1],mp[2],W,H,HM.get(sc.get('hero'),'shock' if L else 'tired'),mp[3],look=look,seed=2) if mp else None;g=None
    if L: q=near if L.get('near') else far;g=Who('ghost',q[0],q[1],q[2],W,H,gm,q[3],seed=5,who=L.get('who',''));ga=Sp(G(q[0],q[1]+330*q[2],620*q[2]+90,'red' if gm=='grin' else 'teal',.9),W,H)
    def draw(F,t,talk):
        put(F,B);n=NEON(t)
        if li and not off: put(F,li,None,n)
        if g: u=ease((t-dur*.25)/.7);put(F,ga,None,u);g.draw(F,t,talk if say=='lady' else 0,None,u)
        if m: m.draw(F,t,talk if say=='hero' else 0)
        if fgs: put(F,fgs)
        put(F,dk)
    draw.push=.07;return draw
def s_stair(w,sc,dur):
    """บันไดหนีไฟ act: up = มองขึ้น  down = มองลงไปในความมืด"""
    W,H=D(w);dn=sc.get('act')=='down';n=9;fl=H*(.80 if w else .78);o=f'<rect width="{W}" height="{H}" fill="#6f7f86"/>'+''.join(f'<path d="M0 {y} H{W}" stroke="#647379" stroke-width="5"/>' for y in range(70,H,140));x0,x1=(W*.44,W*1.02) if w else (W*.34,W*1.05);sh=(fl-H*.20)/n
    for i in range(n):
        y=fl-sh*(i+1);a=x0+(x1-x0)*i/n;o+=f'<path d="M{a:.0f} {y+sh:.0f} V{y:.0f} H{W+20}" fill="none" stroke="{OL}" stroke-width="6"/><rect x="{a:.0f}" y="{y:.0f}" width="{W}" height="{sh:.0f}" fill="{"#56646a" if i%2 else "#5e6d73"}"/><rect x="{a:.0f}" y="{y:.0f}" width="{W}" height="13" fill="#93a3a9"/>'
    o+=f'<rect y="{fl:.0f}" width="{W}" height="{H}" fill="#48555b" stroke="{OL}" stroke-width="7"/>'+R(W*(.07 if w else .06),H*.16,W*(.12 if w else .22),H*(.14 if w else .09),'#e9efe9',8,7)+f'<text x="{W*(.13 if w else .17):.0f}" y="{H*(.262 if w else .222):.0f}" font-size="{H*(.088 if w else .046):.0f}" text-anchor="middle" font-family="Kanit" font-weight="800" fill="#c23b2e">{"ชั้น 4" if not dn else "ชั้น 1"}</text>'
    rail=f'<path d="M{x0-30:.0f} {fl-sh*2.4:.0f} L{x1:.0f} {H*.20-sh*2.3:.0f}" stroke="{OL}" stroke-width="40" stroke-linecap="round"/><path d="M{x0-30:.0f} {fl-sh*2.4:.0f} L{x1:.0f} {H*.20-sh*2.3:.0f}" stroke="#c23b2e" stroke-width="27" stroke-linecap="round"/>'+''.join(f'<path d="M{x0+(x1-x0)*i/n-14:.0f} {fl-sh*(i+2.5):.0f} V{fl-sh*i:.0f}" stroke="#9c3026" stroke-width="13"/>' for i in range(n))
    if dn: o+=f'<defs><linearGradient id="dn" x1="0" y1="0" x2="1" y2="0"><stop offset=".25" stop-color="#02060a" stop-opacity="0"/><stop offset=".8" stop-color="#02060a" stop-opacity=".96"/></linearGradient></defs><rect width="{W}" height="{H}" fill="url(#dn)"/>'
    s=.62 if w else .92;fy=H*(.98 if w else .955);gs=.50 if w else .70;return stage(w,sc,dur,o+rail,(W*.24,fy-1190*s,s,True),((x0+(x1-x0)*.40,fl-sh*3.6-1180*gs*.72,gs*.72,True) if w else (x0+(x1-x0)*.62,fl-sh*5.6-1180*gs*.72,gs*.72,True)),(W*.70,fy-60-1190*(s*.95),s*.95,True),'',R(W*.30,H*.02,W*.26,26,'#f2fff8',6,5)+G(W*.42,0,W*.6,'teal',.55),.30)
def s_bath(w,sc,dur):
    """ห้องน้ำรวมของหอ act: sink = อ่างล้างหน้า  stall = ประตูห้องส้วมแง้มเอง"""
    W,H=D(w);fl=H*(.76 if w else .72);tl=lambda c1,c2,y0,y1,q:f'<rect y="{y0:.0f}" width="{W}" height="{y1-y0:.0f}" fill="{c1}"/>'+''.join(f'<path d="M0 {y:.0f} H{W}" stroke="{c2}" stroke-width="4"/>' for y in range(int(y0),int(y1),q))+''.join(f'<path d="M{x} {y0:.0f} V{y1:.0f}" stroke="{c2}" stroke-width="4"/>' for x in range(0,W,q))
    o=tl('#b9cdd0','#9db5b9',0,fl,84)+f'<rect y="{fl:.0f}" width="{W}" height="{H}" fill="#6f868b" stroke="{OL}" stroke-width="7"/>'+''.join(f'<path d="M{x} {fl:.0f} L{W/2+(x-W/2)*2:.0f} {H}" stroke="#62777c" stroke-width="5"/>' for x in range(0,W+1,110));dw=W*(.15 if w else .25);X=[W*(.46 if w else .42)+i*dw*1.12 for i in range(3 if w else 2)];y=H*.17;dh=fl-y-20
    for i,x in enumerate(X):
        op=sc.get('act')=='stall' and i==1;o+=R(x-12,y-22,dw+24,dh+42,'#8aa3a8',4,7)+R(x,y,dw,dh,'#0a1218' if op else '#4f7f8a',3,6)
        o+=f'<path d="M{x:.0f} {y:.0f} L{x+dw*.34:.0f} {y+30:.0f} V{y+dh+24:.0f} L{x:.0f} {y+dh:.0f}Z" fill="#4f7f8a" stroke="{OL}" stroke-width="6"/>' if op else f'<circle cx="{x+dw*.84:.0f}" cy="{y+dh*.52:.0f}" r="13" fill="#dfe7ea" stroke="{OL}" stroke-width="4"/>'+R(x+dw*.18,y+dh*.07,dw*.64,dh*.30,'#45717b',3,4)
    ix,iy,iw=(W*.05,fl-H*.16,W*.30) if w else (W*.02,fl-H*.10,W*.34);o+=R(ix+10,H*.14,iw-20,H*(.36 if w else .30),'#dff0f2',8,9)+f'<path d="M{ix+40:.0f} {H*.40:.0f} L{ix+iw*.5:.0f} {H*.16:.0f} h40 L{ix+90:.0f} {H*.40:.0f}Z" fill="#fff" opacity=".5"/>'+R(ix,iy,iw,46,'#f3f6f4',14,7)+f'<path d="M{ix+iw*.2:.0f} {iy+46:.0f} q{iw*.30:.0f} 120 {iw*.6:.0f} 0Z" fill="#e3e9e8" stroke="{OL}" stroke-width="7"/><path d="M{ix+iw*.5:.0f} {iy:.0f} v-46 q0 -26 40 -22 v20" fill="none" stroke="#7c8d94" stroke-width="16"/>'
    s=.60 if w else .88;fy=H*(.985 if w else .965);zx=X[1]+dw*.60;gs=(dh/1190)*.90;return stage(w,sc,dur,o,(W*.28,fy-1190*s,s,True),(zx if sc.get('act')=='stall' else X[-1]+dw*.4,fl-10-1190*gs*.92,gs*.92,True),(W*.68,fy-40-1190*s*.96,s*.96,True),'',R(W*.34,0,W*.32,28,'#f2fff8',6,5)+G(W*.5,0,W*.6,'teal',.55),.24)
def s_hosp(w,sc,dur):
    """ทางเดินโรงพยาบาลกลางดึก act: walk = ทางเดินยาว  bed = เตียงเข็นมีผ้าขาวคลุม"""
    W,H=D(w);vx,vy=W*.5,H*.40;k=.20;P=lambda x,y,q:(vx+(x-vx)*q,vy+(y-vy)*q);pg=lambda L,f,s=6:'<polygon points="'+' '.join(f'{a:.0f},{b:.0f}' for a,b in L)+f'" fill="{f}" stroke="{OL}" stroke-width="{s}"/>'
    o=pg([(0,0),(W,0),P(W,0,k),P(0,0,k)],'#7d9a98')+pg([(0,H),(W,H),P(W,H,k),P(0,H,k)],'#8fa9a5')+pg([(0,0),P(0,0,k),P(0,H,k),(0,H)],'#b9d2cd')+pg([(W,0),P(W,0,k),P(W,H,k),(W,H)],'#a8c4bf')+pg([P(0,0,k),P(W,0,k),P(W,H,k),P(0,H,k)],'#14262c')
    for sd in(0,W):
        o+=pg([(sd,H*.66),P(sd,H*.66,k),P(sd,H*.69,k),(sd,H*.69)],'#e6f2ee',3)
        for a,b in((.86,.66),(.52,.40),(.32,.26)): o+=pg([P(sd,H*.20,a),P(sd,H*.20,b),P(sd,H,b),P(sd,H,a)],'#e3ece9',5)+pg([P(sd,H*.28,a*.965),P(sd,H*.28,b*1.05),P(sd,H*.46,b*1.05),P(sd,H*.46,a*.965)],'#2f4c55',4)
    sg=P(W*.5,H*.06,.62);o+=R(sg[0]-W*.15,sg[1]-30,W*.30,70,'#1f7f72',10,6)+f'<text x="{sg[0]:.0f}" y="{sg[1]+20:.0f}" font-size="46" text-anchor="middle" font-family="Kanit" font-weight="700" fill="#effaf6">หอผู้ป่วยใน</text>'
    lt=''.join(pg([P(W*.40,0,a),P(W*.60,0,a),P(W*.60,0,a*.84),P(W*.40,0,a*.84)],'#f4fffb',4) for a in(.86,.36))+G(vx,vy*.4,W*.6,'teal',.5);fg=''
    if sc.get('act')=='bed':
        x,y,q=(W*.52,H*.62,1.0) if w else (W*.34,H*.66,1.05);fg=f'<g transform="translate({x:.0f},{y:.0f}) scale({q})"><path d="M30 150 V290 M640 150 V290 M30 220 H640" stroke="#7b8b92" stroke-width="18"/><circle cx="30" cy="306" r="30" fill="#2b343a" stroke="{OL}" stroke-width="6"/><circle cx="640" cy="306" r="30" fill="#2b343a" stroke="{OL}" stroke-width="6"/><rect y="90" width="680" height="64" rx="16" fill="#c9d6d8" stroke="{OL}" stroke-width="8"/><path d="M6 100 Q10 40 90 30 Q150 -6 210 34 Q330 20 460 40 Q560 34 600 60 Q676 66 676 110 L690 200 Q650 180 620 206 Q560 176 500 208 Q430 176 370 206 Q300 178 240 206 Q170 176 110 206 Q60 180 -10 200Z" fill="#eef4f5" stroke="{OL}" stroke-width="8"/><path d="M210 40 Q190 90 226 140 M460 46 Q436 96 470 150 M330 40 Q344 90 326 150" fill="none" stroke="#c3d0d4" stroke-width="8"/></g>'
    s=.60 if w else .86;fy=H*(.985 if w else .96);return stage(w,sc,dur,o,(W*(.24 if w else .25),fy-1190*s,s,True),(vx+W*.01,vy+H*.155-1190*(.15 if w else .22),.15 if w else .22,True) if sc.get('act')!='bed' else (W*.72,H*.90-1190*s*.86,s*.86,True),(W*.70,fy-40-1190*s*.96,s*.96,True),fg if fg else '',lt,.26)
def s_temple(w,sc,dur):
    """ศาลาวัดตอนกลางคืน act: pray = โต๊ะหมู่กับเทียน  empty = ศาลามืด เก้าอี้ว่างเรียงแถว"""
    W,H=D(w);fl=H*(.74 if w else .70);o=f'<rect width="{W}" height="{H}" fill="#2c3f48"/><rect y="0" width="{W}" height="{H*.10:.0f}" fill="#7d3326" stroke="{OL}" stroke-width="7"/>'+''.join(f'<path d="M{x} {H*.10:.0f} l44 62 l44 -62Z" fill="#e6b84a" stroke="{OL}" stroke-width="5"/>' for x in range(0,W,88))+f'<path d="M0 {fl*.72:.0f} q{W*.2:.0f} -90 {W*.42:.0f} -20 t{W*.58:.0f} -10 V{fl:.0f} H0Z" fill="#14262b"/><rect y="{fl:.0f}" width="{W}" height="{H}" fill="#8a4a34" stroke="{OL}" stroke-width="7"/>'+''.join(f'<path d="M{x} {fl:.0f} L{W/2+(x-W/2)*2:.0f} {H}" stroke="#753d2a" stroke-width="5"/>' for x in range(0,W+1,120))
    for x in((.02,.34,.64,.94) if w else (.01,.90)): pw=W*(.045 if w else .09);o+=R(x*W,H*.09,pw,fl-H*.09,'#a03c2b',0,8)+R(x*W-8,H*.15,pw+16,26,'#e6b84a',4,5)+R(x*W-10,fl-46,pw+20,46,'#e9dcc0',4,6)
    lt=G(W*.5,H*.34,W*.5,'warm',.6);fg=''
    if sc.get('act')!='empty':
        cx=W*(.50 if w else .58);z=1 if w else 1.12;o+=f'<g transform="translate({cx:.0f},{fl:.0f}) scale({z})">'+''.join(R(a,-b,c,b,'#b98a2f' if i%2 else '#8f2f26',6,7) for i,(a,b,c) in enumerate(((-250,110,500),(-170,220,340),(-90,330,180))))+f'<path d="M-70 -330 Q-76 -420 0 -430 Q76 -420 70 -330Z" fill="#e6b84a" stroke="{OL}" stroke-width="7"/><path d="M-34 -424 Q-44 -500 0 -512 Q44 -500 34 -424Z" fill="#e6b84a" stroke="{OL}" stroke-width="6"/><path d="M0 -512 l-13 -40 L0 -596 l13 44Z" fill="#f2cf5b" stroke="{OL}" stroke-width="5"/>'+''.join(f'<path d="M{a} -{b} v-64" stroke="#f6eed8" stroke-width="17"/><ellipse cx="{a}" cy="-{b+84}" rx="10" ry="22" fill="#ffd257"/>' for a,b in((-215,110),(215,110),(-135,220),(135,220)))+''.join(f'<path d="M{a} -{b} q-26 -40 -8 -76 q30 30 8 76 M{a} -{b} q30 -30 34 -62 q-34 10 -34 62" fill="#3f8f5a" stroke="{OL}" stroke-width="4"/><circle cx="{a}" cy="-{b+82}" r="21" fill="#f6eefa" stroke="{OL}" stroke-width="4"/><circle cx="{a+30}" cy="-{b+62}" r="18" fill="#f3b6cf" stroke="{OL}" stroke-width="4"/>' for a,b in((-180,110),(176,110)))+'</g>'
    else:
        n=(5,3) if w else (3,3)
        for r_ in range(n[1]):
            for c in range(n[0]):
                q=.62+.22*r_;x=W*(.36 if w else .30)+(c-.0)*(W*.13 if w else W*.25)*(.8+.2*r_)-r_*W*.03;y=fl+34+r_*H*.065;o+=f'<g transform="translate({x:.0f},{y:.0f}) scale({q*(1 if w else 1.1):.2f})"><path d="M0 0 V-150 Q0 -176 24 -176 H110 Q134 -176 134 -150 V0" fill="#d8dfe2" stroke="{OL}" stroke-width="7"/><path d="M-8 0 H142 L154 44 H-20Z" fill="#c4ced2" stroke="{OL}" stroke-width="7"/><path d="M-12 44 V118 M146 44 V118" stroke="#9fabb0" stroke-width="13"/></g>'
        lt=G(W*.5,H*.1,W*.5,'teal',.4)
    s=.60 if w else .86;fy=H*(.985 if w else .965);return stage(w,sc,dur,o,(W*(.20 if w else .24),fy-1190*s,s,True),(W*(.80 if w else .76),fl+30-1190*(.46 if w else .60),.46 if w else .60,True),(W*.72,fy-40-1190*s*.96,s*.96,True),fg,lt,.34)
SHOTS={'g_room':s_room,'g_hall':s_hall,'g_lift':s_lift,'g_store':s_store,'g_desk':s_desk,'g_panel':s_panel,'g_note':s_note,'g_glass':s_glass,'g_stair':s_stair,'g_bath':s_bath,'g_hosp':s_hosp,'g_temple':s_temple}
