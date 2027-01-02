"""ฉากช่อง ปลากินยัง: ผิวน้ำผ่าครึ่งเห็นใต้น้ำ กบยาง ปลาชะโด และเจ๋งชุดตกปลา (who='angler')
f_cut  act: miss graze pop follow weight swim hook fry guard orphan   f_lure act: squish trim bend   f_host   f_catch
ข้อมูลที่ภาพต้องถูก: กบยางลอยน้ำ ขาอยู่ท้าย ตะขอคู่แนบสองข้างปลายชี้ขึ้น สายผูกที่จมูก  ชะโดโตเต็มวัยมีแถบดำยาวข้างตัว ลูกปลาตัวแดง"""
import math,random
import numpy as np,cv2
import motion as M
from motion import Sp,put,T,mul,ease,wob,TAU,D
K='#10131c'
G='''<defs><linearGradient id="dsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2fa8e0"/><stop offset="1" stop-color="#d3f3ee"/></linearGradient><linearGradient id="dwat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3fb3a4"/><stop offset=".45" stop-color="#1b7f80"/><stop offset="1" stop-color="#0a3d4c"/></linearGradient>
<linearGradient id="chd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#23352f"/><stop offset=".42" stop-color="#4a6a50"/><stop offset=".6" stop-color="#d9d6b4"/><stop offset="1" stop-color="#fffbe8"/></linearGradient><linearGradient id="frg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fae3a"/><stop offset=".55" stop-color="#86cf4d"/><stop offset=".62" stop-color="#f7f0c2"/><stop offset="1" stop-color="#fffbe6"/></linearGradient>
<linearGradient id="wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98f55"/><stop offset="1" stop-color="#8e5a2c"/></linearGradient><linearGradient id="ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eafff4" stop-opacity=".34"/><stop offset="1" stop-color="#eafff4" stop-opacity="0"/></linearGradient></defs>'''
S_=lambda q,W,H,ox=0,oy=0:Sp(G+q,W,H,ox,oy)

# ---------- ปลาชะโด หัวหันขวา ยาวราว 800 หน่วย (0,0)=กลางตัว ----------
def chado(op):
    st=f'stroke="{K}" stroke-linejoin="round"'
    o=f'<path d="M-330 -34 Q-440 -112 -474 -66 Q-452 0 -482 66 Q-432 104 -330 36Z" fill="#2f443b" {st} stroke-width="9"/>'+''.join(f'<path d="M-350 {y*.35:.0f} L-462 {y}" stroke="{K}" stroke-width="4" opacity=".45"/>' for y in(-56,-28,0,28,56))
    o+=f'<path d="M100 -92 Q-60 -168 -300 -74 L-322 -30 L90 -60Z" fill="#3a5347" {st} stroke-width="9"/>'+''.join(f'<path d="M{x} -{70+34*math.cos((x+80)/190):.0f} l-14 -30" stroke="{K}" stroke-width="4" opacity=".5"/>' for x in range(-270,90,36))
    o+=f'<path d="M-60 84 Q-180 138 -300 62 L-310 36 L-60 60Z" fill="#7f9068" {st} stroke-width="9"/>'
    jaw='M330 -66 Q262 -30 214 -4 Q240 30 300 60' if op else 'M356 -4 Q300 4 268 14 L356 8'
    o+=(f'<path d="M330 -66 Q230 -112 90 -98 Q-160 -96 -350 -36 L-350 38 Q-160 104 80 100 Q200 98 268 78 L300 60 Q240 30 214 -4 Q262 -30 330 -66Z" fill="url(#chd)" {st} stroke-width="11"/>' if op else f'<path d="M358 0 Q330 -56 230 -84 Q160 -104 90 -98 Q-160 -96 -350 -36 L-350 38 Q-160 104 80 100 Q220 98 300 62 Q346 40 358 0Z" fill="url(#chd)" {st} stroke-width="11"/>')
    # แถบดำยาวข้างตัว ขอบไม่เรียบ
    p=[];n=34
    for i in range(n+1): x=130-i*475/n;p.append((x,-2-13*abs(math.sin(i*1.7))-10+ (6 if i%3 else 0)))
    for i in range(n,-1,-1): x=130-i*475/n;p.append((x,8+14*abs(math.sin(i*2.1+1))+8))
    o+='<path d="M'+' L'.join(f'{x:.0f} {y:.0f}' for x,y in p)+f'Z" fill="#141c1a" stroke="#141c1a" stroke-width="5" stroke-linejoin="round"/><path d="M160 -2 Q190 -8 {"206 -6" if op else "214 -14"}" stroke="#141c1a" stroke-width="16" stroke-linecap="round" fill="none"/>'
    r=random.Random(4);o+=''.join(f'<circle cx="{r.randint(-300,120)}" cy="{r.randint(-66,-30)}" r="{r.choice((4,6,8))}" fill="#16221d" opacity=".55"/>' for _ in range(26))
    if op:
        o+=f'<path d="M322 -62 Q256 -34 214 -4 Q240 30 296 58 Q222 46 176 -2 Q214 -46 322 -62Z" fill="#c4434e" {st} stroke-width="6"/>'
        o+=''.join(f'<path d="M{x} {y} l-5 {17*d} l-10 {-13*d}Z" fill="#fff"/>' for x,y,d in((300,-58,1),(274,-49,1),(250,-38,1),(282,50,-1),(258,38,-1),(238,24,-1)))
    else: o+=f'<path d="M356 6 Q300 10 246 26" fill="none" stroke="{K}" stroke-width="8" stroke-linecap="round"/>'
    o+=f'<path d="M120 -88 Q84 0 116 92" fill="none" stroke="{K}" stroke-width="7" opacity=".6"/><path d="M96 30 Q24 28 10 68 Q46 88 98 64Z" fill="#7f9068" {st} stroke-width="7"/>'
    return o+f'<circle cx="{206 if op else 226}" cy="{-60 if op else -44}" r="22" fill="#ffd23a" stroke="{K}" stroke-width="7"/><circle cx="{211 if op else 231}" cy="{-60 if op else -44}" r="10" fill="{K}"/><circle cx="{215 if op else 235}" cy="{-65 if op else -49}" r="4" fill="#fff"/>'
