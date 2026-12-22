"""ช็อตแบบไทย วาดใหม่ทั้งแนวตั้งและแนวนอน ใช้ใน scene: {"shot":"drive", ...}
หลักความถูกต้อง: ขับชิดซ้าย พวงมาลัยขวา เส้นแบ่งกลางสีเหลือง ขนาดคนเทียบกับรถตามจริง
drive  = มองจากท้ายรถ        pass = มองด้านข้างจากริมทาง   pov = มองผ่านกระจกหน้า
cabin  = ในรถมองจากด้านหน้า   mirror = กระจกมองหลัง         shrine = ศาลใต้ต้นไม้ใหญ่
talk   = ยืนคุยริมทาง         close = โคลสอัพใบหน้า"""
import random,math
from rider import OL,F
import tuppa_style as ts
FAR,MID,NEAR='#141a33','#0f1428','#0a0d1b'

def _l(sc):
    v=sc.get('lady');return None if v in(None,False) else {'on':1,**(v if isinstance(v,dict) else {})}
def _dim(w): return (1920,1080) if w else (1080,1920)

# ---------- ต้นไม้และของข้างทางแบบไทย ----------
def yang(x,b,h,c,r):      # ต้นยาง/ตะเคียน: ลำต้นสูงเปลา พุ่มอยู่ด้านบน
    o=f'<path d="M{x-h*.018:.0f} {b} L{x-h*.01:.0f} {b-h*.72:.0f} L{x+h*.01:.0f} {b-h*.72:.0f} L{x+h*.022:.0f} {b}Z" fill="{c}"/>'
    for k in range(7):
        a=r.uniform(-.17,.17)*h;y=b-h*r.uniform(.66,.95);o+=f'<ellipse cx="{x+a:.0f}" cy="{y:.0f}" rx="{h*r.uniform(.09,.15):.0f}" ry="{h*r.uniform(.05,.085):.0f}" fill="{c}"/>'
    return o
def bamboo(x,b,h,c,r):    # กอไผ่: ลำแตกจากโคน ปลายโค้งลง
    o=''
    for k in range(9):
        d=(k-4)/4*h*.42+r.uniform(-12,12);t=h*r.uniform(.8,1.05);x2=x+d;y2=b-t*(.92-abs(k-4)*.06)
        o+=f'<path d="M{x+(k-4)*5} {b} Q{x+d*.3:.0f} {b-t*.8:.0f} {x2:.0f} {y2:.0f}" fill="none" stroke="{c}" stroke-width="{max(3,h*.013):.1f}"/>'
        for j in range(5):
            u=.45+j*.13;px=(1-u)**2*(x+(k-4)*5)+2*u*(1-u)*(x+d*.3)+u*u*x2;py=(1-u)**2*b+2*u*(1-u)*(b-t*.8)+u*u*y2
            for sg in(-1,1): o+=f'<path d="M{px:.0f} {py:.0f} q{sg*h*.05:.0f} {-h*.005:.0f} {sg*h*.09:.0f} {h*.045:.0f} q{-sg*h*.055:.0f} {-h*.012:.0f} {-sg*h*.09:.0f} {-h*.045:.0f}Z" fill="{c}"/>'
    return o
def banana(x,b,h,c,rib='#1c2542'):   # ต้นกล้วย: ใบใหญ่โค้ง มีเส้นกลางใบ
    o=f'<path d="M{x-h*.045:.0f} {b} L{x-h*.03:.0f} {b-h*.5:.0f} L{x+h*.03:.0f} {b-h*.5:.0f} L{x+h*.045:.0f} {b}Z" fill="{c}"/>'
    for a,l in((-78,.5),(-48,.6),(-18,.58),(14,.6),(44,.62),(74,.52)):
        t=math.radians(a);ex=x+math.sin(t)*h*l;ey=b-h*.5-math.cos(t)*h*l*.75+abs(a)*h*.0016;mx=x+math.sin(t)*h*l*.45;my=b-h*.62-math.cos(t)*h*l*.55
        nx,ny=math.cos(t)*h*.115,math.sin(t)*h*.115
        o+=f'<path d="M{x} {b-h*.48:.0f} Q{mx-nx:.0f} {my-ny:.0f} {ex:.0f} {ey:.0f} Q{mx+nx:.0f} {my+ny:.0f} {x} {b-h*.48:.0f}Z" fill="{c}"/><path d="M{x} {b-h*.48:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" fill="none" stroke="{rib}" stroke-width="2"/>'
    return o
def tan(x,b,h,c):         # ต้นตาล: ลำต้นตรง ใบรูปพัดเป็นพุ่มกลม
    o=f'<rect x="{x-h*.015:.0f}" y="{b-h*.82:.0f}" width="{h*.03:.0f}" height="{h*.82:.0f}" fill="{c}"/>';cy=b-h*.85
    for k in range(13):
        t=math.radians(-125+k*250/12);l=h*.16;ex,ey=x+math.sin(t)*l,cy-math.cos(t)*l
        o+=f'<path d="M{x} {cy:.0f} L{ex+math.cos(t)*l*.22:.0f} {ey+math.sin(t)*l*.22:.0f} L{ex+math.sin(t)*l*.12:.0f} {ey-math.cos(t)*l*.12:.0f} L{ex-math.cos(t)*l*.22:.0f} {ey-math.sin(t)*l*.22:.0f}Z" fill="{c}"/>'
    return o
def grass(x0,x1,b,h,c,r):
    return ''.join(f'<path d="M{x} {b} q{r.randint(-8,8)} {-h*.6:.0f} {r.randint(-14,14)} {-h*r.uniform(.7,1.2):.0f} q{r.randint(2,6)} {h*.4:.0f} 8 {h:.0f}Z" fill="{c}"/>' for x in range(int(x0),int(x1),11))
