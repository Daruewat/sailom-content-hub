"""มุมกล้องในคลิป แบบเดียวกับภาพปก: แสงหมอกฟ้าอมเขียว ไฟหน้ารถอุ่น ตัวละครจาก people.py
ใช้ค่าใน scene ชุดเดิม (shot, hero, boy, lady, lights, car, name, status) ความถูกต้องเหมือน thai.py: ขับชิดซ้าย พวงมาลัยขวา เส้นกลางเหลือง"""
import math,random
from people import DEFS as PD,OL,ghost,man
import thai
from thai import yang,bamboo,banana,tan,grass,guide,kmstone,pole,shrine,bigtree
F='font-family="Kanit" font-weight="700"'
FAR,MID,NEAR='#1d5a6d','#0e3547','#04121b'
DEFS=PD.replace('</defs>','''<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#03101a"/><stop offset=".6" stop-color="#0b3346"/><stop offset="1" stop-color="#2b7d90"/></linearGradient>
<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5cc0d0" stop-opacity="0"/><stop offset=".7" stop-color="#4aa9bd" stop-opacity=".34"/><stop offset="1" stop-color="#4aa9bd" stop-opacity="0"/></linearGradient>
<linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b4a58"/><stop offset=".25" stop-color="#1c2b36"/><stop offset="1" stop-color="#10161d"/></linearGradient>
<linearGradient id="soil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f3a45"/><stop offset="1" stop-color="#050d12"/></linearGradient>
<linearGradient id="paint" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e0564e"/><stop offset=".45" stop-color="#a62a2e"/><stop offset="1" stop-color="#4c1018"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#4d8da0"/><stop offset=".4" stop-color="#173645"/><stop offset="1" stop-color="#0a1720"/></linearGradient>
<linearGradient id="beam" x1="0" x2="1"><stop offset="0" stop-color="#ffedb0" stop-opacity=".75"/><stop offset="1" stop-color="#ffdc85" stop-opacity="0"/></linearGradient>
<linearGradient id="dash" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#28303d"/><stop offset=".3" stop-color="#12161e"/><stop offset="1" stop-color="#05070a"/></linearGradient>
<radialGradient id="moon" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fdffe9"/><stop offset=".3" stop-color="#eef6dc"/><stop offset=".34" stop-color="#bfe9ea" stop-opacity=".5"/><stop offset="1" stop-color="#5cb7c8" stop-opacity="0"/></radialGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a3a26"/><stop offset="1" stop-color="#22140d"/></linearGradient></defs>''')
def D(w): return (1920,1080) if w else (1080,1920)
def L_(sc): return thai._l(sc)
GM={'ghost':'grin','ghostsoft':'soft','smile':'kind'}
HM={'sleepy':'tired','smile':'smile','shock':'shock','sad':'sad','tired':'tired'}
def lit(r,g,b,a=1): return f'fill="rgb({r},{g},{b})" opacity="{a}"'

def night(W,H,hy,seed=3,moon=.78,gap=None,near=True):
    """ป่าไทยกลางคืนซ้อนสามชั้นในหมอก gap=(ศูนย์กลาง,ครึ่งความกว้าง) เว้นช่องกลางไว้ให้ถนนหรือคน"""
    r=random.Random(seed);k=W/1920 if W>H else 1;o=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    o+=''.join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,int(hy*.5))}" r="{r.choice([1.6,2.2,3])}" fill="#d9fbff" opacity="{r.uniform(.25,.8):.2f}"/>' for _ in range(int(W/22)))
    if moon: o+=f'<circle cx="{W*moon:.0f}" cy="{hy*.24:.0f}" r="170" fill="url(#moon)"/>'
    o+=f'<ellipse cx="{gap[0] if gap else W/2:.0f}" cy="{hy:.0f}" rx="{W*.6:.0f}" ry="{hy*.55:.0f}" fill="url(#teal)" opacity=".8"/>'
    x=-60
    while x<W+80: o+=yang(x,hy+6,hy*r.uniform(.42,.62),FAR,r) if r.random()<.75 else tan(x,hy+6,hy*r.uniform(.38,.5),FAR);x+=r.randint(60,120)
    o+=f'<rect y="{hy*.42:.0f}" width="{W}" height="{hy*.62:.0f}" fill="url(#mist)"/>';x=-40;i=0
    while x<W+80:
        if not gap or abs(x-gap[0])>gap[1]*.75: o+=(yang(x,hy+16,hy*r.uniform(.62,.86),MID,r),bamboo(x,hy+16,hy*.46,MID,r),banana(x,hy+16,hy*.3,MID,'#1b5266'))[i%3]
        x+=r.randint(110,190);i+=1
    o+=f'<rect y="{hy*.62:.0f}" width="{W}" height="{hy*.44:.0f}" fill="url(#mist)" opacity=".8"/>'
    if near:
        for sd in(0,1):
            for q in range(2):
                x=(W*(.01+q*.09)) if not sd else W*(.99-q*.09);w_=(30-q*9);o+=f'<path d="M{x-w_:.0f} {H} L{x-w_*.5:.0f} 0 L{x+w_*.5:.0f} 0 L{x+w_:.0f} {H}Z" fill="{NEAR}"/>'
            for q in range(3): x=0 if not sd else W;s_=1 if not sd else -1;y=hy*(.12+q*.2);o+=f'<path d="M{x} {y+70:.0f} q{s_*110} -10 {s_*W*.13:.0f} -90 M{x+s_*W*.07:.0f} {y+30:.0f} q{s_*30} 20 {s_*80} 0" fill="none" stroke="{NEAR}" stroke-width="11" stroke-linecap="round"/>'
    return o
