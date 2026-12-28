"""ช่องห้องเล็กเป๊ะ: ฉากการ์ตูนเปิดเรื่อง (shot='r_room') เจ๋งในห้องเช่าเล็กๆ ตอนกลางวัน
act: floor ของวางเต็มพื้น | box กล่องพัสดุ | cloth เสื้อผ้าล้นตู้ | desk โต๊ะกับสายไฟ | kitchen มุมครัวกับขวด | bed ใต้เตียง
state: mess ของหล่นลงมากองทีละชิ้น | tidy ห้องเรียบร้อย (ภาพประกอบ ไม่ใช่ผลจากสินค้า)  hero: tired shock smile  card/cta = ป้าย"""
import math,random
import motion as M
from motion import Sp,put,T,ease,D,Who,OL,TAU
def R(x,y,w,h,f,r=0,s=6): return f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" fill="{f}" stroke="{OL}" stroke-width="{s}" stroke-linejoin="round"/>'
def P(d,f,s=6): return f'<path d="{d}" fill="{f}" stroke="{OL}" stroke-width="{s}" stroke-linejoin="round" stroke-linecap="round"/>'
# ของแต่ละชิ้น วาดในกรอบ (0,0)-(w,h) คืน (svg,w,h)
def parcel(w=170,h=130,c='#d99a55'): return R(4,4,w,h,c,6)+f'<rect x="{w*.42:.0f}" y="7" width="{w*.16:.0f}" height="{h-6}" fill="#f0c78d"/>'+R(w*.08,h*.55,w*.26,h*.28,'#fff',3,3),w+8,h+8
def shirt(c): return P('M40 18 L80 6 Q105 26 130 6 L170 18 L204 70 L170 92 L158 76 V176 H52 V76 L40 92 L6 70Z',c)+'<path d="M80 6 Q105 40 130 6" fill="none" stroke="%s" stroke-width="5"/>'%OL,210,184
def heap(c,c2): return P('M6 96 Q20 34 78 44 Q104 2 150 34 Q214 24 226 96Z',c)+P('M60 96 Q86 58 128 74 Q160 60 176 96Z',c2,5)+'<path d="M40 74 q22 -16 44 -8 M150 58 q26 -4 40 14" fill="none" stroke="%s" stroke-width="5" stroke-linecap="round"/>'%OL,232,102
def bag(c): return P('M22 62 Q20 14 62 12 Q104 14 102 62',"none",9)+P('M8 60 H116 L126 170 Q62 184 -2 170Z'.replace('-2','4'),c)+R(36,92,52,38,'#fff',8,4),132,184
def book(c,c2='#fff7e2'): return P('M4 26 L150 8 L160 40 L14 60Z',c)+P('M14 60 L160 40 L160 52 L14 72Z',c2,4),166,78
def bottle(c,cap='#e0564e'): return R(22,4,26,22,cap,5,5)+P('M18 26 H52 V44 Q68 54 68 74 V160 Q68 170 58 170 H12 Q2 170 2 160 V74 Q2 54 18 44Z',c)+R(8,86,54,42,'#fff',4,4),72,176
def shoe(c): return P('M6 60 V20 Q30 12 44 30 Q74 52 112 52 Q132 54 132 78 H6Z',c)+f'<path d="M6 70 H132" stroke="#fff" stroke-width="9"/><path d="M44 32 l14 -8 M58 42 l13 -9" stroke="#fff" stroke-width="5"/>',138,84
def cable(c='#2b3440'): return f'<path d="M8 60 q30 -60 70 -20 t70 0 t66 -14 q30 30 -20 46 t-80 -8 t-70 20" fill="none" stroke="{c}" stroke-width="11" stroke-linecap="round"/><path d="M8 60 q30 -60 70 -20 t70 0 t66 -14" fill="none" stroke="#fff" stroke-width="2" opacity=".4"/>'+R(196,8,34,30,'#eef2f4',6,5),238,96
def strip(): return R(4,8,230,54,'#f4f6f7',14)+''.join(R(24+i*50,20,30,30,'#2b3440',6,3) for i in range(4)),240,70
def pot(c): return R(30,26,130,92,c,16)+R(4,44,30,18,'#39434b',8,5)+R(158,44,30,18,'#39434b',8,5)+P('M24 26 Q95 -8 166 26Z','#c9d2d6'),192,124
def cup(c): return P('M8 8 H92 L82 104 H18Z',c)+f'<path d="M92 30 q34 4 20 38 q-8 12 -26 8" fill="none" stroke="{OL}" stroke-width="8"/>',122,110
def tub(c='#f7f3ea'): return R(8,34,190,104,c,14)+R(0+4,14,198,28,'#e6ddca',10)+R(78,70,50,20,'#e6ddca',8,4),208,144
C=['#f0a53a','#5aa9c8','#e06a5c','#7dbb7a','#b58bd0','#f2d24b']
def pile(act,w):
    """รายการของ: (ชิ้น, x, y ของจุดวางล่างกลาง, เอียง, ขนาด, ลำดับหลัง=0/หน้า=1)"""
    if act=='box': L=[(parcel(230,170),300,1190,-3,1.1,0),(parcel(190,140,'#cf8c48'),300,1004,4,1.1,0),(parcel(150,110),302,850,-8,1,0),(parcel(250,180,'#cf8c48'),800,1190,2,1.05,0),(parcel(170,130),810,1000,-6,1.05,0),(parcel(180,130,'#e2a765'),176,1300,8,1,1),(parcel(200,150),905,1320,-7,1.1,1),(bag('#5aa9c8'),690,1330,5,.9,1)]
    elif act=='cloth': L=[(heap(C[1],C[5]),250,1190,0,1.35,0),(heap(C[2],C[4]),810,1190,0,1.3,0),(shirt(C[3]),300,1080,-14,1.05,0),(shirt(C[0]),790,1090,16,1.05,0),(heap(C[4],'#fff7e2'),190,1310,0,1.15,1),(heap(C[0],C[1]),880,1330,0,1.25,1),(shirt(C[2]),690,1340,60,.8,1)]
    elif act=='desk': L=[(cable(),250,1190,0,1.2,0),(strip(),250,1240,-4,1.1,0),(book(C[2]),800,1190,4,1.2,0),(book(C[1]),795,1130,-5,1.2,0),(book(C[5]),800,1068,6,1.15,0),(cup(C[3]),240,1090,0,1,0),(cable('#e06a5c'),850,1330,6,1.25,1),(cable('#4a8fd0'),190,1340,-8,1.2,1),(cup(C[0]),690,1330,10,.9,1)]
    elif act=='shoe': L=[(shoe(C[2]),190,1190,-6,1.5,0),(shoe(C[1]),330,1190,5,1.35,0),(shoe(C[3]),250,1100,12,1.4,0),(shoe(C[5]),770,1190,4,1.45,0),(shoe(C[0]),930,1190,-5,1.5,0),(shoe(C[4]),850,1100,-14,1.4,0),(shoe(C[1]),160,1335,10,1.7,1),(shoe(C[0]),370,1370,-8,1.7,1),(shoe(C[2]),700,1370,6,1.75,1),(shoe(C[3]),930,1330,-12,1.7,1)]
    elif act=='kitchen': L=[(pot(C[1]),280,1190,0,1.35,0),(pot(C[2]),285,1040,3,1.2,0),(bottle('#7dbb7a'),760,1190,0,1.15,0),(bottle('#f2d24b','#4a8fd0'),850,1190,-4,1.25,0),(bottle('#5aa9c8'),935,1190,5,1.1,0),(cup(C[4]),165,1300,-8,1.15,1),(pot(C[0]),880,1335,-5,1.2,1),(bottle('#e06a5c','#fff'),680,1330,72,.95,1)]
    elif act=='bed': L=[(tub('#e9f1f5'),260,1190,0,1.2,0),(heap(C[0],C[1]),255,1060,0,1.1,0),(shoe(C[2]),800,1190,0,1.3,0),(bag(C[3]),900,1180,4,1.05,0),(book(C[4]),180,1300,-6,1.2,1),(shoe(C[5]),700,1330,-10,1.15,1),(parcel(190,140),890,1335,5,1.1,1)]
    else: L=[(bag(C[1]),230,1190,-4,1.3,0),(heap(C[2],C[5]),400,1190,0,1.05,0),(parcel(200,150),850,1190,3,1.15,0),(bag(C[0]),840,1030,8,.95,0),(shoe(C[3]),170,1310,-8,1.15,1),(book(C[4]),700,1330,5,1.2,1),(bottle(C[1]),905,1330,68,1,1),(cup(C[5]),320,1330,14,.9,1)]
    if w: L=[(a,(x-540)*1.42+960 ,y*.615+(150 if y<1250 else 128),r,s*.82,z) for a,x,y,r,s,z in L]
    else: L=[(a,x,y+20,r,s,z) for a,x,y,r,s,z in L]
    return L