def pole(x,b,h,c='#23283d'):   # เสาไฟฟ้าคอนกรีต มีคอนและลูกถ้วย
    s=h/500;return f'<path d="M{x-9*s:.1f} {b} L{x-6*s:.1f} {b-h} L{x+6*s:.1f} {b-h} L{x+9*s:.1f} {b}Z" fill="{c}"/><rect x="{x-62*s:.1f}" y="{b-h+22*s:.1f}" width="{124*s:.1f}" height="{9*s:.1f}" fill="{c}"/>'+''.join(f'<rect x="{x+k*s-4*s:.1f}" y="{b-h+8*s:.1f}" width="{8*s:.1f}" height="{15*s:.1f}" fill="#39405c"/>' for k in(-52,0,52))
def kmstone(x,b,s,n='13'):     # หลักกิโลเมตร
    return f'<g transform="translate({x},{b}) scale({s})"><path d="M-30 0 L-30 -62 Q-30 -88 0 -88 Q30 -88 30 -62 L30 0Z" fill="#c9cbd0" stroke="{OL}" stroke-width="4"/><circle cx="0" cy="-66" r="11" fill="#8d6f3a"/><text x="0" y="-18" text-anchor="middle" font-size="34" {F} fill="#22222c">{n}</text></g>'
def guide(x,b,s): return f'<g transform="translate({x},{b}) scale({s})"><rect x="-8" y="-78" width="16" height="78" fill="#c9cbd0" stroke="{OL}" stroke-width="3"/><rect x="-8" y="-64" width="16" height="18" fill="#15131c"/><rect x="-5" y="-60" width="10" height="10" fill="#ff5a3c"/></g>'

def shrine(x,b,s):  # ศาลไม้หลังคาจั่วบนเสา มีพวงมาลัย น้ำแดง ธูป
    o=f'<g transform="translate({x},{b}) scale({s})"><ellipse cx="0" cy="4" rx="120" ry="14" fill="#000" opacity=".5"/><rect x="-11" y="-190" width="22" height="190" fill="#5b3b26" stroke="{OL}" stroke-width="5"/><rect x="-92" y="-206" width="184" height="18" fill="#7a5132" stroke="{OL}" stroke-width="5"/>'
    o+=f'<rect x="-56" y="-290" width="112" height="84" fill="#6d472c" stroke="{OL}" stroke-width="5"/><rect x="-26" y="-272" width="52" height="66" fill="#1a0f12"/><path d="M-88 -284 Q-40 -312 0 -372 Q40 -312 88 -284 L70 -280 Q30 -300 0 -340 Q-30 -300 -70 -280Z" fill="#a33a2c" stroke="{OL}" stroke-width="5" stroke-linejoin="round"/><path d="M-66 -286 Q-28 -304 0 -340 Q28 -304 66 -286Z" fill="#8a2f25"/><path d="M0 -372 L0 -396" stroke="#d9a441" stroke-width="6" stroke-linecap="round"/>'
    o+=''.join(f'<circle cx="{-46+k*11.5:.0f}" cy="{-282+math.sin(k/8*math.pi)*20:.0f}" r="6" fill="#f3efe2"/>' for k in range(9))+'<circle cx="0" cy="-254" r="8" fill="#e8862e"/>'
    for bx in(-74,-54,56): o+=f'<path d="M{bx-7} -206 L{bx-7} -230 L{bx-3} -238 L{bx-3} -248 L{bx+3} -248 L{bx+3} -238 L{bx+7} -230 L{bx+7} -206Z" fill="#d3202b" stroke="{OL}" stroke-width="2.5"/>'
    return o+'<rect x="70" y="-222" width="20" height="16" fill="#8d8f98"/>'+''.join(f'<line x1="{76+k*4}" y1="-222" x2="{74+k*6}" y2="-252" stroke="#b5583a" stroke-width="2"/><circle cx="{74+k*6}" cy="-253" r="2.6" fill="#ffb15a"/>' for k in range(3))+'</g>'
def bigtree(x,b,h):  # ต้นตะเคียนใหญ่ผูกผ้าสามสี
    r=random.Random(9);c='#1d1720';o=''
    for k in range(15): o+=f'<ellipse cx="{x+r.uniform(-.48,.48)*h:.0f}" cy="{b-h*r.uniform(.68,1.0):.0f}" rx="{h*r.uniform(.14,.24):.0f}" ry="{h*r.uniform(.08,.13):.0f}" fill="{r.choice(["#0d1322","#101728","#0b101d"])}"/>'
    o+=f'<path d="M{x-h*.17:.0f} {b} Q{x-h*.085:.0f} {b-h*.1:.0f} {x-h*.075:.0f} {b-h*.42:.0f} L{x-h*.16:.0f} {b-h*.72:.0f} L{x-h*.1:.0f} {b-h*.72:.0f} L{x-h*.01:.0f} {b-h*.52:.0f} L{x+h*.09:.0f} {b-h*.74:.0f} L{x+h*.15:.0f} {b-h*.72:.0f} L{x+h*.08:.0f} {b-h*.42:.0f} Q{x+h*.09:.0f} {b-h*.1:.0f} {x+h*.18:.0f} {b} Q{x+h*.08:.0f} {b-h*.03:.0f} {x} {b} Q{x-h*.08:.0f} {b-h*.03:.0f} {x-h*.17:.0f} {b}Z" fill="#33262a" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M{x+k*h*.03:.0f} {b-h*.04:.0f} Q{x+k*h*.02:.0f} {b-h*.2:.0f} {x+k*h*.018:.0f} {b-h*.4:.0f}" fill="none" stroke="#211820" stroke-width="5"/>' for k in(-2,-1,1,2))
    for k in range(9): o+=f'<ellipse cx="{x+(k-4)*h*.085:.0f}" cy="{b-h*(.74+.05*(k%3)):.0f}" rx="{h*.13:.0f}" ry="{h*.075:.0f}" fill="'+['#0f1626','#0c1220'][k%2]+'"/>'
    for k,cc in enumerate(('#c92f3a','#e6b52f','#2f8f55')):
        y=b-h*(.30-k*.028);o+=f'<path d="M{x-h*.082:.0f} {y:.0f} Q{x} {y+h*.022:.0f} {x+h*.084:.0f} {y:.0f} L{x+h*.085:.0f} {y+h*.024:.0f} Q{x} {y+h*.046:.0f} {x-h*.084:.0f} {y+h*.024:.0f}Z" fill="{cc}" stroke="{OL}" stroke-width="2"/>'
        o+=f'<path d="M{x+h*(.02+k*.014):.0f} {y+h*.03:.0f} q8 {h*.05:.0f} -4 {h*.1:.0f} l{h*.016:.0f} 0 q8 {-h*.05:.0f} 2 {-h*.1:.0f}Z" fill="{cc}"/>'
    return o