def other(op=0):
    """ปลาทั่วไปที่เข้ามากินลูกปลา หัวหันขวา ยาวราว 520 หน่วย"""
    st=f'stroke="{K}" stroke-linejoin="round"'
    return (f'<path d="M-200 -10 Q-290 -96 -316 -70 Q-290 0 -320 74 Q-290 92 -200 18Z" fill="#7c8f97" {st} stroke-width="9"/><path d="M-120 -96 Q-10 -178 120 -96 L110 -70 L-110 -70Z" fill="#6d8089" {st} stroke-width="9"/><path d="M-70 96 Q-20 150 50 100Z" fill="#7c8f97" {st} stroke-width="9"/>'
      f'<path d="M244 4 Q190 -110 20 -116 Q-140 -100 -214 -22 L-214 24 Q-140 104 20 112 Q190 104 244 4Z" fill="#aebdc3" {st} stroke-width="11"/><path d="M-200 10 Q0 40 236 14 Q180 96 20 104 Q-130 98 -200 10Z" fill="#e8eef0"/><path d="M118 -92 Q86 0 118 90" fill="none" stroke="{K}" stroke-width="7" opacity=".6"/>'
      +''.join(f'<path d="M{x} {y} q14 12 0 24" fill="none" stroke="{K}" stroke-width="4" opacity=".28"/>' for x in range(-150,90,44) for y in(-62,-24,14))+f'<path d="M240 14 Q212 30 186 26" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"/><circle cx="170" cy="-26" r="23" fill="#fff" stroke="{K}" stroke-width="7"/><circle cx="177" cy="-24" r="11" fill="{K}"/><path d="M142 -58 L196 -44" stroke="{K}" stroke-width="9" stroke-linecap="round"/>')