def road(W,H,hy,cx,kl,kc,kr,light=True):
    B=H-hy;X=lambda k,t:cx+k*t;o=f'<rect y="{hy}" width="{W}" height="{B}" fill="url(#soil)"/>'
    r=random.Random(4)
    o+=f'<path d="M{X(-kl,0)-5:.0f} {hy} L{X(kr,0)+5:.0f} {hy} L{X(kr,B)+B*.1:.0f} {H} L{X(-kl,B)-B*.1:.0f} {H}Z" fill="#2a2420"/><path d="M{cx-3} {hy} L{cx+3} {hy} L{X(kr,B):.0f} {H} L{X(-kl,B):.0f} {H}Z" fill="url(#road)"/>'
    if light: o+=f'<ellipse cx="{X((kc-kl)/2,B*.4):.0f}" cy="{hy+B*.36:.0f}" rx="{B*.85:.0f}" ry="{B*.4:.0f}" fill="url(#warm)" opacity=".55"/>'
    for k in(-kl+.07,kr-.07): o+=f'<path d="M{cx} {hy} L{X(k+.024,B):.0f} {H} L{X(k-.024,B):.0f} {H}Z" fill="#e8efe9" opacity=".7"/>'
    t=8.
    while t<B: u=t*1.34;o+=f'<path d="M{X(kc-.026,t):.1f} {hy+t:.1f} L{X(kc+.026,t):.1f} {hy+t:.1f} L{X(kc+.026,u):.1f} {hy+u:.1f} L{X(kc-.026,u):.1f} {hy+u:.1f}Z" fill="#ffc62e"/>';t=u*1.42
    for t in(26,60,130,280):
        x=X(-kl,t)-t*.42-8;o+=pole(x,hy+t,t*2.5+30,'#0a222e')
    for t in(70,170): o+=guide(X(-kl,t)-t*.16,hy+t,t/140)
    return o+f'<rect y="{hy-B*.1:.0f}" width="{W}" height="{B*.3:.0f}" fill="url(#mist)" opacity=".9"/>'
def shade(car): return car.replace('#8a3b3b','url(#paint)').replace('#1b2438','url(#glass)')
def glow(x,y,r,c='red',a=1): return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="url(#{c})" opacity="{a}"/>'
def tone(W,H,off): return f'<rect width="{W}" height="{H}" fill="#02101c" opacity=".5"/>' if off else ''

def drive(w,sc):
    W,H=D(w);hy=470 if w else 860;k=1.5 if w else .95;cx=W/2;B=H-hy
    o=night(W,H,hy,3,.74,(cx,190))+road(W,H,hy,cx,k,0,k);y=930 if w else 1375;t=y-hy;s=k*t*.8/310;x=cx-k*t*.5
    o+=glow(x-126*s,y-104*s,170*s,a=.8)+glow(x+126*s,y-104*s,170*s,a=.8)
    return o+shade(thai.car_rear(x,y,s))+f'<ellipse cx="{x:.0f}" cy="{y+16*s:.0f}" rx="{190*s:.0f}" ry="{26*s:.0f}" fill="url(#red)" opacity=".55"/>'
def carside(x,y,s,lights=True,driver=True,rear=None,mood='tired',who='hero'):
    g=shade(thai.car_side(x,y,s,False,False,not lights,rear));o=''
    if lights: o=f'<path d="M{x+250*s:.0f} {y-104*s:.0f} L{x+1150*s:.0f} {y-230*s:.0f} L{x+1150*s:.0f} {y+50*s:.0f} L{x+250*s:.0f} {y-76*s:.0f}Z" fill="url(#beam)" filter="url(#b6)"/>'+glow(x+250*s,y-95*s,95*s,'warm')+glow(x-250*s,y-97*s,80*s)
    if driver: i=f'cw{int(x)}{int(y)}';g+=f'<clipPath id="{i}"><path d="M4 -204 L4 -148 L144 -148 L90 -204Z" transform="translate({x},{y}) scale({s})"/></clipPath><g clip-path="url(#{i})">{man(x+50*s,y-168*s,.15*s,1,mood,who)}</g>'
    return o+g