# ---------- ท้องฟ้าและฉากหลัง ----------
def sky(W,hy,moon=.84):
    r=random.Random(5);mx,my=W*moon,hy*.2
    o=f'<rect width="{W}" height="{hy+40}" fill="#080a1a"/>'+''.join(f'<circle cx="{r.randint(0,W)}" cy="{r.randint(0,int(hy*.6))}" r="{r.choice([1.4,1.9,2.4])}" fill="#fff" opacity="{r.uniform(.25,.75):.2f}"/>' for _ in range(int(W/16)))
    if moon: o+=f'<circle cx="{mx:.0f}" cy="{my:.0f}" r="160" fill="url(#mglow)"/><circle cx="{mx:.0f}" cy="{my:.0f}" r="40" fill="#d9dcc4"/><circle cx="{mx-12:.0f}" cy="{my-8:.0f}" r="8" fill="#c5c8ae"/><circle cx="{mx+13:.0f}" cy="{my+11:.0f}" r="6" fill="#c5c8ae"/>'
    return o
def hills(W,hy): return f'<path d="M0 {hy} L0 {hy-90} Q{W*.14:.0f} {hy-190} {W*.3:.0f} {hy-110} T{W*.62:.0f} {hy-130} T{W} {hy-100} L{W} {hy}Z" fill="#0e1228"/>'
def treeline(W,b,s=1,seed=2):
    r=random.Random(seed);o='';x=-40;k=0
    while x<W+80:
        o+=yang(x,b,r.randint(330,450)*s,FAR,r) if k%4!=2 else tan(x,b,r.randint(300,360)*s,FAR);x+=r.randint(95,150)*s;k+=1
    x=20;k=0
    while x<W+80:
        o+=(bamboo(x,b+6,r.randint(210,270)*s,MID,r) if k%2==0 else banana(x,b+6,r.randint(170,215)*s,MID));x+=r.randint(170,250)*s;k+=1
    return o

# ---------- รถ ----------
def car_side(x,y,s,beam=True,driver=True,dark=False,rear=None):
    """ด้านขวาของรถหันหาคนดู หน้ารถไปทางขวา คนขับ (พวงมาลัยขวา) อยู่บานหน้าฝั่งคนดู"""
    g=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="20" rx="275" ry="16" fill="#000" opacity=".55"/>'
    if beam: g+='<defs><linearGradient id="bs" x1="0" x2="1"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".42"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></linearGradient></defs><path d="M250 -96 L900 -150 L900 22 L330 22 L250 -72Z" fill="url(#bs)"/><ellipse cx="560" cy="16" rx="270" ry="17" fill="#ffe9a8" opacity=".16"/>'
    g+=f'<path d="M-258 -34 L-258 -112 Q-256 -134 -232 -138 L-168 -146 L-104 -216 Q-92 -228 -72 -228 L72 -228 Q92 -228 106 -214 L170 -146 L232 -132 Q256 -126 256 -100 L256 -34Z" fill="#8a3b3b" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
    g+=f'<path id="w" d="M-92 -204 L-144 -148 L-12 -148 L-12 -204Z" fill="#1b2438"/><path d="M4 -204 L4 -148 L144 -148 L90 -204Z" fill="#1b2438"/>'
    if rear: g+=f'<g transform="translate(-62,-172) scale(.24)"><path d="M-100 110 Q-120 -100 0 -104 Q120 -100 100 110Z" fill="#14101c"/><circle r="84" fill="#dfe2e8"/><circle cx="-34" cy="0" r="24" fill="#2a2a2f"/><circle cx="34" cy="0" r="24" fill="#2a2a2f"/><circle cx="-34" cy="4" r="9" fill="#e8222a"/><circle cx="34" cy="4" r="9" fill="#e8222a"/></g>'
    if driver: g+=f'<circle cx="52" cy="-172" r="24" fill="#c99b73"/><path d="M29 -182 A24 24 0 0 1 75 -182 Q54 -190 29 -182Z" fill="#1b1626"/><path d="M34 -148 Q52 -158 72 -148Z" fill="#3e6fa8"/><path d="M96 -170 L88 -148" stroke="#0c0d14" stroke-width="6" stroke-linecap="round"/>'
    g+=f'<path d="M-92 -204 L-144 -148 L-12 -148 L-12 -204Z M4 -204 L4 -148 L144 -148 L90 -204Z" fill="none" stroke="{OL}" stroke-width="6" stroke-linejoin="round"/><path d="M-4 -204 L-4 -50 M-150 -60 L-150 -140 M146 -146 L150 -60" stroke="#6b2a2c" stroke-width="4"/><rect x="-44" y="-128" width="28" height="8" rx="4" fill="#5c2325"/><rect x="104" y="-128" width="28" height="8" rx="4" fill="#5c2325"/><path d="M140 -158 q22 -6 22 12 l-20 2Z" fill="#6b2a2c" stroke="{OL}" stroke-width="4"/>'
    g+=f'<rect x="-262" y="-52" width="522" height="20" rx="9" fill="#2a2430" stroke="{OL}" stroke-width="5"/><rect x="234" y="-108" width="24" height="26" rx="6" fill="{"#5d5a50" if dark else "#fff0b8"}" stroke="{OL}" stroke-width="3"/><rect x="-260" y="-112" width="18" height="30" rx="5" fill="{"#4c1519" if dark else "#e0323a"}" stroke="{OL}" stroke-width="3"/>'
    for cx in(-158,158): g+=f'<circle cx="{cx}" cy="-28" r="46" fill="#0d0c16" stroke="{OL}" stroke-width="6"/><circle cx="{cx}" cy="-28" r="25" fill="#7d8296"/><circle cx="{cx}" cy="-28" r="8" fill="#3a3d4a"/>'+''.join(f'<line x1="{cx}" y1="-28" x2="{cx+23*math.cos(a):.0f}" y2="{-28+23*math.sin(a):.0f}" stroke="#4c5060" stroke-width="4"/>' for a in(.3,1.56,2.8,4.1,5.4))
    return g+'</g>'