def star(z): return f'<path d="M{z} 0 Q{z*1.12} {z*.88} {2*z} {z} Q{z*1.12} {z*1.12} {z} {2*z} Q{z*.88} {z*1.12} 0 {z} Q{z*.88} {z*.88} {z} 0Z" fill="#fff" stroke="#ffd23c" stroke-width="5"/>'
def room(W,H,w,fl,act,tidy):
    wall,wd='#d3e8df','#c2dcd1';o=f'<rect width="{W}" height="{H}" fill="{wall}"/>'+''.join(f'<rect x="{x}" width="36" height="{fl}" fill="{wd}" opacity=".55"/>' for x in range(0,W,144))
    o+=f'<rect y="{fl}" width="{W}" height="{H}" fill="#e0bd8c"/>'+''.join(f'<path d="M0 {y} H{W}" stroke="#c79f6b" stroke-width="5"/>' for y in range(fl+58,H,84))+R(-10,fl-30,W+20,30,'#fbf6ea',0,6)
    k=.72 if w else 1;nx,ny,nw,nh=(W*.40,110,380,300) if w else (330,330,420,400)                 # หน้าต่าง
    o+=R(nx-20,ny-20,nw+40,nh+40,'#fbf6ea',8)+R(nx,ny,nw,nh,'#9bd4ee',0,5)+f'<circle cx="{nx+nw*.76:.0f}" cy="{ny+nh*.25:.0f}" r="{44*k:.0f}" fill="#fff3a8"/><ellipse cx="{nx+nw*.3:.0f}" cy="{ny+nh*.36:.0f}" rx="{70*k:.0f}" ry="{24*k:.0f}" fill="#fff"/><path d="M{nx} {ny+nh*.78:.0f} l{nw*.2:.0f} -60 l{nw*.18:.0f} 46 l{nw*.24:.0f} -84 l{nw*.38:.0f} 90 V{ny+nh} H{nx}Z" fill="#7fb9a0"/>'+f'<path d="M{nx+nw/2:.0f} {ny} V{ny+nh}" stroke="#fbf6ea" stroke-width="16"/>'
    # ตู้เสื้อผ้าซ้าย ชั้นวางขวา
    cw,ch=(300,560) if w else (270,720);cx=70 if w else 14;cy=fl-ch;op=act=='cloth' and not tidy
    o+=R(cx,cy,cw,ch,'#b9824f',8,8)
    if op: o+=R(cx+16,cy+18,cw-32,ch-60,'#5a3d28',4)+f'<path d="M{cx+22} {cy+70} H{cx+cw-22}" stroke="#dfe6ea" stroke-width="10"/>'+''.join(P(f'M{cx+30+i*(cw-70)/5:.0f} {cy+80} q18 -24 38 0 l10 {150+i%2*46} h-58Z',C[i%6],5) for i in range(5))+P(f'M{cx+cw-16} {cy+18} l70 26 v{ch-120} l-70 36Z','#cd9862',7)
    else: o+=R(cx+16,cy+18,(cw-40)/2,ch-60,'#cd9862',4)+R(cx+24+(cw-40)/2,cy+18,(cw-40)/2,ch-60,'#cd9862',4)+f'<circle cx="{cx+cw/2-14:.0f}" cy="{cy+ch*.5:.0f}" r="8" fill="#5a3d28"/><circle cx="{cx+cw/2+18:.0f}" cy="{cy+ch*.5:.0f}" r="8" fill="#5a3d28"/>'
    sw=300 if w else 250;sx=W-sw-(80 if w else 18);r=random.Random(4)
    for j,y in enumerate((230,400) if w else (430,640,850)):
        x=sx+12
        if tidy:
            for i in range(3): o+=R(x+i*(sw-24)/3,y-74,(sw-24)/3-10,74,'#fbf6ea' if (i+j)%2 else '#e8d9bb',8,5)+R(x+i*(sw-24)/3+16,y-48,(sw-24)/3-42,14,'#c9b58d',6,3)
        else:
            while x<sx+sw-40: q=r.randint(20,44);h=r.randint(50,112);a=r.choice((-9,0,0,7,12));o+=f'<g transform="rotate({a} {x+q/2} {y})">'+R(x,y-h,q,h,r.choice(C),3,5)+'</g>';x+=q+6
        o+=R(sx,y,sw,22,'#b9824f',4)
    if tidy:                                                                                   # เตียงเรียบ พรม ต้นไม้
        o+=R(sx-60 if w else 600,fl-150,W,130,'#fdfbf4',26)+R(sx-80 if w else 580,fl-70,W,130,'#6fb6a4',14)+R(sx-80 if w else 580,fl+40,W,60,'#b9824f',6)
        o+=f'<ellipse cx="{W*.42:.0f}" cy="{fl+(150 if w else 250)}" rx="{W*.30:.0f}" ry="{46 if w else 74}" fill="#f7ead0" stroke="{OL}" stroke-width="6"/>'
        px=(cx+cw+70) if w else 330;o+=P(f'M{px} {fl-90} q-70 -90 -30 -150 q40 40 34 130 q10 -120 70 -140 q14 90 -40 160Z','#5fae78')+P(f'M{px-44} {fl-92} h100 l-14 96 h-72Z','#e08a5c')
    return Sp(o,W,H)