def side(w,seed=8,moon=.8):
    W,H=D(w);rt,rb=(690,985) if w else (1180,1540);r=random.Random(seed);o=night(W,H,rt-26,seed,moon,None,False)
    o+=''.join(pole(x,rt-14,(480 if w else 620),'#0a2532') for x in((300,1010,1720) if w else (170,940)))
    o+=grass(0,W,rt-14,38,'#0b2b34',r)+f'<rect y="{rt-16}" width="{W}" height="20" fill="#2a2420"/><rect y="{rt}" width="{W}" height="{rb-rt}" fill="url(#road)"/><rect y="{rt+12}" width="{W}" height="8" fill="#e8efe9" opacity=".6"/><rect y="{rb-20}" width="{W}" height="9" fill="#e8efe9" opacity=".6"/>'
    o+=''.join(f'<rect x="{x}" y="{rt+(rb-rt)*.6:.0f}" width="130" height="12" fill="#ffc62e"/>' for x in range(-50,W,270))
    return o+f'<rect y="{rb}" width="{W}" height="{H-rb}" fill="#050d12"/>'+grass(0,W,rb+18,46,'#071a20',r)+('' if w else banana(40,2000,520,'#0a2a35','#164a5a')+banana(1050,2020,440,'#0a2a35','#164a5a')+grass(0,W,1935,110,'#04141a',r))+f'<rect y="{rt-130}" width="{W}" height="190" fill="url(#mist)" opacity=".9"/>',W,H,rt,rb
def passing(w,sc):
    o,W,H,rt,rb=side(w);s=1.75 if w else 1.38;L=L_(sc);on=sc.get('lights',True)
    o+=kmstone(W*.07,rt-4,1)+guide(W*.93,rt-4,1.3)
    if L: o+=ghost(W*.86,rt-1190*.36,.36,GM.get(L.get('face'),'grin'),full=True)
    return o+carside(W*(.36 if L or not w else .42),rt+(rb-rt)*.46,s,on,True,sc.get('rear'),HM.get(sc.get('hero'),'tired'),sc.get('driver','hero'))+tone(W,H,not on)
def shrine_shot(w,sc):
    o,W,H,rt,rb=side(w,9,.16);tx=W*(.77 if w else .74);sx=W*(.5 if w else .33);s=1.42 if w else 1.7
    o+=f'<g>{bigtree(tx,rt-2,880 if w else 1250).replace("#33262a","#3c2a24").replace("#211820","#1a1113").replace("#0d1322","#0b2f3c").replace("#101728","#0f3b49").replace("#0b101d","#07222d").replace("#0f1626","#0d3340").replace("#0c1220","#082833")}</g>'
    o+=glow(sx,rt-250*s,330*s,'warm',.8)+shrine(sx,rt-2,s)+glow(sx,rt-240*s,70*s,'warm',.9)+glow(sx+78*s,rt-250*s,40*s,'warm',.9)
    if sc.get('car',True): o+=carside(W*(.1 if w else .12),rt+(rb-rt)*.52,1.45 if w else 1.1,True,True,None,'tired',sc.get('driver','hero'))
    return o