def car_rear(x,y,s,lights=True):
    c='#e8333c' if lights else '#4c1519'
    g=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="4" rx="172" ry="16" fill="#000" opacity=".6"/><rect x="-142" y="-44" width="44" height="48" rx="10" fill="#0d0c16"/><rect x="98" y="-44" width="44" height="48" rx="10" fill="#0d0c16"/>'
    g+=f'<path d="M-152 -36 L-154 -112 Q-152 -138 -128 -142 L-98 -214 Q-92 -228 -74 -228 L74 -228 Q92 -228 98 -214 L128 -142 Q152 -138 154 -112 L152 -36 Q0 -24 -152 -36Z" fill="#8a3b3b" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/><path d="M-102 -148 L-80 -210 L80 -210 L102 -148Z" fill="#1b2438" stroke="{OL}" stroke-width="5"/>'
    g+=f'<circle cx="44" cy="-176" r="19" fill="#1b1626"/><rect x="26" y="-160" width="36" height="12" rx="5" fill="#0c0f1b"/><rect x="-62" y="-166" width="36" height="18" rx="6" fill="#0c0f1b"/>'
    if lights: g+=f'<circle cx="-126" cy="-104" r="70" fill="#ff3b3b" opacity=".13"/><circle cx="126" cy="-104" r="70" fill="#ff3b3b" opacity=".13"/>'
    g+=f'<rect x="-148" y="-120" width="50" height="30" rx="8" fill="{c}" stroke="{OL}" stroke-width="4"/><rect x="98" y="-120" width="50" height="30" rx="8" fill="{c}" stroke="{OL}" stroke-width="4"/><rect x="-156" y="-62" width="312" height="26" rx="10" fill="#2a2430" stroke="{OL}" stroke-width="5"/>'
    return g+f'<rect x="-46" y="-108" width="92" height="42" rx="4" fill="#eef0f2" stroke="{OL}" stroke-width="3"/><text x="0" y="-85" text-anchor="middle" font-size="22" {F} fill="#15131c">กก 0000</text><text x="0" y="-71" text-anchor="middle" font-size="12" {F} fill="#15131c">เชียงใหม่</text></g>'

# ---------- ช็อต ----------
def _persp(W,H,hy,kl,kc,kr,seed,lit=True,cx=None):
    """ถนนลู่เข้าจุดรวมสายตา: ขอบซ้าย cx-kl*t, เส้นกลาง cx+kc*t, ขอบขวา cx+kr*t"""
    cx=cx or W/2;B=H-hy;r=random.Random(seed)
    o=sky(W,hy,.7)+hills(W,hy)+f'<rect y="{hy}" width="{W}" height="{H-hy}" fill="#10141a"/>'
    X=lambda k,t:cx+k*t
    # ต้นไม้สองข้างไล่จากไกลมาใกล้
    for i,t in enumerate((14,24,38,58,86,126,180,250)):
        h=60+t*3.1
        for sd,k in((-1,-kl),(1,kr)):
            x=X(k,t)+sd*(t*.55+16+r.uniform(0,t*.3));c=FAR if t<40 else MID if t<120 else NEAR;q=(i+(sd>0))%4;b=hy+t+2
            o+=yang(x,b,h*1.15,c,r) if q in(0,2) else bamboo(x,b,h*.72,c,r) if q==1 else banana(x,b,h*.5,c)
    o+=f'<polygon points="{X(-kl,0)-3:.0f},{hy} {X(kr,0)+3:.0f},{hy} {X(kr,B)+B*.22:.0f},{H} {X(-kl,B)-B*.22:.0f},{H}" fill="#241f1d"/><polygon points="{cx-2},{hy} {cx+2},{hy} {X(kr,B):.0f},{H} {X(-kl,B):.0f},{H}" fill="#23252f"/>'
    if lit: o+=f'<defs><radialGradient id="lp" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".34"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient></defs><ellipse cx="{X((kc-kl)/2,B*.36):.0f}" cy="{hy+B*.33:.0f}" rx="{B*.62:.0f}" ry="{B*.30:.0f}" fill="url(#lp)"/>'
    e=.022
    for k in(-kl+.06,kr-.06): o+=f'<polygon points="{cx},{hy} {X(k+e,B):.0f},{H} {X(k-e,B):.0f},{H}" fill="#cfd0cc" opacity=".55"/>'
    t=7.
    while t<B: t2=t*1.32;o+=f'<polygon points="{X(kc-e,t):.1f},{hy+t:.1f} {X(kc+e,t):.1f},{hy+t:.1f} {X(kc+e,t2):.1f},{hy+t2:.1f} {X(kc-e,t2):.1f},{hy+t2:.1f}" fill="#d8a92e" opacity=".85"/>';t=t2*1.42
    pts=[]
    for t in(20,46,104,236):
        x=X(-kl,t)-t*.30-6;h=t*2.6+26;o+=pole(x,hy+t,h);pts.append((x,hy+t-h+h*.03))
    pts=[(cx-4,hy-14)]+pts+[(-60,pts[-1][1]-B*.55)]
    for d in(-1,0,1):
        o+='<path d="M'+' '.join(('' if i==0 else 'Q%.0f %.0f '%((pts[i-1][0]+p[0])/2,(pts[i-1][1]+p[1])/2+6+i*3))+'%.0f %.0f'%(p[0]+d*i*7,p[1]) for i,p in enumerate(pts))+'" fill="none" stroke="#1c2136" stroke-width="2.4"/>'
    for t in(62,150): o+=guide(X(-kl,t)-t*.13,hy+t,t/150)
    return o