def s_room(w,sc,dur):
    W,H=D(w);act=sc.get('act','floor');tidy=sc.get('state')=='tidy';fl=800 if w else 1200;bg=room(W,H,w,fl,act,tidy);import real;O=[]
    def add(k,x,y,z,b,f,at):
        if sc.get(k): O.append((real.pill(sc[k],W,H,x,y,z,b,f),x,y,at))
    bg_=sc.get('big');B=[]
    if bg_:
        import ad;B=ad.words([str(x)[:26] for x in bg_][:2],W,H,W/2,150 if w else 262,100 if w else 138,['#ffffff','#ffe11a'])
    add('card',W/2,92 if w else 176,54 if w else 68,'#0d4a43','#ffffff',.15);add('cta',W/2,900 if w else 1262,54 if w else 58,'#ffe11a','#10131c',.6)
    mood=sc.get('hero') or ('smile' if tidy else 'shock');s=.55 if w else .72;fy=(1035 if w else 1330)
    import place;m=Who('man',W/2+(0 if not tidy else (-120 if w else -90)),fy-1190*s,s,W,H,place.HM.get(mood,mood),True,look=0,seed=3);say=sc.get('say',{}).get('who')
    I=[];k_=.6 if w else 1.
    if not tidy:
        for j,((v,a,b),x,y,r,k,z) in enumerate(pile(act,w)): I.append((Sp(f'<g transform="scale({k})">{v}</g>',int(a*k)+6,int(b*k)+6),a*k,b*k,x,y,r,z,.05+j*min(.17,dur*.05) if not sc.get('still') else -9.,j))
    st=[(Sp(star(z),2*z+6,2*z+6),x*W,y*H,z,q) for x,y,z,q in((.24,.30,34,0),(.86,.24,26,1.1),(.62,.47,30,2.0),(.14,.52,22,2.9))] if tidy and mood=='smile' else []
    def item(F,t,q):
        sp,a,b,x,y,r,z,at,j=q;u=(t-at)/.36
        if u<=0: return
        v=min(1,u);h=(1-v*v)*(420 if w else 700);sq=0 if u<1 else .10*math.exp(-(u-1)*5)*math.cos((u-1)*11)
        put(F,sp,T(a/2,b,x-a/2,y-b-h,r+(1-v)*24*(1 if j%2 else -1)+.5*math.sin(t*1.7+j),1+sq,1-sq))
    def draw(F,t,talk):
        put(F,bg)
        for q in I:
            if q[6]==0: item(F,t,q)
        trip=act=='shoe' and not tidy and not sc.get('still')                                 # สะดุดเซไปข้างหน้า / ดีใจกระโดดสองที
        if trip: q=max(0,t-.45);M_=T(W/2,fy,18*math.sin(q*9)*math.exp(-q*2.6),0,-15*math.sin(q*9)*math.exp(-q*2.4))
        else: M_=T(0,0,0,(-70*k_*abs(math.sin(t*6.6)) if t<.952 else 0) if tidy and sc.get('adsub') else 0 if tidy else -5*abs(math.sin(min(t,1.3)*7)))
        m.draw(F,t,talk if say=='hero' else 0,M_)
        for q in I:
            if q[6]: item(F,t,q)
        for sp,x,y,z,q in st: put(F,sp,T(z,z,x-z,y-z,20*math.sin(t+q),.55+.45*abs(math.sin(t*1.8+q))),.5+.5*abs(math.sin(t*1.8+q)))
        for sp,x,y,a in O:
            u=min(1,max(0,(t-a)/.28))
            if u: put(F,sp,T(x,y,0,0,0,.7+.3*ease(u)+.1*math.sin(math.pi*u)),ease(u*1.5))
        for j,(sp,y) in enumerate(B):
            v=min(1,max(0,(t+.2-j*.16)/.2))
            if v: put(F,sp,T(W/2,y,0,0,(-1.5 if j%2==0 else 1)*(1-v),1.35-.35*ease(v)+.012*math.sin(t*3+j)),ease(v*1.8))
    if not sc.get('near'): draw.push=.03;return draw
    def near(F,t,talk):                                                                     # กล้องเข้าใกล้หน้า
        import cv2,numpy as np
        draw(F,t,talk);z=1.62+.06*t;cx,cy=W/2,(H*.44 if w else H*.37);F[:]=cv2.warpAffine(F,np.array([[z,0,W/2-z*cx],[0,z,H*.42-z*cy]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    near.push=.03;return near
SHOTS={'r_room':s_room}