def pov(w,sc):
    W,H=D(w);hy=430 if w else 800;k=.95;on=sc.get('lights',True);cx=W*(.52 if w else .5);L=L_(sc)
    o=night(W,H,hy,11,.86,(cx,150))+road(W,H,hy,cx,k,k,k*3,on)
    if L:
        nr=L.get('near');h=(720 if nr else 500) if w else (800 if nr else 600);gs=h/1460;t=(330 if nr else 230) if w else (300 if nr else 250);gx=cx-k*t-h*(.17 if w else .08);gy=hy+t
        o+=glow(gx,gy-h*.5,h*.62,'warm',.65)+f'<ellipse cx="{gx:.0f}" cy="{gy:.0f}" rx="{h*.24:.0f}" ry="{h*.03:.0f}" fill="#000" opacity=".5"/>'+ghost(gx,gy-1190*gs,gs,GM.get(L.get('face'),'grin'),full=True)
    o+=tone(W,H,not on);dy=800 if w else 1370;wx,wy,wr=(1390,1080,290) if w else (720,1660,290)
    o+=f'<path d="M0 {dy+60} Q{W/2} {dy-50} {W} {dy+40} L{W} {H} L0 {H}Z" fill="url(#dash)" stroke="{OL}" stroke-width="8"/><path d="M0 0 L{W*.07:.0f} 0 L0 {H*.4:.0f}Z M{W} 0 L{W*.93:.0f} 0 L{W} {H*.4:.0f}Z" fill="#0b0e14"/><rect width="{W}" height="30" fill="#0b0e14"/>'
    o+=f'<path d="M{wx-190} {dy+50} Q{wx} {dy-80} {wx+190} {dy+50}Z" fill="#171c26" stroke="{OL}" stroke-width="6"/>'
    if on:
        for q in(-1,1): o+=glow(wx+q*66,dy+8,70,'teal',.8)+f'<circle cx="{wx+q*66}" cy="{dy+8}" r="30" fill="#07161c" stroke="#7fe6ee" stroke-width="4"/><path d="M{wx+q*66} {dy+8} l{14*q} -18" stroke="#ff7a4d" stroke-width="5" stroke-linecap="round"/>'
    o+=f'<circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="{OL}" stroke-width="62"/><circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="#2f3746" stroke-width="46"/><path d="M{wx-wr*.8:.0f} {wy-wr*.6:.0f} A{wr} {wr} 0 0 1 {wx+wr*.8:.0f} {wy-wr*.6:.0f}" fill="none" stroke="#5b6b82" stroke-width="7" opacity=".7"/>'
    for q in(-1,1): o+=hand(wx+q*wr*.78,wy-wr*.62,1.15,q)
    mx=W/2;my=74 if w else 160
    return o+f'<rect x="{mx-9}" y="0" width="18" height="{my}" fill="#0b0e14"/>'+garland(mx,my+30,.8)+f'<rect x="{mx-190}" y="{my-52}" width="380" height="104" rx="40" fill="#0d2632" stroke="#0b0e14" stroke-width="16"/><rect x="{mx-190}" y="{my-52}" width="380" height="104" rx="40" fill="none" stroke="#5a6780" stroke-width="3"/><path d="M{mx-140} {my+26} L{mx-70} {my-34}" stroke="#4d8da0" stroke-width="12" stroke-linecap="round" opacity=".5"/>'
def hand(x,y,s,q):
    return f'<g transform="translate({x:.0f},{y:.0f}) scale({s*q},{s}) rotate(-16)"><path d="M10 40 Q80 180 110 560 L10 580 Q-20 260 -40 70Z" fill="#2f5f9c" stroke="{OL}" stroke-width="6"/><rect x="-52" y="-46" width="104" height="104" rx="40" fill="#d99c6c" stroke="{OL}" stroke-width="6"/>'+''.join(f'<path d="M-46 {-22+i*24} q34 -12 62 0" fill="none" stroke="#9a623f" stroke-width="5"/>' for i in range(3))+'</g>'
def garland(x,y,s):
    from cover import garland as g;return g(x,y,s)