def drive(w,sc):
    W,H=_dim(w);hy=500 if w else 880;k=1.55 if w else .92;B=H-hy
    o=_persp(W,H,hy,k,0,k,3);y=850 if w else 1400;t=y-hy
    return o+car_rear(W/2-k*t/2,y,k*t*.72/310)
def pov(w,sc):
    W,H=_dim(w);hy=440 if w else 800;k=.95;lit=sc.get('lights',True)
    o=_persp(W,H,hy,k,k,k*3,11,lit);L=_l(sc)
    if L:
        t=(300 if L.get('near') else 205) if w else (330 if L.get('near') else 220);lane=2*k*t
        o+=ts.lady(W/2-k*t-t*.30,hy+t,lane*.56/440,L.get('face','ghost'))
    if not lit: o+=f'<rect width="{W}" height="{H}" fill="#02030a" opacity=".5"/>'
    # แผงหน้าปัด เสากระจก พวงมาลัยอยู่ขวา กระจกมองหลังแขวนพวงมาลัย
    dy=790 if w else 1330;wx,wy,wr=(1330,1010,250) if w else (760,1560,230);C='#12121b'
    o+=f'<path d="M0 {dy+50} Q{W/2} {dy-50} {W} {dy+30} L{W} {H} L0 {H}Z" fill="{C}" stroke="{OL}" stroke-width="8"/><path d="M0 0 L{W*.05:.0f} 0 L0 {H*.32:.0f}Z M{W} 0 L{W*.95:.0f} 0 L{W} {H*.32:.0f}Z" fill="{C}"/><rect width="{W}" height="26" fill="{C}"/>'
    o+=f'<path d="M{wx-150} {dy+34} Q{wx} {dy-62} {wx+150} {dy+34}Z" fill="#1b1c28" stroke="{OL}" stroke-width="5"/>'+(f'<circle cx="{wx-52}" cy="{dy+4}" r="22" fill="#0b1016" stroke="#7fd6b0" stroke-width="3"/><circle cx="{wx+52}" cy="{dy+4}" r="22" fill="#0b1016" stroke="#7fd6b0" stroke-width="3"/><line x1="{wx-52}" y1="{dy+4}" x2="{wx-40}" y2="{dy-10}" stroke="#ff7a4d" stroke-width="4"/><line x1="{wx+52}" y1="{dy+4}" x2="{wx+40}" y2="{dy-8}" stroke="#ff7a4d" stroke-width="4"/>' if lit else '')
    o+=f'<circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="{OL}" stroke-width="46"/><circle cx="{wx}" cy="{wy}" r="{wr}" fill="none" stroke="#2c2c3a" stroke-width="32"/>'
    mx,my=(W/2,92) if w else (W/2,150)
    o+=f'<rect x="{mx-6}" y="0" width="12" height="{my-30}" fill="{C}"/>'+garland(mx,my+34,1)+f'<rect x="{mx-150}" y="{my-40}" width="300" height="80" rx="30" fill="#1a2032" stroke="{OL}" stroke-width="12"/><path d="M{mx-110} {my+14} L{mx-60} {my-24}" stroke="#2d3650" stroke-width="10" stroke-linecap="round"/>'
    return o
def garland(x,y,s):  # พวงมาลัยดอกมะลิ
    o=f'<g transform="translate({x},{y}) scale({s})"><line x1="0" y1="-6" x2="0" y2="18" stroke="#c9b48a" stroke-width="3"/>'
    o+=''.join(f'<circle cx="{30*math.sin(a/14*2*math.pi):.0f}" cy="{52-36*math.cos(a/14*2*math.pi):.0f}" r="9" fill="#f1eee0" stroke="#b9b49c" stroke-width="1.5"/>' for a in range(14))
    return o+'<circle cx="0" cy="92" r="11" fill="#d8323c"/>'+''.join(f'<line x1="{k*7}" y1="100" x2="{k*10}" y2="134" stroke="#f1eee0" stroke-width="6" stroke-linecap="round"/>' for k in(-1,0,1))+'</g>'