class Chado:
    def __init__(s,k,art=None):
        s.k=k;s.w,s.h=int(1080*k),int(420*k);g=lambda q:M.raster(G+f'<g transform="translate({540*k},{210*k}) scale({k})">{q}</g>',s.w,s.h);s.im=[]
        for op in(0,1): a=g(art(op) if art else chado(op));al=a[...,3:4].astype(np.uint16);s.im.append(np.dstack([(a[...,:3]*al//255).astype(np.uint8),a[...,3]]))
        s.gx,s.gy=np.meshgrid(np.arange(s.w,dtype=np.float32),np.arange(s.h,dtype=np.float32));u=np.clip((760*k-s.gx)/(740*k),0,1);s.amp=(u**1.7*46*k).astype(np.float32);s.ph=(s.gx/(560*k)*TAU).astype(np.float32)
    def draw(s,F,x,y,rot=0.,op=0,ph=0.,wag=1.,flip=False,o=1.,sc=1.):
        """x,y = กลางตัว  ph = จังหวะหาง"""
        im=cv2.remap(s.im[op],s.gx,s.gy+s.amp*wag*np.sin(s.ph+ph),cv2.INTER_LINEAR)
        sp=Sp.__new__(Sp);sp.im=im;sp.x=sp.y=0;sp.solid=False;a=math.radians(rot);c,q=math.cos(a)*sc,math.sin(a)*sc;f=-1 if flip else 1
        A=np.array([[c*f,-q],[q*f,c]]);put(F,sp,np.column_stack([A,np.array([x,y])-A@(s.w/2,s.h/2)]),o)

# ---------- กบยาง หัวหันขวา ยาวตัวราว 200 หน่วย (0,0)=กลางตัว เส้นน้ำอยู่ราว y=+18 ----------
def legs(L=1.,seed=1):
    r=random.Random(seed);o=''
    for b in(-6,14):
        for i in range(9): e=r.uniform(-26,34);o+=f'<path d="M-84 {b} q{-40*L:.0f} {r.uniform(-8,8):.0f} {-(78+r.uniform(0,34))*L:.0f} {e*L:.0f}" fill="none" stroke="{r.choice(("#f0c02e","#3f8f2f","#ffe37a"))}" stroke-width="6" stroke-linecap="round"/>'
    return o
def hook(up=0.,back=True):
    """ตะขอคู่ใต้ท้อง ปลายงอขึ้นแนบข้างหลัง up = ง้างห่างตัว"""
    d=-26 if back else 0;return f'<path d="M50 40 L{-52+d*.4:.0f} 46 Q{-106+d*.3:.0f} 48 {-104+d*.3:.0f} {6-up*10:.0f} Q{-102+d*.2:.0f} {-34-up*22:.0f} {-56:.0f} {-40-up*30:.0f} l-4 14" fill="none" stroke="{K}" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/><path d="M50 40 L{-52+d*.4:.0f} 46 Q{-106+d*.3:.0f} 48 {-104+d*.3:.0f} {6-up*10:.0f} Q{-102+d*.2:.0f} {-34-up*22:.0f} {-56:.0f} {-40-up*30:.0f}" fill="none" stroke="#c3ccd6" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
def frogbody(sq=0.):
    t=-62+34*sq;b=52-8*sq
    return f'<path d="M112 2 Q84 {t:.0f} -6 {t-6:.0f} Q-86 {t+4:.0f} -92 6 Q-86 {b:.0f} 0 {b+2:.0f} Q84 {b-6:.0f} 112 2Z" fill="url(#frg)" stroke="{K}" stroke-width="8" stroke-linejoin="round"/><path d="M-60 {t+18:.0f} Q-10 {t+4:.0f} 40 {t+20:.0f}" stroke="#2c6e22" stroke-width="10" stroke-linecap="round" fill="none"/><circle cx="-40" cy="{t+40:.0f}" r="8" fill="#2c6e22"/><circle cx="4" cy="{t+38:.0f}" r="10" fill="#2c6e22"/><path d="M106 14 Q70 26 44 20" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round"/><circle cx="62" cy="{t+22:.0f}" r="19" fill="#ffe14a" stroke="{K}" stroke-width="7"/><circle cx="66" cy="{t+22:.0f}" r="8" fill="{K}"/><circle cx="120" cy="2" r="9" fill="none" stroke="#c3ccd6" stroke-width="6"/>'
def frog(L=1.): return legs(L)+frogbody()+hook()

# ---------- ทิวทัศน์กลางวัน ----------
def bank(W,hy,seed=2):
    r=random.Random(seed);o=''
    for col,h0,h1,st in(('#7fbf8e',70,120,95),('#4f9a6a',44,90,80)):
        x=-40
        while x<W+60: h=r.uniform(h0,h1);o+=f'<ellipse cx="{x:.0f}" cy="{hy:.0f}" rx="{r.uniform(70,110):.0f}" ry="{h:.0f}" fill="{col}"/>';x+=st*r.uniform(.6,1.1)
    for x in(W*.12,W*.2,W*.82): h=r.uniform(150,210);o+=f'<path d="M{x-5:.0f} {hy} L{x-3:.0f} {hy-h:.0f} L{x+3:.0f} {hy-h:.0f} L{x+5:.0f} {hy}Z" fill="#3f7a55"/>'+''.join(f'<path d="M{x:.0f} {hy-h:.0f} L{x+46*math.cos(a):.0f} {hy-h-46*math.sin(a)*.9:.0f} l{-9*math.sin(a):.0f} {-9*math.cos(a):.0f}Z" fill="#3f8a5a" stroke="#3f8a5a" stroke-width="7" stroke-linejoin="round"/>' for a in(-.5,-.1,.3,.7,1.1,1.6,2.1,2.5,2.9,3.3,3.6))   # ต้นตาล
    return o
def clouds(W,hy): return ''.join(f'<g transform="translate({W*x:.0f},{hy*y:.0f}) scale({s})" fill="#fff" opacity=".92"><ellipse rx="130" ry="30"/><circle cx="-40" cy="-22" r="38"/><circle cx="28" cy="-34" r="50"/></g>' for x,y,s in((.2,.3,1.1),(.72,.2,1.3),(1.1,.42,1.)))
def reeds(x,y,h,r,n=7,c=('#3f8f3f','#5cae4a','#2f7436')): return ''.join(f'<path d="M{x+q*13-5:.0f} {y} Q{x+q*13+e*.3:.0f} {y-hh*.6:.0f} {x+q*13+e:.0f} {y-hh:.0f} Q{x+q*13+e*.3+9:.0f} {y-hh*.5:.0f} {x+q*13+6:.0f} {y}Z" fill="{r.choice(c)}" stroke="#235a2c" stroke-width="3"/>' for q,e,hh in[(i-n/2,r.uniform(-60,60),h*r.uniform(.55,1.05)) for i in range(n)])
def cardsp(t,W,H,w,cx=None):
    from cover import tw
    z=min(62 if w else 60,W*(.6 if w else .84)/tw(t,1));b=tw(t,z)+76;y=150 if w else 300;cx=cx or W/2;cx=max(cx,b/2+60);return S_(f'<rect x="{cx-b/2:.0f}" y="{y-z*.98:.0f}" width="{b:.0f}" height="{z*1.62:.0f}" rx="26" fill="#ffe11a" stroke="{K}" stroke-width="8"/><text x="{cx:.0f}" y="{y+z*.18:.0f}" font-size="{z:.0f}" text-anchor="middle" font-family="Kanit" font-weight="900" fill="{K}">{t}</text>',W,H),y,cx
def withcard(fn,sc,W,H,w):
    if not sc.get('card'): return fn
    from html import escape
    sp,y,cx=cardsp(escape(sc['card']),W,H,w,W*.2 if w and sc.get('shot')=='f_lure' else None)
    def g(F,t,talk): fn(F,t,talk);u=min(1,t/.35);put(F,sp,T(cx,y,0,0,0,.6+.4*ease(u)+.09*math.sin(min(1,u)*math.pi)),ease(u*1.6))
    return g

class Drops:
    """น้ำแตก: หยดกระเด็นตามแรงโน้มถ่วง + วงฟอง"""
    def __init__(s,x,y,k,t0,seed=1,n=70):
        r=random.Random(seed);s.x,s.y,s.k,s.t0=x,y,k,t0;s.p=[(r.uniform(-1,1),r.uniform(.45,1.),r.uniform(5,17)*k,r.uniform(0,.12)) for _ in range(n)]
    def draw(s,F,t):
        u=t-s.t0
        if not 0<=u<1.5: return
        k=s.k;g=2300*k
        for i,h in enumerate((1.,.72,.5)):                                                                    # ม่านน้ำ
            q=u/.62
            if q<1:
                H=520*k*h*math.sin(math.pi*min(1,q**.7));W=(120+260*q)*k*(1.1-h*.4);P=[(s.x-W,s.y+6)]
                for j in range(49): a=j/48;P.append((s.x-W*1.12+2.24*W*a,s.y-H*(.25+.75*math.sin(math.pi*a))*(.62+.38*abs(math.sin(a*math.pi*(5-i)+i*.8))**.7)*math.sin(math.pi*min(1,a*9+.02) if a<.055 else math.pi/2)))
                P.append((s.x+W,s.y+6));M.poly(F,P,((236,226,190),(247,243,222),(255,255,250))[i],.95*(1-q**3))
        for vx,vy,r,d in s.p:
            v=u-d
            if v<0: continue
            x=s.x+vx*520*k*v;y=s.y-vy*1000*k*v+g*v*v/2
            if y<s.y+4: cv2.circle(F,(int(x*16),int(y*16)),int(max(2,r*(1-.35*v))*16),(253,250,235),-1,cv2.LINE_AA,4)

def s_cut(w,sc,dur):
    """ผ่าน้ำครึ่งหนึ่ง: บนเห็นฝั่ง ล่างเห็นปลา สายเบ็ดไปทางขวาบน"""
    W,H=D(w);wy=430 if w else 800;act=sc.get('act','swim');r=random.Random(5);hz=wy-46;k=1. if w else 1.;fk=.80 if w else .74;ck=.90 if w else .80
    p_=PL(sc);G2=__import__('fish2')
    back=S_(f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>',W,H);cl=S_(clouds(W,hz),W+600,H,-300)
    bk=S_(bank(W,hz)+f'<rect y="{hz}" width="{W}" height="60" fill="#8ed6cf"/><rect y="{hz}" width="{W}" height="6" fill="#e9fffb" opacity=".6"/>',W,H)
    deep=S_(f'<rect y="{wy}" width="{W}" height="{H-wy}" fill="url(#dwat)"/>',W,H)
    if p_!='lake': back=G2.S_(p_,f'<rect width="{W}" height="{H}" fill="url(#psky)"/>',W,H);bk=G2.S_(p_,G2.shore(p_,W,hz)+f'<rect y="{hz}" width="{W}" height="60" fill="{G2.WAT[p_][0]}"/><rect y="{hz}" width="{W}" height="6" fill="#e9fffb" opacity=".6"/>',W,H);deep=G2.S_(p_,f'<rect y="{wy}" width="{W}" height="{H-wy}" fill="url(#pwat)"/>',W,H)
    ray=S_(''.join(f'<path d="M{x:.0f} {wy} l{ww} 0 l{ww*.8+150:.0f} {(H-wy)*.86:.0f} l{-ww*2.2:.0f} 0Z" fill="url(#ray)"/>' for x,ww in((W*.02,60),(W*.24,110),(W*.5,70),(W*.72,120))),W+500,H,-250)
    fl=H-(120 if w else 250);bed=f'<path d="M-20 {fl+30} Q{W*.25:.0f} {fl-26} {W*.5:.0f} {fl+20} T{W+20} {fl} L{W+20} {H} L-20 {H}Z" fill="#3c5a45"/><path d="M-20 {fl+70} Q{W*.3:.0f} {fl+30} {W*.6:.0f} {fl+76} T{W+20} {fl+50} L{W+20} {H} L-20 {H}Z" fill="#2b4637"/>'+''.join(f'<ellipse cx="{r.randint(0,W)}" cy="{fl+r.randint(50,90)}" rx="{r.randint(16,46)}" ry="{r.randint(10,22)}" fill="#5b7360" stroke="{K}" stroke-width="4"/>' for _ in range(7))
    bed=S_(bed,W,H);weeds=[(x,S_(reeds(200,700,h,r,6,('#2f7d5a','#3c9464','#22664c')),400,720)) for x,h in(((W*.06,430),(W*.93,380),(W*.7,210)) if w else ((60,560),(W-50,480),(W*.7,240)))]
    tuft=S_(reeds(300,560,250,r,10)+reeds(300,560,170,r,8),600,600);pads=S_(''.join(f'<ellipse cx="{x}" cy="{y}" rx="{q}" ry="{q*.2:.0f}" fill="#4faa4a" stroke="#235a2c" stroke-width="5"/><path d="M{x} {y} l{q*.8:.0f} {-q*.12:.0f}" stroke="#235a2c" stroke-width="4"/>' for x,y,q in((90,60,80),(230,76,64),(340,58,56))),420,110)
    fr=S_(f'<g transform="translate({300*fk},{160*fk}) scale({fk})">{G2.frogth()}</g>',int(480*fk),int(300*fk));A=(300*fk,160*fk)
    brood=act in('fry','guard','orphan');fsh=None if act=='swim' or brood else Chado(ck);par=Chado(ck*(1.0 if w else .95)) if brood else None;bad=Chado(ck*.62,other) if act in('guard','orphan') else None
    hd=290*ck;F0=dict(x=W*(.52 if w else .56),y=wy-14*fk)
    hit={'miss':sc.get('lead',0)*.55,'graze':dur*.30,'pop':dur*.30,'follow':dur*.66,'weight':dur*.22,'hook':sc.get('lead',0)*.5}.get(act)
    yank={'miss':dur*.62,'pop':dur*.46,'weight':dur*.80,'hook':dur*.76}.get(act)
    dr=Drops(F0['x']-40*fk,wy,1.25,hit,3,120) if hit is not None and act!='graze' else None;dr2=Drops(F0['x'],wy,.9,yank,7,60) if yank else None
    rs=[]
    if brood:
        q=random.Random(9);rs=[(q.gauss(0,1),q.gauss(0,1),q.uniform(.8,1.25),q.random()*6) for _ in range(46)]
        fry=S_(f'<g transform="translate(60,24)"><path d="M-26 0 L-46 -13 L-42 0 L-46 13Z" fill="#d8401f"/><ellipse rx="32" ry="10" fill="#ff5a2a" stroke="#7a1c0c" stroke-width="3"/><path d="M-26 -3 H20" stroke="#5a140a" stroke-width="3"/><circle cx="21" cy="-2" r="4" fill="{K}"/></g>',110,48)
    bub=S_('<circle cx="16" cy="16" r="11" fill="#eafff8" opacity=".5" stroke="#fff" stroke-width="3"/>',32,32);ring=S_('<ellipse cx="200" cy="30" rx="180" ry="20" fill="none" stroke="#fff" stroke-width="6"/>',400,60)
    mark=S_(f'<circle cx="60" cy="60" r="46" fill="none" stroke="#ff3b2e" stroke-width="12"/>',120,120) if act=='graze' else None
    tip=(W+30,wy-(330 if w else 520))
    def pos(t):
        """คืน กบ(x,y,หมุน,เห็น) ปลา(x,y,หมุน,อ้าปาก,แรงหาง) ความตึงสาย 0..1"""
        x0,y0=F0['x'],F0['y'];bob=3*math.sin(t*TAU*.8);tw=8*max(0,math.sin(t*TAU*.9))
        fx,fy,fr_=x0,y0+bob,-3*math.sin(t*TAU*.9);ten=.35;ps=None
        dx,dy=x0-60*fk,y0                                                          # จุดที่ปากปลาไปถึง
        def head(hx,hy,rot,op,wag): a=math.radians(rot);return (hx-hd*math.cos(a),hy-hd*math.sin(a),rot,op,wag)
        lurk=lambda t:head(x0+(-60 if w else 210)+18*math.sin(t*1.1),wy+(330 if w else 390)+10*math.sin(t*1.7),-8,0,.5)
        mix=lambda a,b,u:tuple(p+(q-p)*u for p,q in zip(a[:3],b[:3]))+(b[3] if u>.35 else a[3],max(a[4],b[4]))
        if act=='swim': u=t/dur;fx=x0-W*.26+W*.46*u;ten=.5;fr_=-5*math.sin(t*TAU*1.1);fx+=10*math.sin(t*TAU*1.1);return (fx,fy,fr_,1),None,ten
        if brood: return None,None,0
        L=lurk(t)
        if act=='follow':
            u=t/dur;fx=x0-W*.16+W*.26*u+10*math.sin(t*TAU*1.1);sx=fx-x0
            a=dur*.16;near=head(fx-110*fk,wy+80,-30 if w else -44,1,1.4);far=head(fx+(-230 if w else 40),wy+(270 if w else 350),-12,0,.9)
            if t<a: ps=mix(far,near,ease(t/a))
            elif t<dur*.5: ps=mix(near,far,ease((t-a)/(dur*.22)))
            else: ps=mix(far,head(fx-60*fk,fy+30,-40 if w else -54,1,1.8),ease((t-dur*.5)/(dur*.17)))
            if t>hit: fr_=8*math.sin(t*20)*math.exp(-(t-hit)*3)
            return (fx,fy,fr_,1),ps,.45
        up=head(dx+(24 if act in('weight','hook') else -34)*fk,dy+18,-46 if w else -60,1,1.8)
        s0=hit-.34
        if t<s0: ps=L
        elif t<hit: ps=mix(L,up,ease((t-s0)/.34)**1.5)
        else:
            v=t-hit
            if act in('weight','hook'):                                             # ดูดกบลงน้ำ หายจากผิวน้ำ
                b=head(x0+(20 if w else 150),wy+(300 if w else 370),22,0,1.2);u=ease(v/.85);ps=mix(up,b,u);ps=ps[:3]+(1 if u<.3 else 0,1.2);a=math.radians(ps[2]);vis=1 if u<.22 else 0;fx,fy=ps[0]+(hd+6)*math.cos(a),ps[1]+(hd+6)*math.sin(a);fr_=ps[2];ten=.2+.4*ease((t-hit-.8)/1.2)
                if t>yank: z=t-yank;ten=1;s=ease(z/.2);sh=math.sin(z*26)*10*math.exp(-z*1.2);ps=(ps[0]+50*s+sh,ps[1]-90*s,22-44*s+sh*.5,0,3.);a=math.radians(ps[2]);fx,fy=ps[0]+hd*math.cos(a),ps[1]+hd*math.sin(a)
                return (fx,fy,fr_,vis),ps,ten
            b=head(x0-120*fk,wy+70 if act=='graze' else wy+90,-32 if w else -46,1,.9)
            if act=='graze': ps=mix(up,b,ease(v/.5)*.35);fr_=-9+3*math.sin(t*9);fx=x0-6+4*math.sin(t*9);fy=y0+10;return (fx,fy,fr_,1),ps,.5
            hold=yank;u=ease(v/.3)
            if t<hold: ps=mix(up,b,u*.3);fy=y0+16+4*math.sin(t*17);fr_=-10+5*math.sin(t*17);ten=.4
            else:
                z=t-hold;ps=mix(mix(up,b,.3),L,ease(z/1.1));ps=ps[:3]+(1 if z<.45 else 0,1.6);D_=W*(.30 if w else .24);q=min(1,z/.85);fx=x0+D_*q;fy=y0-(330 if w else 470)*4*q*(1-q)*.8;fr_=-360*q*1.0;ten=.9 if q<1 else .3;fy+=bob if q>=1 else 0
        return (fx,fy,fr_,1),ps,ten
    def draw(F,t,talk):
        put(F,back);put(F,cl,T(0,0,-9*t));put(F,bk);put(F,deep);put(F,ray,T(0,0,30*math.sin(t*.5)),.75+.25*math.sin(t*.9))
        for i,(x,s) in enumerate(weeds): put(F,s,T(200,700,x-200,fl-680,0,1,1,-.09*math.sin(t*1.2+i*1.7)))
        put(F,bed)
        for i in range(9): u=(t*.16+i*.137)%1;put(F,bub,T(16,16,(W*(.08+.11*i))%W+14*math.sin(u*9+i),fl-u*(fl-wy-20),0,.5+.07*i),.8*min(1,(1-u)*6))
        fg,ps,ten=pos(t);ph=t*TAU*(1.5+(ps[4] if ps else 0)*.9)
        if brood:
            X,Y=W*.52+W*.05*math.sin(t*.5),wy+(120 if w else 170);scat=0.;keep=len(rs);y1,y2=wy+(400 if w else 390),wy+(300 if w else 800)
            if act=='fry':
                px=W*(.30 if w else .36)+W*.10*math.sin(t*.45);par.draw(F,px,y1+10*math.sin(t*1.3),-3,0,t*TAU*1.1,.7)
                par.draw(F,W*(.74 if w else .70)-W*.05*math.sin(t*.4),y2+8*math.sin(t*1.1+1),3,0,t*TAU*1.+2,.6,True,1.,.86)
            elif act=='guard':                                                # ตัวแปลกหน้าเข้ามา พ่อแม่พุ่งไล่
                a,b=dur*.30,dur*.42;ap=ease(t/a);ch=ease((t-a)/(b-a));fw=max(0,t-b);bx=W*1.18-W*(.38 if w else .36)*ap+W*1.1*ease(fw/.9);by=y1-(150 if w else 60)+8*math.sin(t*3)
                px=W*(.26 if w else .30)+W*(.24 if w else .16)*ch*(1-ease((t-b-1.1)/1.6))+10*math.sin(t*.8)
                par.draw(F,W*(.84 if w else .66)-W*.04*math.sin(t*.4),y2+(175 if w else 0)+8*math.sin(t*1.1+1),3,0,t*TAU+2,.6,True,1.,.80)
                bad.draw(F,bx,by,4*math.sin(t*2),0,t*TAU*(1.4 if fw==0 else 4),.7 if fw==0 else 1.6,flip=fw==0)
                par.draw(F,px,y1+(-90 if w else -20)*ch*(1-ease((t-b-1.1)/1.6))+8*math.sin(t*1.3),-10*ch*(1-ease((t-b-1.)/1.2)),1 if a+.1<t<b+.8 else 0,t*TAU*(1.1 if ch in(0.,1.) else 3.2),.7+1.1*(0<ch<1))
            else:                                                              # พ่อแม่ถูกตกขึ้นไป ลูกไม่มีใครเฝ้า
                a,b=dur*.36,dur*.52;up=min(1.,t/a)**1.6;py=y1-(y1-wy+720)*up;px=W*(.34+.16*up)
                if up<1:
                    rot=-22-46*up;par.draw(F,px,py,rot,0,t*TAU*3,1.5);an=math.radians(rot);h_=290*ck*(1.0 if w else .95);q=np.round(np.array([(px+h_*math.cos(an),py+h_*math.sin(an)),tip])*16).astype(np.int32);cv2.polylines(F,[q],False,(40,40,30),5,cv2.LINE_AA,4);cv2.polylines(F,[q],False,(160,255,235),2,cv2.LINE_AA,4)
                en=ease((t-b)/(dur*.26));scat=.9*en+.12*math.sin(t*5)*en;keep=int(len(rs)*(1-.55*ease((t-dur*.66)/(dur*.3))))
                if t>b:
                    bad.draw(F,-W*.2+W*(.42 if w else .44)*en+12*math.sin(t*2),Y+(70 if w else 150)+10*math.sin(t*2.4),-8,0,t*TAU*2,1.);bad.draw(F,W*1.2-W*(.40 if w else .42)*en-12*math.sin(t*1.8),Y+(150 if w else 330)+10*math.sin(t*2.1+1),-8,0,t*TAU*2+1,1.,True)
            for a,b,q,p in rs[:max(keep,1)]: put(F,fry,T(60,24,X+a*(W*.13)*(1+scat)+16*math.sin(t*(2+5*scat)+p)-60,max(wy+26,Y+b*46*(1+1.3*scat)+9*math.sin(t*2.6+p*2))-24,8*math.sin(t*6+p),q))
        front=act in('weight','hook')
        def FR():
            if fg and fg[3]: put(F,fr,mul(T(0,0,fg[0]-A[0],fg[1]-A[1]),T(A[0],A[1],0,0,fg[2])))
        def LINE():
            if not fg: return
            a=math.radians(fg[2]);nx,ny=(fg[0]+122*fk*math.cos(a),fg[1]+122*fk*math.sin(a)) if fg[3] else (fg[0],fg[1]);sag=(1-ten)*170;p=[]
            for i in range(25): u=i/24;p.append((nx+(tip[0]-nx)*u,ny+(tip[1]-ny)*u+sag*4*u*(1-u)*.5+(3*math.sin(t*60+u*9) if ten>.95 else 0)))
            q=np.round(np.array(p)*16).astype(np.int32);cv2.polylines(F,[q],False,(40,40,30),5,cv2.LINE_AA,4);cv2.polylines(F,[q],False,(160,255,235),2,cv2.LINE_AA,4)
        if front: FR();ps and fsh.draw(F,ps[0],ps[1],ps[2],ps[3],ph,.35+.4*ps[4])
        else: ps and fsh.draw(F,ps[0],ps[1],ps[2],ps[3],ph,.35+.4*ps[4]);FR()
        LINE()
        # ผิวน้ำเป็นคลื่นบางๆ + กอหญ้าและใบบัว
        P=[(x,wy+5*math.sin(x*.017+t*2.1)+3*math.sin(x*.041-t*3)) for x in range(0,W+25,24)];M.poly(F,P+[(x,y+13) for x,y in P[::-1]],(247,250,226),.8)
        put(F,tuft,T(300,560,(W*.10 if w else 40)-300,wy-545,0,1,1,.03*math.sin(t*1.3)));put(F,pads,T(0,0,W*(.80 if w else .66),wy-56+3*math.sin(t*1.5)))
        for q in(hit,yank):
            if q is not None and act not in('graze',) and 0<t-q<2:
                for j in(0,.35):
                    u=(t-q-j)/1.4
                    if 0<u<1: put(F,ring,T(200,30,F0['x']-200,wy-22,0,.4+2.2*u,.5+.9*u),.8*(1-u))
        if dr: dr.draw(F,t)
        if dr2: dr2.draw(F,t)
        if mark and t>hit+.5: u=ease((t-hit-.5)/.3);put(F,mark,T(60,60,fg[0]-150*fk-60,fg[1]-52,0,(2-u)*1.35*(1+.04*math.sin(t*7))),u)
    if act=='graze': draw.focus=(F0['x']-90*fk,wy+30);draw.push=.05
    return withcard(draw,sc,W,H,w)

def s_lure(w,sc,dur):
    """กบยางใกล้ๆ บนโต๊ะไม้"""
    W,H=D(w);act=sc.get('act');act='blade' if act=='trim' else act;k=(3.5 if w else 3.0);cx,cy=(W*.54,500) if w else (W*.55,860);r=random.Random(3)
    o=f'<rect width="{W}" height="{H}" fill="#8fd6cf"/><rect width="{W}" height="{H}" fill="url(#dsky)" opacity=".7"/>{bank(W,cy-150*(1 if w else 1.5))}<rect y="{cy+60*k*.5:.0f}" width="{W}" height="{H}" fill="url(#wood)"/><rect y="{cy+60*k*.5:.0f}" width="{W}" height="14" fill="#e6b278"/>'
    o+=''.join(f'<path d="M0 {y} Q{W*.4:.0f} {y+r.randint(-14,14)} {W} {y+r.randint(-10,10)}" stroke="#7a4a22" stroke-width="5" opacity=".5" fill="none"/>' for y in range(int(cy+60*k*.5+60),H,78))+f'<ellipse cx="{cx:.0f}" cy="{cy+58*k:.0f}" rx="{140*k:.0f}" ry="{12*k:.0f}" fill="#3a220e" opacity=".45"/>'
    G2=__import__('fish2');p_=PL(sc);bg=S_(o,W,H) if p_=='lake' else G2.S_(p_,o.replace('#8fd6cf',G2.WAT[p_][0]).replace('url(#dsky)','url(#psky)').replace(bank(W,cy-150*(1 if w else 1.5)),G2.shore(p_,W,int(cy-150*(1 if w else 1.5)))),W,H);g=lambda q:S_(f'<g transform="translate({cx:.0f},{cy}) scale({k})">{q}</g>',W,H);N=7
    if act=='squish': bodies=[g(frogbody(i/(N-1))) for i in range(N)];hk=g(hook(.12));lg=g(G2.blade(.72 if sc.get('small') else 1.));
    elif act=='bend': hks=[g(hook(i/(N-1)*.75,True)) for i in range(N)];bd=g(frogbody());lg=g(G2.blade(.72))
    elif act=='blade': bd=g(frogbody());hk=g(hook());lA=g(G2.blade(1.25));lB=g(G2.blade(.72))
    else: bd=g(frogbody());hk=g(hook());la=g(legs(1.));lb=g(legs(.62));cut=cx-84*k-56*k
    th=lambda f:f'<g transform="scale({f})"><path d="M-70 -430 L-64 -60 Q-60 14 0 16 Q60 14 64 -60 L70 -430Z" fill="#d99c6c" stroke="{K}" stroke-width="9"/><path d="M-36 -12 Q0 -46 36 -12 Q32 10 0 12 Q-32 10 -36 -12Z" fill="#f6cfa8" stroke="{K}" stroke-width="5"/><path d="M-52 -150 q52 16 104 0" stroke="#a8704c" stroke-width="6" fill="none"/></g>'
    f=1.25 if w else 1.15;fT=S_(f'<g transform="translate(150,600)">{th(f)}</g>',300,640)
    scis=lambda sd:S_(f'<g transform="translate(330,160)"><path d="M0 0 L-270 {-16*sd} L-262 {8*sd} L6 {16*sd}Z" fill="#dfe6ec" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M0 0 L120 {40*sd}" stroke="#e0382e" stroke-width="26" stroke-linecap="round"/><ellipse cx="180" cy="{62*sd}" rx="62" ry="40" fill="none" stroke="#e0382e" stroke-width="24"/><circle r="11" fill="#8a95a0" stroke="{K}" stroke-width="5"/></g>',600,320)
    pl=lambda sd:S_(f'<g transform="translate(200,420)"><path d="M0 0 Q{-14*sd} -120 {-4*sd} -190 L{8*sd if sd>0 else -8} -190 L{16*sd} 0Z" fill="#b9c4ce" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><path d="M{4*sd} 0 Q{70*sd} 90 {54*sd} 330" stroke="#1f6fd0" stroke-width="34" stroke-linecap="round" fill="none"/><circle r="17" fill="#8a95a0" stroke="{K}" stroke-width="6"/></g>',400,800)
    if act=='trim': sA,sB=scis(1),scis(-1)
    if act=='bend': pA,pB=pl(1),pl(-1)
    glow=S_(f'<circle cx="90" cy="90" r="70" fill="none" stroke="#ff3b2e" stroke-width="12"/>',180,180);tipx,tipy=cx-56*k,cy-40*k
    def draw(F,t,talk):
        put(F,bg)
        if act=='squish':
            a=dur*.55;q=0 if t<a else ease((t-a)/.35)*(1 if (t-a)%1.6<1.05 or t-a<1.05 else .0);
            if t>a: c=(t-a)%1.7;q=ease(c/.35)*(1-ease((c-1.15)/.35))
            i=int(round(q*(N-1)));put(F,lg);put(F,bodies[i]);put(F,hk)
            y=cy-66*k+34*k*i/(N-1);op=ease((t-a+.7)/.3) if t>a-.7 else 0;yy=y-(1-op)*300;put(F,fT,T(0,0,cx+6*k-150,yy-616),op)
            pul=1+.07*math.sin(t*6)
            if t>dur*.2: put(F,glow,T(90,90,tipx-90,tipy-90+4*k,0,(1.15 if w else 1.0)*pul),ease((t-dur*.2)/.3))
        elif act=='blade':                                                     # ถอดใบใหญ่ ใส่ใบเล็ก
            a,b=dur*.42,dur*.60;u=ease((t-a)/.5);v=ease((t-b)/.45);pul=1+.06*math.sin(t*6)
            if u<1: put(F,lA,T(cx-120*k,cy,-260*u,90*u*u,-30*u+3*math.sin(t*5)*(1-u)),1-u)
            if v>0: put(F,lB,T(cx-120*k,cy,-240*(1-v),-120*(1-v),24*(1-v)+3*math.sin(t*5)*v),v)
            put(F,bd);put(F,hk)
            if t<a: put(F,glow,T(90,90,cx-168*k-90,cy-90,0,1.5*pul),ease((t-dur*.12)/.3))
        elif act=='trim':
            c=dur*.60;done=t>c;put(F,lb if done else la)
            if done:
                u=(t-c)/.9
                if u<1:
                    h,ww=F.shape[:2];sp=Sp.__new__(Sp);x1=int(cut);sp.im=la.im[:,:max(1,x1-la.x)];sp.x,sp.y,sp.solid=la.x,la.y,False;put(F,sp,T(cut,cy,-40*u,60*k*u*u*1.2,-24*u),1-u**3)
            put(F,bd);put(F,hk)
            op=1-ease((t-c+.35)/.3) if t<c+.05 else ease((t-c-.05)/.4);m=ease(t/.9)-ease((t-c-.5)/.8);X,Y=cut-(-0)+0,cy+4*k;dx=-(1-m)*900
            for s,sd in((sA,1),(sB,-1)): put(F,s,mul(T(0,0,X-330+dx,Y+190+(1-m)*200-160),T(330,160,0,0,90+sd*(4+16*op))))
        else:
            a,b=dur*.42,dur*.72;q=ease((t-a)/(b-a));i=int(round(q*(N-1)));put(F,lg);put(F,bd);put(F,hks[i]);m=ease(t/.8)-ease((t-b-.5)/.8);ty=cy-(40+30*.75*i/(N-1))*k
            for s,sd in((pA,1),(pB,-1)): put(F,s,mul(T(0,0,tipx-8*k-200-(1-m)*500,ty-230-(1-m)*500),T(200,230,0,0,-124)),1)
            if t>b: put(F,glow,T(90,90,tipx-90,ty-90+4*k,0,1+.06*math.sin(t*6)),ease((t-b)/.3))
    return withcard(draw,sc,W,H,w)

def lakebg(W,H,hy,p='lake'):
    if p!='lake':                                                              # สถานที่อื่นอยู่ใน fish2
        import fish2;a,b=fish2.bg(p,W,H,hy);rn=fish2.Rain(W,H,9) if p=='rain' else None
        def dr(F,t): put(F,a);put(F,b);rn and rn.draw(F,t)
        return dr
    q=lake(W,H,hy);return lambda F,t:put(F,q)
def lake(W,H,hy):
    r=random.Random(7);return S_(f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>{clouds(W,hy)}{bank(W,hy)}<rect y="{hy}" width="{W}" height="{H-hy}" fill="url(#dwat)"/>'+''.join(f'<path d="M{r.randint(0,W)} {r.randint(int(hy)+20,H)} h{r.randint(50,170)}" stroke="#d8fff6" stroke-width="6" stroke-linecap="round" opacity=".3"/>' for _ in range(46)),W,H)
def PL(sc): return sc.get('place') if sc.get('place') in('river','canal','res','dam','rain','dawn','pond','hya','lotus','bridge') else 'lake'
def s_host(w,sc,dur):
    W,H=D(w);hy=560 if w else 900;bg=lakebg(W,H,hy,PL(sc));x,y,k=(W*.5,520,1.25) if w else (W*.5,840,1.42);m=M.Who('man',x,y,k,W,H+500,sc.get('face','tired'),who='angler',look=0,seed=4);rd=random.Random(2);rf=S_(reeds(300,560,420,rd,11),600,600)
    tx,ty=(W*.70,690) if w else (70,1085)                                       # ป้ายชื่อ เฉพาะตอนเปิดตัว (ฉากที่ไม่มีการ์ดหรือชื่อเรื่อง)
    tag=None if sc.get('card') or sc.get('title') else S_(f'<rect x="{tx:.0f}" y="{ty}" width="330" height="128" rx="24" fill="#ffe11a" stroke="{K}" stroke-width="8"/><text x="{tx+165:.0f}" y="{ty+93}" font-size="92" text-anchor="middle" font-family="Kanit" font-weight="900" fill="{K}">เจ๋ง</text>',W,H)
    def draw(F,t,talk):
        bg(F,t);put(F,rf,T(300,560,W*.06-300,hy+260-560,0,1.1,1.1,.03*math.sin(t*1.3)));put(F,rf,T(300,560,W*.95-300,hy+330-560,0,1.2,1.2,-.03*math.sin(t*1.1+1)));m.draw(F,t,talk)
        if tag and .5<t: u=ease((t-.5)/.3)*(1-ease((t-4.2)/.4));put(F,tag,T(0,0,-160*(1-u)),u)
    return withcard(draw,sc,W,H,w)
def s_catch(w,sc,dur):
    """อุ้มปลาขวางหน้าอก มือรองใต้ท้อง"""
    W,H=D(w);hy=470 if w else 800;bg=lakebg(W,H,hy,PL(sc));x,y,k=(W*.5,285,.80) if w else (W*.5,412,1.24);m=M.Who('man',x,y,k,W,H+500,'smile',who='angler',seed=6);ck=1.12 if w else 1.08;fi=sc.get('fish','chado');f=Chado(ck) if fi=='chado' else __import__('fish2').FISH[fi][0];f=f if fi=='chado' else Chado(ck*(1.06 if fi=='nil' else 1.),f);fy=y+(655 if w else 655)*k;wl=int(y+905*k)
    wc=__import__('fish2').WAT[PL(sc)];wf=S_((f'<rect y="{wl}" width="{W}" height="{H}" fill="#0f5f68"/><rect y="{wl}" width="{W}" height="{H-wl}" fill="url(#dwat)" opacity=".55"/>' if PL(sc)=='lake' else f'<defs><linearGradient id="cw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{wc[1]}"/><stop offset="1" stop-color="{wc[2]}"/></linearGradient></defs><rect y="{wl}" width="{W}" height="{H-wl}" fill="url(#cw)"/>')+''.join(f'<path d="M{a} {b} h{c}" stroke="#d8fff6" stroke-width="6" stroke-linecap="round" opacity=".35"/>' for a,b,c in((120,wl+50,150),(W-420,wl+80,190),(W//2-60,wl+120,130))),W,H);rp=S_('<ellipse cx="400" cy="40" rx="370" ry="26" fill="none" stroke="#e9fffb" stroke-width="8"/>',800,80)
    arm=lambda sd:S_(f'<g transform="translate({x:.0f},{y}) scale({k})"><path d="M{sd*232} 400 Q{sd*330} 560 {sd*(300)} 700" fill="none" stroke="{K}" stroke-width="104" stroke-linecap="round"/><path d="M{sd*232} 400 Q{sd*330} 560 {sd*300} 700" fill="none" stroke="#2f5f9c" stroke-width="88" stroke-linecap="round"/><path d="M{sd*300} 716 Q{sd*270} 770 {sd*186} 742" fill="none" stroke="{K}" stroke-width="70" stroke-linecap="round"/><path d="M{sd*300} 716 Q{sd*270} 770 {sd*186} 742" fill="none" stroke="#d99c6c" stroke-width="54" stroke-linecap="round"/>'+''.join(f'<path d="M{sd*(196-i*4)} {742-i*2} q{-sd*6} -44 {-sd*(4)} -{70}" transform="translate({sd*(i*30-6)},{i*8})" fill="none" stroke="{K}" stroke-width="32" stroke-linecap="round"/><path d="M{sd*(196-i*4)} {742-i*2} q{-sd*6} -44 {-sd*4} -70" transform="translate({sd*(i*30-6)},{i*8})" fill="none" stroke="#d99c6c" stroke-width="20" stroke-linecap="round"/>' for i in range(4))+'</g>',W,H+500)
    AL,AR=arm(-1),arm(1)
    ar=S_(f'<path d="M0 0" /><rect x="6" y="6" width="{int(560*ck)}" height="{int(74*ck)}" rx="30" fill="none" stroke="#ff3b2e" stroke-width="11"/>',int(580*ck),int(90*ck))
    def draw(F,t,talk):
        bg(F,t);b=5*math.sin(t*TAU*.5);m.draw(F,t,talk);rot=1.6*math.sin(t*TAU*.45);wg=.35+.9*max(0,math.sin(t*2.1))**6
        f.draw(F,x+(40 if w else 0)+(44*k if fi=='krai' else 0),fy+b,rot,0,t*TAU*2.2,wg);put(F,AL,T(x,y+400*k,0,b,rot*.5));put(F,AR,T(x,y+400*k,0,b,rot*.5));put(F,wf)
        for j in(0,.5): u=(t*.35+j)%1;put(F,rp,T(400,40,x-400,wl-40,0,(.75+.7*u)*k),.7*(1-u))
        a=dur*.42
        if fi=='chado' and a<t<dur*.86: u=ease((t-a)/.3);put(F,ar,T(290*ck,45*ck,x+(40 if w else 0)-390*ck,fy+b-48*ck,rot),u)
    return draw
SHOTS={'f_cut':s_cut,'f_lure':s_lure,'f_host':s_host,'f_catch':s_catch}
def shot(n):
    import fish2,fish3;f=SHOTS.get(n) or fish2.SHOTS.get(n)
    if not f: return fish3.SHOTS.get(n)
    return lambda w,sc,dur: fish3.withsrc(f(w,sc,dur),sc,*D(w),w) if sc.get('src') else f(w,sc,dur)
def art_cover(W,H,w):
    """ปก: ชะโดพุ่งงับกบ น้ำแตก"""
    wy=int(H*(.52 if w else .30));r=random.Random(4);fx,fy,fs,rot=(1500,760,1.22,-128) if w else (560,930,1.2,-62)
    hx,hy=(1290,430) if w else (770,500);L=1080*fs
    rot=-52 if w else -58;a=math.radians(rot);cx,cy=(hx+40*0-300*fs*math.cos(a),hy+70-300*fs*math.sin(a))
    sp=''.join(f'<path d="M{hx-430+i*86:.0f} {wy+10} q{(i-4.5)*22:.0f} {-h*.7:.0f} {(i-4.5)*46:.0f} {-h:.0f} q{26-(i-4.5)*8:.0f} {h*.55:.0f} 84 {h:.0f}Z" fill="#f2fffc" stroke="#7fd9d4" stroke-width="7" stroke-linejoin="round"/>' for i,h in enumerate((150,250,340,300,390,330,400,300,230,140)))
    dr=''.join(f'<circle cx="{hx+r.uniform(-520,520):.0f}" cy="{wy-r.uniform(150,520):.0f}" r="{r.uniform(7,20):.0f}" fill="#f2fffc" stroke="#7fd9d4" stroke-width="5"/>' for _ in range(26))
    return G+f'<rect width="{W}" height="{H}" fill="url(#dsky)"/>{clouds(W,wy)}{bank(W,wy-30)}<rect y="{wy-30}" width="{W}" height="34" fill="#8ed6cf"/><rect y="{wy}" width="{W}" height="{H-wy}" fill="url(#dwat)"/>'+sp+f'<g transform="translate({cx:.0f},{cy:.0f}) rotate({rot}) scale({fs})">{chado(1)}</g><g transform="translate({hx+(70 if w else 60)},{hy-95}) rotate(-24) scale(1.35)">{__import__("fish2").frogth()}</g><path d="M{hx+(222 if w else 212)} {hy-160} Q{hx+420} {hy-330} {W+20} {hy-(400 if w else 420)}" fill="none" stroke="#183a3a" stroke-width="5"/>'+dr