def cabin(w,sc):
    """มองจากหน้ารถเข้าไป คนขับ (พวงมาลัยขวา) จึงอยู่ซ้ายของภาพ ผีนั่งเบาะหลัง"""
    W,H=D(w);on=sc.get('lights',True);L=L_(sc);mood=HM.get(sc.get('hero'),'tired');z=len(sc.get('narration',''))%3
    mx,my,ms=(640,455,1.12) if w else (400,1010,1.34);gx,gy,gs=(1240,400,.98) if w else (770,640,1.12)
    if not L: mx,ms=(760,1.18) if w else (500,1.5)
    if z==1 and not L: ms*=1.14;my+=20
    top=70 if w else 300;rw=(W*.2,top+40,W*.6,300) if w else (W*.12,top+60,W*.76,400)
    o=f'<rect width="{W}" height="{H}" fill="#0a1017"/><clipPath id="rw"><rect x="{rw[0]:.0f}" y="{rw[1]}" width="{rw[2]:.0f}" height="{rw[3]}" rx="70"/></clipPath><g clip-path="url(#rw)">{night(W,H,rw[1]+rw[3]-20,5,0,None,False)}</g>'
    o+=f'<rect x="{rw[0]:.0f}" y="{rw[1]}" width="{rw[2]:.0f}" height="{rw[3]}" rx="70" fill="none" stroke="#1d2430" stroke-width="26"/><rect x="{rw[0]:.0f}" y="{rw[1]}" width="{rw[2]:.0f}" height="{rw[3]}" rx="70" fill="none" stroke="#46556a" stroke-width="4"/>'
    o+=f'<path d="M0 0 L{W*.1:.0f} 0 L{W*.05:.0f} {H*.62:.0f} L0 {H*.7:.0f}Z M{W} 0 L{W*.9:.0f} 0 L{W*.95:.0f} {H*.62:.0f} L{W} {H*.7:.0f}Z" fill="#141a24" stroke="{OL}" stroke-width="6"/>'
    by=rw[1]+rw[3]+20;o+=f'<rect x="{W*.08:.0f}" y="{by}" width="{W*.84:.0f}" height="{H}" rx="70" fill="#1b2230" stroke="{OL}" stroke-width="8"/><path d="M{W*.1:.0f} {by+16} H{W*.9:.0f}" stroke="#3a485e" stroke-width="5" opacity=".7"/>'
    if L: o+=glow(gx,gy+20,560*gs,'red' if L.get('face')!='ghostsoft' else 'teal',.75)+ghost(gx,gy,gs,GM.get(L.get('face'),'grin'))
    else: o+=f'<rect x="{W*.69:.0f}" y="{my-90:.0f}" width="250" height="150" rx="46" fill="#222b3a" stroke="{OL}" stroke-width="8"/><rect x="{W*.69-90:.0f}" y="{my+80:.0f}" width="430" height="{H}" rx="80" fill="#222b3a" stroke="{OL}" stroke-width="8"/>'
    o+=f'<rect x="{mx-265*ms:.0f}" y="{my+130*ms:.0f}" width="{530*ms:.0f}" height="{H}" rx="80" fill="#222b3a" stroke="{OL}" stroke-width="8"/><rect x="{mx-125*ms:.0f}" y="{my-240*ms:.0f}" width="{250*ms:.0f}" height="{300*ms:.0f}" rx="60" fill="#222b3a" stroke="{OL}" stroke-width="8"/>'
    o+=(f'<ellipse cx="{mx}" cy="{my+300*ms:.0f}" rx="{560*ms:.0f}" ry="{430*ms:.0f}" fill="url(#{"warm" if on else "teal"})" opacity="{.5 if on else .6}"/>')+man(mx,my,ms,1 if L else (0,-1,1)[z],mood)
    o+=f'<path d="M{mx-205*ms:.0f} {my+300*ms:.0f} L{mx+90*ms:.0f} {my+620*ms:.0f}" stroke="#10141c" stroke-width="{44*ms:.0f}"/>'
    dy=930 if w else 1560;wr=(300 if w else 330);wy=dy+90
    o+=f'<ellipse cx="{mx}" cy="{wy}" rx="{wr}" ry="{wr*.62:.0f}" fill="none" stroke="{OL}" stroke-width="54"/><ellipse cx="{mx}" cy="{wy}" rx="{wr}" ry="{wr*.62:.0f}" fill="none" stroke="#2f3746" stroke-width="40"/><path d="M{mx-wr*.7:.0f} {wy-wr*.44:.0f} Q{mx} {wy-wr*.78:.0f} {mx+wr*.7:.0f} {wy-wr*.44:.0f}" fill="none" stroke="#66788f" stroke-width="6" opacity=".7"/>'
    for q in(-1,1): o+=f'<rect x="{mx+q*wr*.84-52:.0f}" y="{wy-wr*.36-50:.0f}" width="104" height="104" rx="42" fill="#d99c6c" stroke="{OL}" stroke-width="7"/>'+''.join(f'<path d="M{mx+q*wr*.84-34:.0f} {wy-wr*.36-22+i*24:.0f} h62" stroke="#9a623f" stroke-width="5" stroke-linecap="round"/>' for i in range(3))
    o+=f'<path d="M0 {dy+90} Q{W/2} {dy+20} {W} {dy+90} L{W} {H} L0 {H}Z" fill="url(#dash)" stroke="{OL}" stroke-width="8"/>'+garland(W*(.5 if not L else .49),top-20 if w else top+40,.78 if w else 1)
    return o+('' if on else f'<rect width="{W}" height="{H}" fill="#03182a" opacity=".3"/>')