def _side(w):
    """ถนนขนานหน้าจอ รถวิ่งไปทางขวาจึงอยู่เลนไกล (ชิดซ้าย) ไหล่ทางซ้ายอยู่ด้านหลังรถ"""
    W,H=_dim(w);rt,rb=(640,930) if w else (1120,1440);r=random.Random(8);s=1 if w else 1.25
    o=sky(W,rt-30)+hills(W,rt-30)+f'<rect y="{rt-50}" width="{W}" height="{H-rt+50}" fill="#12171a"/>'+treeline(W,rt-34,s)
    xs=(330,1000,1670) if w else (190,900)
    ph=430*s;o+=''.join(pole(x,rt-22,ph) for x in xs)
    for d in(0,1,2):
        y=rt-22-ph+14+d*3;pp=[-xs[1]+xs[0]*2 if 0 else xs[0]-670]+list(xs)+[xs[-1]+670];o+='<path d="M'+f'{pp[0]} {y} '+' '.join(f'Q{(a+b)/2} {y+52+d*9} {b} {y}' for a,b in zip(pp,pp[1:]))+'" fill="none" stroke="#1f2540" stroke-width="2.6"/>'
    o+=grass(0,W,rt-24,30,'#151d22',r)+f'<rect y="{rt-26}" width="{W}" height="30" fill="#2b2522"/><rect y="{rt}" width="{W}" height="{rb-rt}" fill="#23252f"/><rect y="{rt+12}" width="{W}" height="7" fill="#cfd0cc" opacity=".55"/><rect y="{rb-22}" width="{W}" height="9" fill="#cfd0cc" opacity=".55"/>'
    my=rt+(rb-rt)*.56;o+=''.join(f'<rect x="{x}" y="{my:.0f}" width="120" height="10" fill="#d8a92e" opacity=".85"/>' for x in range(-40,W,250))
    o+=f'<rect y="{rb}" width="{W}" height="{H-rb}" fill="#0d1114"/>'+grass(0,W,rb+16,34,'#11181b',r)
    return o,W,H,rt,rb
def passing(w,sc):
    o,W,H,rt,rb=_side(w);cs=1.35 if w else 1.05
    o+=kmstone(W*.13,rt-6,.8 if w else .72)+guide(W*.62,rt-6,1)+guide(W*.93,rt-6,1)
    L=_l(sc)
    if L: o+=ts.lady(W*.80,rt-4,cs*.57,L.get('face','ghost'))
    return o+car_side(W*(.36 if L else .42),rt+(rb-rt)*.42,cs,sc.get('lights',True),True,not sc.get('lights',True),sc.get('rear'))
def shrine_shot(w,sc):
    o,W,H,rt,rb=_side(w);cs=1.2 if w else .95;tx=W*(.70 if w else .66)
    o+=bigtree(tx,rt-8,620 if w else 900)+shrine(tx-(310 if w else 330),rt-6,.95 if w else .9)
    if sc.get('car',True): o+=car_side(W*(.20 if w else .16),rt+(rb-rt)*.42,cs)
    return o
def talk(w,sc):
    W,H=_dim(w);g=800 if w else 1330
    o=sky(W,g-60)+hills(W,g-60)+f'<rect y="{g-80}" width="{W}" height="{H}" fill="#12171a"/>'+treeline(W,g-60,1.25 if w else 1.4,4)
    o+=grass(0,W,g-44,40,'#151d22',random.Random(3))+f'<rect y="{g-46}" width="{W}" height="60" fill="#2b2522"/><rect y="{g+14}" width="{W}" height="{H}" fill="#23252f"/><rect y="{g+30}" width="{W}" height="9" fill="#cfd0cc" opacity=".55"/>'
    s=1.25 if w else 1.15;o+=car_side(W*(.08 if w else -.06),g+(40 if w else 34),s/.57*.92,sc.get('lights',True),False)
    o+=ts.hero(W*(.42 if w else .36),g+(60 if w else 80),s,sc.get('hero','shock'))
    L=_l(sc)
    if L and sc.get('boy'): o+=ts.lady(W*(.84 if w else .86),g-6,s*.8,L.get('face','ghostsoft'),.8)
    elif L: o+=ts.lady(W*(.72 if w else .77),g+(0 if w else 10),s,L.get('face','ghostsoft'))
    if sc.get('boy'): o+=ts.hero(W*(.64 if w else .68),g+(70 if w else 90),s,sc['boy'] if isinstance(sc['boy'],str) else 'shock').replace('#3e6fa8','#5b7f43').replace('#1b1626','#4a2f22')
    return o
def cabin(w,sc):
    """มองจากหน้ารถเข้าไป คนขับพวงมาลัยขวาจึงอยู่ซ้ายของภาพ"""
    W,H=_dim(w);lit=sc.get('lights',True);C='#181722'
    hx,hyy,hs=(620,1165,1.5) if w else (350,1600,1.62);px=1300 if w else 880;top=120 if w else 500
    rwx,rwy,rww,rwh=(W/2-330,top+90,660,200) if w else (W/2-290,top+110,580,190)
    o=f'<rect width="{W}" height="{H}" fill="#0d0d15"/><path d="M{W*.03:.0f} {H} L{W*.14:.0f} {top} Q{W/2} {top-50} {W*.86:.0f} {top} L{W*.97:.0f} {H}Z" fill="{C}" stroke="{OL}" stroke-width="8"/>'
    o+=f'<clipPath id="rw"><rect x="{rwx}" y="{rwy}" width="{rww}" height="{rwh}" rx="46"/></clipPath><g clip-path="url(#rw)"><rect x="{rwx}" y="{rwy}" width="{rww}" height="{rwh}" fill="#0b1024"/>'+''.join((yang if i%2 else bamboo)(rwx+i*85,rwy+rwh+20,190,FAR,random.Random(i)) for i in range(9))+f'</g><rect x="{rwx}" y="{rwy}" width="{rww}" height="{rwh}" rx="46" fill="none" stroke="{OL}" stroke-width="9"/>'
    by=rwy+rwh+(46 if w else 60)
    seat='#2c2836'
    o+=f'<rect x="{W*.17:.0f}" y="{by}" width="{W*.66:.0f}" height="{H}" rx="50" fill="#231f2c" stroke="{OL}" stroke-width="7"/>'
    L=_l(sc)
    if L: o+=ts.lady(W/2+(0 if w else 45),by+(560 if w else 640),1.12 if w else 1.3,L.get('face','ghost'))
    for x in(hx,px): o+=f'<rect x="{x-92*hs/1.4:.0f}" y="{hyy-500*hs:.0f}" width="{184*hs/1.4:.0f}" height="{120*hs:.0f}" rx="36" fill="{seat}" stroke="{OL}" stroke-width="7"/>' if x==px else ''
    o+=f'<rect x="{px-165*hs/1.4:.0f}" y="{hyy-365*hs:.0f}" width="{330*hs/1.4:.0f}" height="{H}" rx="60" fill="{seat}" stroke="{OL}" stroke-width="7"/><rect x="{hx-165*hs/1.4:.0f}" y="{hyy-270*hs:.0f}" width="{330*hs/1.4:.0f}" height="{H}" rx="60" fill="{seat}" stroke="{OL}" stroke-width="7"/>'
    o+=ts.hero(hx,hyy,hs,sc.get('hero','sleepy'))
    o+=f'<path d="M{hx-86*hs:.0f} {hyy-228*hs:.0f} Q{hx} {hyy-215*hs:.0f} {hx+60*hs:.0f} {hyy-100*hs:.0f}" fill="none" stroke="#0f0e16" stroke-width="20"/>'
    dy=930 if w else 1430
    o+=f'<ellipse cx="{hx}" cy="{dy+20}" rx="{150*hs:.0f}" ry="{70*hs:.0f}" fill="none" stroke="{OL}" stroke-width="34"/><ellipse cx="{hx}" cy="{dy+20}" rx="{150*hs:.0f}" ry="{70*hs:.0f}" fill="none" stroke="#343344" stroke-width="22"/>'
    for sg in(-1,1): o+=f'<circle cx="{hx+sg*128*hs:.0f}" cy="{dy-20*hs:.0f}" r="{17*hs:.0f}" fill="#e9b88c" stroke="{OL}" stroke-width="6"/>'
    o+=f'<path d="M0 {dy+64} Q{W/2} {dy+6} {W} {dy+64} L{W} {H} L0 {H}Z" fill="#101018" stroke="{OL}" stroke-width="8"/>'
    o+=garland(W/2,top+34,.95)
    return o+('' if lit else f'<rect width="{W}" height="{H}" fill="#02030a" opacity=".26"/>')
def mirror(w,sc):
    W,H=_dim(w);mw,mh=(1240,480) if w else (960,430);cx,cy=W/2,(420 if w else 860);x,y=cx-mw/2,cy-mh/2;L=_l(sc)
    o=f'<rect width="{W}" height="{H}" fill="#07070d"/><rect x="{cx-14}" y="0" width="28" height="{y+20:.0f}" fill="#1a1a24" stroke="{OL}" stroke-width="5"/>'+garland(cx-mw*.34,cy+mh/2+6,1.5)
    o+=f'<clipPath id="mr"><rect x="{x}" y="{y}" width="{mw}" height="{mh}" rx="90"/></clipPath><g clip-path="url(#mr)"><rect x="{x}" y="{y}" width="{mw}" height="{mh}" fill="#141322"/><rect x="{x+mw*.12}" y="{y+18}" width="{mw*.76}" height="{mh*.42}" rx="30" fill="#0c1228"/>'+''.join(yang(x+mw*.16+i*110,y+mh*.46,200,FAR,random.Random(i)) for i in range(9))
    o+=f'<rect x="{x+20}" y="{y+mh*.52}" width="{mw-40}" height="{mh}" rx="50" fill="#262230" stroke="{OL}" stroke-width="7"/>'
    if L: o+=ts.lady(cx,cy+335*1.42+18,1.42,L.get('face','ghost'))
    o+=f'<path d="M{x+90} {y+mh} L{x+290} {y} L{x+350} {y} L{x+150} {y+mh}Z" fill="#fff" opacity=".045"/></g><rect x="{x}" y="{y}" width="{mw}" height="{mh}" rx="90" fill="none" stroke="{OL}" stroke-width="34"/><rect x="{x}" y="{y}" width="{mw}" height="{mh}" rx="90" fill="none" stroke="#2b2b38" stroke-width="20"/>'
    return o
def close(w,sc):
    W,H=_dim(w);b=H*.72;o=f'<rect width="{W}" height="{H}" fill="#07091a"/>'+treeline(W,b,1.5,6)+f'<rect y="{b-10:.0f}" width="{W}" height="{H}" fill="#0a0d14"/><rect width="{W}" height="{H}" fill="#05060f" opacity=".45"/>'
    x,y,s=(W/2,470+335*2.35,2.35) if w else (540,1990,3.1)
    L=_l(sc);return o+(ts.lady(x,y,s,L.get('face','ghost')) if L else ts.hero(x,y,s,sc.get('hero','shock')))