def mirror(w,sc):
    W,H=D(w);L=L_(sc);cx,cy,mw,mh=(960,430,1330,650) if w else (540,800,1010,720);x,y=cx-mw/2,cy-mh/2;soft=L and L.get('face')=='ghostsoft'
    o=night(W,H,H*.62,7,0)+f'<rect width="{W}" height="{H}" fill="#02050a" opacity=".62"/>'
    if L: o+=f'<ellipse cx="{cx}" cy="{cy}" rx="{mw*.75:.0f}" ry="{mh*.95:.0f}" fill="url(#{"teal" if soft else "red"})"/>'
    o+=f'<rect x="{cx-26}" y="-10" width="52" height="{y+30:.0f}" fill="#1b1e29" stroke="{OL}" stroke-width="8"/><clipPath id="mr"><rect x="{x}" y="{y}" width="{mw}" height="{mh}" rx="130"/></clipPath><rect x="{x-26}" y="{y-26}" width="{mw+52}" height="{mh+52}" rx="152" fill="#0b0c12"/><rect x="{x-20}" y="{y-20}" width="{mw+40}" height="{mh+40}" rx="146" fill="none" stroke="#5a6780" stroke-width="7"/><g clip-path="url(#mr)"><g transform="translate({x},{y})">{night(int(mw),int(mh),int(mh*.6),6,0,None,False)}</g>'
    o+=f'<path d="M{x} {y} H{x+mw} V{y+mh*.1:.0f} H{x} Z M{x} {y} H{x+mw*.09:.0f} V{y+mh} H{x}Z M{x+mw} {y} H{x+mw*.91:.0f} V{y+mh} H{x+mw}Z" fill="#141a24"/><rect x="{x+20}" y="{cy+mh*.08:.0f}" width="{mw-40}" height="{mh}" rx="80" fill="#1b2533" stroke="{OL}" stroke-width="8"/><path d="M{x+70} {cy+mh*.08+18:.0f} H{x+mw-70}" stroke="#46556a" stroke-width="5"/>'
    if L: o+=glow(cx,cy,mh*.75,'teal',.6)+ghost(cx,cy-(0 if w else 0),1.36 if w else 1.5,GM.get(L.get('face'),'grin'))
    else:
        for q in(-1,1): o+=f'<rect x="{cx+q*mw*.24-90:.0f}" y="{cy-mh*.1:.0f}" width="180" height="150" rx="50" fill="#222d3d" stroke="{OL}" stroke-width="8"/>'
    return o+f'<path d="M{x+60} {y+mh} L{x+330} {y} L{x+420} {y} L{x+150} {y+mh}Z M{x+190} {y+mh} L{x+460} {y} L{x+484} {y} L{x+214} {y+mh}Z" fill="#fff" opacity=".07"/></g>'+garland(x+(170 if w else 190),y+mh+16,1)
def close(w,sc):
    W,H=D(w);L=L_(sc);x,y,s=(960,430,1.62) if w else (540,760,2.1);soft=L and L.get('face')!='ghost'
    o=night(W,H,H*.7,6,0,(W/2,W*.3))+f'<rect width="{W}" height="{H}" fill="#02060c" opacity=".3"/>'
    if L: return o+glow(x,y,520*s,'teal' if soft else 'red',.85)+ghost(x,y,s,GM.get(L.get('face'),'grin'))
    return o+glow(x,y+200*s,480*s,'warm',.6)+man(x,y,s,0,HM.get(sc.get('hero'),'shock'))
def talk(w,sc):
    W,H=D(w);g=900 if w else 1500;L=L_(sc);boy=sc.get('boy');h=720 if w else 900;s=h/1450
    o=night(W,H,g-90,4,.86,(W*.55,W*.2),False)+grass(0,W,g-70,46,'#0b2b34',random.Random(3))+f'<rect y="{g-72}" width="{W}" height="60" fill="#2a2420"/><rect y="{g-14}" width="{W}" height="{H}" fill="url(#road)"/><rect y="{g}" width="{W}" height="9" fill="#e8efe9" opacity=".5"/><rect y="{g-240}" width="{W}" height="230" fill="url(#mist)" opacity=".9"/>'
    o+=carside(W*(.1 if w else .02),g+30,2.05 if w else 1.75,sc.get('lights',True),False)
    f=lambda u:f'<ellipse cx="{W*u:.0f}" cy="{g+42}" rx="{h*.2:.0f}" ry="14" fill="#000" opacity=".5"/>'
    p=(.47,.68,.87) if boy else (.47,0,.76)
    if not w: p=(.3,.68,.86) if boy else (.32,0,.74)
    if L:
        q=.86 if boy else 1;gy=(g-20 if boy else g+30)-1190*s*q;o+=glow(W*p[2],gy+500*s,h*.62,'teal' if L.get('face')!='ghost' else 'red',.95)+f'<g opacity="{.9 if boy else 1}">'+ghost(W*p[2],gy,s*q,GM.get(L.get('face'),'grin'),full=True)+'</g>'
    o+=f(p[0])+man(W*p[0],g+40-1190*s,s,1,HM.get(sc.get('hero'),'shock'),full=True)
    if boy: bm=HM.get(boy if isinstance(boy,str) else 'shock');o+=f(p[1])+man(W*p[1],g+44-1190*s,s,-1,'sad' if bm in('shock','tired','sad') else bm,'boy','pray',True)
    return o
def desk(w,warm=True):
    W,H=D(w);return f'<rect width="{W}" height="{H}" fill="url(#wood)"/>'+''.join(f'<rect y="{y}" width="{W}" height="6" fill="#1b100a" opacity=".8"/>' for y in range(0,H,150))+f'<ellipse cx="{W/2}" cy="{H*.4:.0f}" rx="{W*.62:.0f}" ry="{H*.5:.0f}" fill="url(#{"warm" if warm else "teal"})" opacity=".42"/>',W,H
def photo(w,sc):
    """รูปถ่ายเก่า แพรตอนยังมีชีวิต ยืนข้างรถคันเดิม"""
    o,W,H=desk(w);cx,cy,s=(960,440,1.02) if w else (540,820,1.12);r=random.Random(3)
    o+=f'<g transform="translate({cx},{cy}) rotate(-4) scale({s})"><rect x="-440" y="-380" width="880" height="790" fill="#000" opacity=".55" transform="translate(18,24)" filter="url(#b6)"/><rect x="-440" y="-380" width="880" height="790" fill="#efe5cb" stroke="{OL}" stroke-width="5"/><clipPath id="ph"><rect x="-400" y="-340" width="800" height="620"/></clipPath><g clip-path="url(#ph)"><rect x="-400" y="-340" width="800" height="620" fill="#f0d9a4"/><circle cx="-230" cy="-240" r="200" fill="url(#warm)"/>'
    o+=''.join(yang(x,110,430,'#8a8f52',r) for x in(-360,-240,-60,60))+banana(-150,120,230,'#7c8048','#5f6338')+'<rect x="-400" y="100" width="800" height="200" fill="#a8977a"/>'+shade(thai.car_side(-130,235,1.0,False,False))
    g=ghost(205,-60,.74,'kind').replace('url(#skin)','#f0c49c').replace('#8396aa','#d9a57c').replace('#3a4a60','#a06a48').replace('#4d6078','#a8704c').replace('#51607c','#f0c49c').replace('url(#cloth)','#fbf6ea')
    return o+g+'<rect x="-400" y="-340" width="800" height="620" fill="#8a4f12" opacity=".17"/></g><path d="M-440 -260 L-310 -380 M330 410 L440 300" stroke="#b9ab86" stroke-width="5"/></g>'
def book(w,sc):
    o,W,H=desk(w);b=thai.book(w,sc);i=b.index('<g transform="translate(');b=b[i:].replace('font-family="Sarabun,Loma" font-weight="700"',F)
    return o+b+f'<ellipse cx="{W*.5:.0f}" cy="{H*.36:.0f}" rx="{W*.4:.0f}" ry="{H*.3:.0f}" fill="url(#warm)" opacity=".25"/>'
def call(w,sc):
    """คนเล่าถือโทรศัพท์ หน้าจอโชว์ปลายสาย แสงจอส่องหน้า"""
    W,H=D(w);n=sc.get('name','เพื่อน');o=night(W,H,H*.55,12,.12,None,False)+f'<rect width="{W}" height="{H}" fill="#02070d" opacity=".55"/>'
    mx,my,ms=(560,440,1.42) if w else (360,700,1.45);px,py,s=(1360,470,1.0) if w else (735,1010,1.0)
    o+=glow(px,py,760,'teal',.85)+man(mx,my,ms,1,HM.get(sc.get('hero'),'shock' if len(sc.get('narration',''))<60 else 'tired'))
    o+=f'<rect x="{mx-310*ms:.0f}" y="{my+695*ms:.0f}" width="{620*ms:.0f}" height="{H}" fill="#2f5f9c"/>'
    t=lambda y,z,c,tx:f'<text x="0" y="{y}" font-size="{z}" text-anchor="middle" {F} fill="{c}">{tx}</text>'
    o+=f'<g transform="translate({px},{py}) rotate(5) scale({s})"><path d="M-60 380 L-40 1500 L230 1500 L190 330Z" fill="#2f5f9c" stroke="{OL}" stroke-width="8"/><path d="M-262 110 Q-250 50 -205 66 L-150 400 L200 420 L190 560 Q-20 600 -110 520 Q-290 330 -262 110Z" fill="#d99c6c" stroke="{OL}" stroke-width="7"/><rect x="-216" y="-430" width="432" height="860" rx="58" fill="#0a0d13" stroke="#5a6780" stroke-width="6"/><clipPath id="scr"><rect x="-194" y="-408" width="388" height="816" rx="42"/></clipPath><g clip-path="url(#scr)"><rect x="-194" y="-408" width="388" height="816" fill="#0d3547"/><ellipse cx="0" cy="-150" rx="330" ry="320" fill="url(#teal)"/>'
    o+=f'<clipPath id="av"><circle cx="0" cy="-160" r="118"/></clipPath><circle cx="0" cy="-160" r="126" fill="#dff6ff"/><g clip-path="url(#av)"><rect x="-130" y="-290" width="260" height="260" fill="#8fd3df"/>{man(0,-160,.52,0,"tired","boy")}</g>'+t(40,66,'#fff',n)+t(96,38,'#bfe9f0',sc.get('status','กำลังโทร...'))
    o+='<circle cx="0" cy="270" r="66" fill="#e0101c"/><path d="M-34 282 q34 -30 68 0 l-8 -28 q-26 -14 -52 0Z" fill="#fff"/></g>'
    for i in range(4): o+=f'<rect x="150" y="{-60+i*78}" width="110" height="62" rx="31" fill="#d99c6c" stroke="{OL}" stroke-width="7"/>'
    return o+'</g>'