def _desk(w):
    W,H=_dim(w);return f'<rect width="{W}" height="{H}" fill="#1a1512"/>'+''.join(f'<rect y="{y}" width="{W}" height="5" fill="#120e0c"/>' for y in range(0,H,135))+f'<ellipse cx="{W/2}" cy="{H*.42:.0f}" rx="{W*.55:.0f}" ry="{H*.42:.0f}" fill="#ffe9a8" opacity=".08"/>',W,H
def photo(w,sc):
    """รูปถ่ายเก่า ผู้หญิงตอนยังมีชีวิตยืนข้างรถคันเดิม"""
    o,W,H=_desk(w);cx,cy,s=(960,455,1.0) if w else (540,850,1.12)
    o+=f'<g transform="translate({cx},{cy}) rotate(-4) scale({s})"><rect x="-430" y="-360" width="860" height="730" fill="#000" opacity=".45" transform="translate(14,18)"/><rect x="-430" y="-360" width="860" height="730" fill="#e9e0c8" stroke="{OL}" stroke-width="5"/><clipPath id="ph"><rect x="-390" y="-320" width="780" height="560"/></clipPath><g clip-path="url(#ph)"><rect x="-390" y="-320" width="780" height="560" fill="#c9b98a"/><path d="M-390 40 Q-200 -40 0 20 T390 0 L390 240 L-390 240Z" fill="#8f8a52"/>'
    r=random.Random(3);o+=''.join(yang(x,60,320,'#6f7345',r) for x in(-330,-190,300,370))+banana(190,70,190,'#7c8048','#5f6338')+'<rect x="-390" y="150" width="780" height="100" fill="#8d8270"/>'
    o+=car_side(-90,190,.86,False,False)+ts.lady(255,205,.62,'smile')
    o+=f'<rect x="-390" y="-320" width="780" height="560" fill="#7a4a18" opacity=".2"/></g><path d="M-430 -250 L-300 -360 M330 370 L430 270" stroke="#b9ab86" stroke-width="4"/></g>'
    return o
def book(w,sc):
    """เล่มทะเบียนรถ เปิดหน้ารายชื่อเจ้าของ"""
    o,W,H=_desk(w);cx,cy,s=(960,450,1.0) if w else (540,850,1.0);nm=sc.get('name','')
    t=lambda x,y,z,c,tx,a='start':f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" {F} fill="{c}">{tx}</text>'
    o+=f'<g transform="translate({cx},{cy}) rotate(2) scale({s})"><rect x="-460" y="-350" width="920" height="720" rx="14" fill="#000" opacity=".5" transform="translate(14,18)"/><rect x="-460" y="-350" width="920" height="720" rx="14" fill="#27508c" stroke="{OL}" stroke-width="6"/><rect x="-436" y="-328" width="872" height="676" fill="#eef1ea"/>'
    o+=t(0,-262,46,'#1c2f52','รายการเจ้าของรถ','middle')+''.join(f'<line x1="-400" y1="{y}" x2="400" y2="{y}" stroke="#9fb0c4" stroke-width="3"/>' for y in(-225,-150,-20,110,240))+t(-385,-175,34,'#54627a','ทะเบียน กก 0000 เชียงใหม่')
    o+=t(-385,-95,32,'#54627a','เจ้าของลำดับที่ 1')+(t(-385,-38,48,'#1b1b26',nm) if nm else '<rect x="-385" y="-80" width="420" height="46" rx="8" fill="#1b1b26" opacity=".16"/>')+t(-385,38,32,'#54627a','เจ้าของลำดับที่ 2')+t(-385,92,42,'#1b1b26','เต็นท์รถมือสอง')
    if nm: o+=f'<ellipse cx="-325" cy="-52" rx="105" ry="36" fill="none" stroke="#d3202b" stroke-width="8"/>'
    return o+'</g>'
def call(w,sc):
    """หน้าจอโทรศัพท์กำลังโทร"""
    o,W,H=_desk(w);cx,cy,s=(960,440,.92) if w else (540,820,1.3);n=sc.get('name','เพื่อน')
    t=lambda y,z,c,tx:f'<text x="0" y="{y}" font-size="{z}" text-anchor="middle" {F} fill="{c}">{tx}</text>'
    o+=f'<ellipse cx="{cx}" cy="{cy}" rx="520" ry="560" fill="#5fb3ff" opacity=".07"/><g transform="translate({cx},{cy}) scale({s})"><rect x="-215" y="-440" width="430" height="880" rx="54" fill="#0c1018" stroke="{OL}" stroke-width="10"/><rect x="-196" y="-421" width="392" height="842" rx="40" fill="#16243a"/>'
    o+=f'<circle cx="0" cy="-190" r="92" fill="#e9b88c" stroke="{OL}" stroke-width="6"/><path d="M-90 -200 Q-84 -290 0 -288 Q84 -290 90 -200 Q40 -240 0 -238 Q-40 -240 -90 -200Z" fill="#2a2030"/><circle cx="-32" cy="-184" r="8" fill="{OL}"/><circle cx="32" cy="-184" r="8" fill="{OL}"/><line x1="-14" y1="-146" x2="14" y2="-146" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
    return o+t(-40,62,'#fff',n)+t(20,34,'#9fc3e8',sc.get('status','กำลังโทร...'))+f'<circle cx="0" cy="300" r="58" fill="#d3303a"/><path d="M-30 310 Q0 282 30 310" fill="none" stroke="#fff" stroke-width="15" stroke-linecap="round"/></g>'
SHOTS={'drive':drive,'pass':passing,'pov':pov,'cabin':cabin,'mirror':mirror,'shrine':shrine_shot,'talk':talk,'close':close,'photo':photo,'book':book,'call':call}