SHOTS={'drive':drive,'pass':passing,'pov':pov,'cabin':cabin,'mirror':mirror,'shrine':shrine_shot,'talk':talk,'close':close,'photo':photo,'book':book,'call':call}

# ---------- ฉากประกอบเอง (bg + chars) ----------
def people(sc,w):
    """ตำแหน่งชุดเดิม (เท้า x,y ขนาด s) -> ตัวละครใหม่ยึดที่หน้า"""
    import wide,rider
    o=''
    for c in sc.get('chars',[]):
        if w: c=wide.place(c)
        k=c['kind'];x=c.get('x',540);y=c.get('y',1380);s=c.get('s',1.5);f=c.get('face','sleepy');hy=y-335*s;q=s*.66
        if k=='lady' or k=='ghost': o+=glow(x,hy,420*q,'teal' if f=='ghostsoft' else 'red',.8)+ghost(x,hy,q,GM.get(f,'grin'),full=True)
        elif k in('hero','shop','rider'): o+=man(x,hy,q,1 if x<(960 if w else 540) else -1,HM.get(f,'tired'),'jae' if k=='shop' else 'boy' if k=='rider' else 'hero',full=k!='shop')
        elif k=='car': o+=carside(x,y,s*1.15,c.get('beam',True))
        elif k=='bag': o+=rider.bag(x,y,s)
        elif k=='bike': o+=rider.bike(x,y,s)
    return o
def scene(sc,w):
    import wide,rider
    W,H=D(w);b=sc.get('bg','forest_road');m=wide if w else rider
    if b=='forest_road': bg=night(W,H,int(H*.46),3,.8,(W/2,200))+road(W,H,int(H*.46),W/2,1.1,0,1.1)
    elif b=='road': bg=side(w)[0]
    elif b=='shop': bg=m.shopfront(sc.get('sign','ข้าวต้มโต้รุ่ง')).replace('font-family="Sarabun,Loma" font-weight="700"',F)+f'<rect width="{W}" height="{H}" fill="#ff9a2e" opacity=".13"/>'+glow(W*.3,H*.33,620,'warm',.65)+glow(W*.78,H*.3,520,'warm',.5)
    elif b=='phone': return m.phone(sc.get('line1',''),sc.get('line2',''),sc.get('button','โทรหาลูกค้า'))+people(sc,w)
    else: bg=f'<rect width="{W}" height="{H}" fill="{sc.get("color","#0b0912")}"/>'+glow(W/2,H*.4,W*.6,'teal',.5)
    return bg+people(sc,w)
def frame(inner,w): 
    W,H=D(w);return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}'+_old()+inner+f'<rect width="{W}" height="{H}" fill="url(#vig2)"/></svg>'
def _old():
    import rider
    return rider.defs()+'<defs><radialGradient id="vig2" cx="50%" cy="45%" r="78%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient></defs>'
def text(sub,ttl,w):
    """ซับและชื่อเรื่อง ตัวหนังสือแบบเดียวกับปก บนพื้นใส"""
    W,H=D(w);o=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs><filter id="bt" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="14"/></filter></defs>';n=len(sub)
    def T(x,y,z,c,t,k=.17,hot=False):
        a=f'x="{x}" y="{y:.0f}" font-size="{z:.0f}" text-anchor="middle" font-family="Kanit" stroke-linejoin="round" font-weight="{900 if hot else 700}"'
        return (f'<text {a} fill="#ff1a24" stroke="#ff1a24" stroke-width="{z*.2:.0f}" opacity=".55" filter="url(#bt)">{t}</text>' if hot else '')+f'<text {a} fill="#000" stroke="#000" stroke-width="{z*k:.0f}">{t}</text><text {a} fill="{c}">{t}</text>'
    from cover import tw
    if ttl: z=min(86 if w else 92,(W*.86)/tw(ttl,1));o+=T(W/2,120 if w else 230,z,'#ffe11a',ttl,.18,True)
    if sub:
        z=min(58 if w else 62,min((W*.9)/tw(l,1) for l in sub));by=1022 if w else 1500
        for i,l in enumerate(sub): o+=T(W/2,by-(n-1-i)*z*1.32,z,'#fff',l)
    return o+'</svg>'
