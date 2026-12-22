"""ภาพปกคลิป วาดแยกจากภาพในเรื่อง: python studio/cover.py <project.json> <outdir>
P["cover"]={"art":"mirror|seat|road|face|scene","text":["บรรทัด 1","บรรทัด 2"],"tag":"EP1"}  ไม่ใส่ก็เดาจากชื่อเรื่องและฉากให้
หลัก: หนึ่งจุดเด่น + คำ 2-6 คำตัวใหญ่ อ่านออกตอนย่อเหลือ 160 พิกเซล มุมขวาล่างเว้นไว้ให้ป้ายเวลาของ YouTube"""
import io,json,math,os,random,re,sys
from html import escape
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
FONT=os.path.join(HERE,'fonts','Kanit-Black.ttf');OL='#07060c'
DEFS='''<defs>
<radialGradient id="skin" cx="42%" cy="34%" r="72%"><stop offset="0" stop-color="#f6fbff"/><stop offset=".45" stop-color="#cfdbe6"/><stop offset=".78" stop-color="#7f93a8"/><stop offset="1" stop-color="#33435a"/></radialGradient>
<radialGradient id="sock" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#050308"/><stop offset=".62" stop-color="#0d0710"/><stop offset="1" stop-color="#2a1c30" stop-opacity="0"/></radialGradient>
<radialGradient id="iris" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#fff3d0"/><stop offset=".25" stop-color="#ff5a3a"/><stop offset=".7" stop-color="#e0101c"/><stop offset="1" stop-color="#6d0610"/></radialGradient>
<radialGradient id="red" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ff1a24" stop-opacity=".75"/><stop offset="1" stop-color="#ff1a24" stop-opacity="0"/></radialGradient>
<radialGradient id="teal" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#4fc3dc" stop-opacity=".85"/><stop offset=".5" stop-color="#1d6f92" stop-opacity=".45"/><stop offset="1" stop-color="#0c2a44" stop-opacity="0"/></radialGradient>
<radialGradient id="warm" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffe6a0" stop-opacity=".9"/><stop offset="1" stop-color="#ffb347" stop-opacity="0"/></radialGradient>
<linearGradient id="hair" x1="0" x2="1"><stop offset="0" stop-color="#1a1d2e"/><stop offset=".5" stop-color="#06060c"/><stop offset="1" stop-color="#1c2c40"/></linearGradient>
<linearGradient id="cloth" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3ecf3"/><stop offset="1" stop-color="#6d8197"/></linearGradient>
<linearGradient id="face" x1="0" y1="1" x2=".3" y2="0"><stop offset="0" stop-color="#ffd9a6"/><stop offset=".5" stop-color="#d99c6c"/><stop offset="1" stop-color="#6b4550"/></linearGradient>
<filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter><filter id="b22" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter></defs>'''

def ghost(x,y,s,mood='grin',seed=4):
    """ผีผู้หญิงคนเดียวกับในเรื่อง (ผมยาวแสกกลาง ชุดขาว สไบครีม ตาแดง) แบบโคลสอัพละเอียด (0,0)=กลางหน้า หน้ากว้างราว 300"""
    r=random.Random(seed);o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">'
    o+='<path d="M-215 -40 Q-235 -265 0 -272 Q235 -265 215 -40 Q232 190 262 470 L-262 470 Q-232 190 -215 -40Z" fill="url(#hair)"/>'          # ผมด้านหลัง
    o+='<path d="M-52 150 L-60 262 Q-190 276 -262 350 L-300 560 L300 560 L262 350 Q190 276 60 262 L52 150Z" fill="#8396aa"/><path d="M-60 262 Q-190 276 -262 350 L-310 760 L310 760 L262 350 Q190 276 60 262 Q0 312 -60 262Z" fill="url(#cloth)"/>'
    o+='<path d="M-226 306 Q-60 420 250 560 L262 660 Q-90 520 -262 372Z" fill="#d8c48c"/><path d="M-226 306 Q-60 420 250 560 L252 576 Q-66 436 -236 320Z" fill="#fff0bd"/><path d="M-256 360 Q-90 506 260 646 L262 660 Q-90 520 -262 372Z" fill="#a5843f"/>'
    o+='<path d="M-52 150 Q0 214 52 150 L56 226 Q0 262 -56 226Z" fill="#3a4a60" opacity=".75"/>'
    o+='<path d="M0 -216 C118 -216 158 -128 152 -20 C147 82 82 188 0 192 C-82 188 -147 82 -152 -20 C-158 -128 -118 -216 0 -216Z" fill="url(#skin)"/>'
    o+='<path d="M-128 44 Q-96 74 -78 128 M128 44 Q96 74 78 128" fill="none" stroke="#4d6078" stroke-width="16" opacity=".55" filter="url(#b6)"/>'
    for q in('M-150 -70 l24 18 l6 26 l18 12 M-126 -52 l22 -10','M146 30 l-20 -6 l-12 18 l-20 0 M114 42 l-4 22'): o+=f'<path d="{q}" fill="none" stroke="#51607c" stroke-width="4" opacity=".7"/>'
    for sg in(-1,1):
        ex=sg*66;o+=f'<ellipse cx="{ex}" cy="-22" rx="66" ry="60" fill="url(#sock)"/><path d="M{ex-52} -18 Q{ex} {-66 if mood!="soft" else -58} {ex+52} -18 Q{ex} 26 {ex-52} -18Z" fill="#0a0509"/>'
        if mood=='soft': o+=f'<circle cx="{ex}" cy="-20" r="21" fill="#dff6ff"/><circle cx="{ex}" cy="-20" r="13" fill="#12202c"/><circle cx="{ex-5}" cy="-27" r="6" fill="#fff"/><path d="M{ex+sg*8} 12 q{sg*6} 48 {sg*2} 92" fill="none" stroke="#bfeaff" stroke-width="7" stroke-linecap="round" opacity=".9"/>'
        else: o+=f'<circle cx="{ex}" cy="-20" r="74" fill="url(#red)"/><circle cx="{ex}" cy="-20" r="23" fill="url(#iris)"/><circle cx="{ex}" cy="-20" r="7" fill="#1c0003"/><circle cx="{ex-7}" cy="-28" r="5" fill="#fff"/>'
        o+=f'<path d="M{ex-sg*46} {-62 if mood!="soft" else -86} Q{ex} {-92 if mood!="soft" else -92} {ex+sg*52} {-88 if mood!="soft" else -66}" fill="none" stroke="#1a1826" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
    o+='<path d="M-10 42 Q-20 62 -6 66 M10 42 Q20 62 6 66" fill="none" stroke="#4d6078" stroke-width="6" stroke-linecap="round"/>'
    if mood=='soft': o+='<path d="M-40 112 Q0 132 40 112" fill="none" stroke="#6c3a4a" stroke-width="10" stroke-linecap="round"/>'
    else:
        o+='<clipPath id="gm"><path d="M-104 74 Q0 118 104 74 Q72 168 0 172 Q-72 168 -104 74Z"/></clipPath><path d="M-104 74 Q0 118 104 74 Q72 168 0 172 Q-72 168 -104 74Z" fill="#12020a"/><g clip-path="url(#gm)">'
        for k in range(-5,6): o+=f'<path d="M{k*18-9} {70+34*(1-(k/5.5)**2):.0f} l18 0 l-2 24 q-7 7 -14 0Z" fill="#e9e6d2"/><path d="M{k*17-8} {176-10*(k/5)**2-30*(abs(k)/5):.0f} l16 0 l-2 -20 q-6 -5 -12 0Z" fill="#cfcab4"/>'
        o+='</g><path d="M-116 66 Q0 120 116 66" fill="none" stroke="#5b1222" stroke-width="7" stroke-linecap="round"/>'
    # ผมด้านหน้าแสกกลาง + ปอยผม
    for sg in(-1,1):
        o+=f'<path d="M{sg*-8} -246 Q{sg*190} -262 {sg*196} -40 Q{sg*196} 170 {sg*236} 480 L{sg*150} 480 Q{sg*172} 240 {sg*140} 60 Q{sg*136} -120 {sg*2} -196Z" fill="url(#hair)"/>'
        for k in range(16):
            a=r.uniform(0,1);x0=sg*(12+a*120);xe=sg*(142+a*76+r.uniform(-8,8));o+=f'<path d="M{x0:.0f} {-238+a*30:.0f} Q{sg*(150+a*44):.0f} {-190+a*40:.0f} {sg*(148+a*40):.0f} 60 T{xe:.0f} {r.randint(380,470)}" fill="none" stroke="{r.choice(["#3d5573","#26364e","#527390"])}" stroke-width="{r.uniform(1.6,3.4):.1f}" opacity=".75"/>'
    if mood!='soft':
        for q in('M-4 -232 Q-70 -170 -92 -40 Q-104 60 -86 168 Q-116 60 -108 -40 Q-90 -170 -4 -232Z','M6 -232 Q96 -190 116 -70 Q130 30 112 128 Q144 30 134 -70 Q116 -190 6 -232Z','M2 -230 Q-26 -150 -22 -76 Q-34 -150 2 -230Z'): o+=f'<path d="{q}" fill="#07070d"/>'
    return o+'</g>'

def man(x,y,s,look=0):
    """คนเล่า (ผมสั้นดำ เสื้อฟ้า) ตกใจ แสงหน้าปัดส่องจากด้านล่าง"""
    o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s})"><path d="M-70 150 L-76 250 Q-230 270 -290 420 L-310 700 L310 700 L290 420 Q230 270 76 250 L70 150Z" fill="#2f5f9c"/><path d="M-70 150 L-74 246 Q0 320 74 246 L70 150Z" fill="#b97f55"/><path d="M-76 250 Q0 330 76 250 L98 268 Q0 372 -98 268Z" fill="#234a7c"/>'
    o+='<ellipse cx="-158" cy="6" rx="26" ry="44" fill="#c98d62"/><ellipse cx="158" cy="6" rx="26" ry="44" fill="#c98d62"/><path d="M0 -206 C122 -206 162 -112 156 -4 C150 104 84 196 0 200 C-84 196 -150 104 -156 -4 C-162 -112 -122 -206 0 -206Z" fill="url(#face)"/>'
    o+='<path d="M-168 -6 Q-190 -250 0 -262 Q190 -250 168 -6 Q150 -60 138 -104 Q96 -92 70 -138 Q30 -92 -30 -128 Q-70 -86 -128 -104 Q-150 -60 -168 -6Z" fill="#14111d"/><path d="M-120 -190 Q-40 -240 60 -224" fill="none" stroke="#3a4a66" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
    for sg in(-1,1): ex=sg*62;o+=f'<ellipse cx="{ex}" cy="-14" rx="46" ry="50" fill="#fff" stroke="{OL}" stroke-width="7"/><circle cx="{ex+look*17}" cy="-10" r="14" fill="#1a0f12"/><circle cx="{ex+look*17-5}" cy="-15" r="4" fill="#fff"/><path d="M{ex-sg*34} -96 Q{ex} -118 {ex+sg*44} -80" fill="none" stroke="#14111d" stroke-width="15" stroke-linecap="round"/>'
    o+=f'<path d="M-12 40 Q0 58 14 40" fill="none" stroke="#7a4632" stroke-width="7" stroke-linecap="round"/><path d="M-46 112 Q0 66 46 112 Q50 168 0 170 Q-50 168 -46 112Z" fill="#2a0a10" stroke="{OL}" stroke-width="7"/><path d="M-32 104 Q0 80 32 104 L28 114 Q0 100 -28 114Z" fill="#fff"/>'
    for a,b,h in((-128,-70,24),(120,-96,28),(132,20,20)): o+=f'<path d="M{a} {b} q-{h*.6:.0f} {h} 0 {h*1.5:.0f} q{h*.6:.0f} -{h*.5:.0f} 0 -{h*1.5:.0f}Z" fill="#bfe9ff" stroke="#2a4a66" stroke-width="3"/>'
    return o+'</g>'

def woods(W,H,hy,seed=3):
    r=random.Random(seed);o=f'<rect width="{W}" height="{H}" fill="#061320"/><ellipse cx="{W/2}" cy="{hy}" rx="{W*.75:.0f}" ry="{H*.5:.0f}" fill="url(#teal)"/>'
    for c,n,a in(('#0f3a52',9,.5),('#09263a',8,.8),('#04101b',7,1.2)):
        for k in range(n):
            x=W*(k+r.uniform(.1,.9))/n
            if a>1 and abs(x-W/2)<W*.27: continue
            w=W*.012*a*r.uniform(.8,1.5);o+=f'<path d="M{x-w:.0f} {H} L{x-w*.5:.0f} 0 L{x+w*.5:.0f} 0 L{x+w:.0f} {H}Z" fill="{c}"/>'
            for j in range(3): y=H*r.uniform(.02,.42);q=r.choice((-1,1));o+=f'<path d="M{x:.0f} {y+60:.0f} q{q*70*a:.0f} -20 {q*130*a:.0f} -110" fill="none" stroke="{c}" stroke-width="{w*.5:.0f}" stroke-linecap="round"/>'
    return o
def garland(x,y,s): return f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">'+''.join(f'<circle cx="{58*math.sin(a/16*2*math.pi):.0f}" cy="{74-70*math.cos(a/16*2*math.pi):.0f}" r="16" fill="#fffbe8" stroke="#8a865f" stroke-width="3"/>' for a in range(16))+'<circle cx="0" cy="152" r="20" fill="#e01e2c" stroke="#5e0a12" stroke-width="3"/>'+''.join(f'<path d="M{k*10} 168 L{k*16} 232" stroke="#fffbe8" stroke-width="11" stroke-linecap="round"/>' for k in(-1,0,1))+'</g>'

def art_mirror(W,H,w):
    cx,cy,mw,mh=(1290,500,1130,700) if w else (540,700,1010,720);x,y=cx-mw/2,cy-mh/2
    o=woods(W,H,H*.42)+f'<rect width="{W}" height="{H}" fill="#02050a" opacity=".55"/><ellipse cx="{cx}" cy="{cy}" rx="{mw*.8:.0f}" ry="{mh*.95:.0f}" fill="url(#red)"/><rect x="{cx-26}" y="-10" width="52" height="{y+30:.0f}" fill="#1b1e29" stroke="{OL}" stroke-width="8"/>'
    o+=f'<clipPath id="mr"><rect x="{x}" y="{y}" width="{mw}" height="{mh}" rx="130"/></clipPath><rect x="{x-26}" y="{y-26}" width="{mw+52}" height="{mh+52}" rx="152" fill="#0b0c12"/><rect x="{x-20}" y="{y-20}" width="{mw+40}" height="{mh+40}" rx="146" fill="none" stroke="#5a6780" stroke-width="7"/><g clip-path="url(#mr)"><rect x="{x}" y="{y}" width="{mw}" height="{mh}" fill="#071a29"/><ellipse cx="{cx}" cy="{cy-40}" rx="{mw*.55}" ry="{mh*.6}" fill="url(#teal)"/>'
    o+=f'<rect x="{x-20}" y="{cy+mh*.2:.0f}" width="{mw+40}" height="{mh}" rx="70" fill="#15202e"/>'+ghost(cx+(40 if w else 0),cy+10,1.46 if w else 1.5)
    return o+f'<path d="M{x+60} {y+mh} L{x+330} {y} L{x+420} {y} L{x+150} {y+mh}Z M{x+190} {y+mh} L{x+460} {y} L{x+484} {y} L{x+214} {y+mh}Z" fill="#fff" opacity=".07"/></g>'+garland(x+(150 if w else mw-150),y+mh+16,1.15)
def art_seat(W,H,w):
    gx,gy,gs,mx,my,ms=(1500,400,1.62,1150,730,1.2) if w else (700,470,1.62,340,850,1.18)
    o=woods(W,H,H*.3)+f'<rect width="{W}" height="{H}" fill="#02050a" opacity=".35"/><ellipse cx="{gx}" cy="{gy}" rx="{620*gs/1.6:.0f}" ry="{600*gs/1.6:.0f}" fill="url(#red)" opacity=".8"/>'+ghost(gx,gy,gs)
    o+=f'<rect x="{mx-250*ms:.0f}" y="{my+30*ms:.0f}" width="{500*ms:.0f}" height="{H}" rx="80" fill="#10151f" stroke="{OL}" stroke-width="10"/><ellipse cx="{mx}" cy="{my+330*ms:.0f}" rx="{470*ms:.0f}" ry="{300*ms:.0f}" fill="url(#warm)" opacity=".5"/>'
    return o+man(mx,my,ms,1)
def art_road(W,H,w,mood='soft'):
    cx=1330 if w else 540;hy=H*(.5 if w else .4);gs=.98 if w else 1.25;gy=H*(.36 if w else .33)
    o=woods(W,H,hy,6)+f'<rect y="{hy:.0f}" width="{W}" height="{H}" fill="#07131d"/><path d="M{cx-70} {hy:.0f} L{cx+70} {hy:.0f} L{cx+W*.62:.0f} {H} L{cx-W*.62:.0f} {H}Z" fill="#1b2430"/><ellipse cx="{cx}" cy="{gy:.0f}" rx="{620 if w else 640}" ry="{620 if w else 760}" fill="url(#warm)" opacity=".55"/>'
    for q in range(5): t0,t1=(q/5)**2,((q+.5)/5)**2;ya,yb=hy+(H-hy)*t0,hy+(H-hy)*t1;o+=f'<path d="M{cx-3-16*t0:.0f} {ya:.0f} L{cx+3+16*t0:.0f} {ya:.0f} L{cx+3+16*t1:.0f} {yb:.0f} L{cx-3-16*t1:.0f} {yb:.0f}Z" fill="#f0b72c"/>'
    o+=ghost(cx,gy,gs,mood)
    return o
def art_face(W,H,w):
    x,y,s=(1360,500,2.15) if w else (540,700,2.4);return woods(W,H,H*.4)+f'<ellipse cx="{x}" cy="{y}" rx="{440*s:.0f}" ry="{400*s:.0f}" fill="url(#red)" opacity=".8"/>'+ghost(x,y,s)
ART={'mirror':art_mirror,'seat':art_seat,'road':art_road,'face':art_face}

def tw(t,z):
    from PIL import ImageFont
    return ImageFont.truetype(FONT,100).getlength(re.sub('[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',t))*z/100
def words(t):
    try:
        from pythainlp.tokenize import word_tokenize;return word_tokenize(t,engine='newmm',keep_whitespace=True)
    except ImportError: return re.findall(r'\S+\s*',t)
def split2(t):
    """แบ่งสองบรรทัดให้ยาวใกล้กัน เลือกตัดที่วรรคก่อน"""
    t=t.strip();n=len(t)
    if n<=9: return [t]
    c=[i for i,ch in enumerate(t) if ch==' ' and .25<i/n<.75] 
    if not c:
        k=0
        for q in words(t)[:-1]: k+=len(q);c.append(k)
    if not c: return [t]
    i=min(c,key=lambda i:abs(i-n/2));return [t[:i].strip(),t[i:].strip()]
def spec(P):
    c=dict(P.get('cover') or {});T=P.get('title','');m=re.search(r'\bEP\.?\s*(\d+)',T,re.I)
    c.setdefault('tag',('EP'+m[1]+(' ตอนจบ' if 'ตอนจบ' in T else '')) if m else '')
    if not c.get('text'): c['text']=split2(re.sub(r'\bEP\.?\s*\d+.*|ตอนจบ','',T,flags=re.I).split(':')[-1].strip() or T)
    if isinstance(c['text'],str): c['text']=split2(c['text'])
    c['text']=[str(t).strip()[:24] for t in c['text'] if str(t).strip()][:3]
    if c.get('art') not in(*ART,'scene'):
        S=P['scenes'];g=lambda s:s.get('lady') not in(None,False) or any(x.get('kind')=='lady' for x in s.get('chars',[]))
        L=[s for s in S if g(s)];c['art']='scene' if not L else 'mirror' if any(s.get('shot')=='mirror' for s in L) else 'seat' if any(s.get('shot')=='cabin' for s in L) else 'face'
    return c
def label(L,W,H,w,tag):
    n=len(L);mx=800 if w else 980;cap=300 if w else 290
    zs=[min(cap,mx/tw(t,1)) for t in L];gap=1.16;hs=[z*gap for z in zs];tot=sum(hs)
    y=(H*.5-tot/2+40) if w else H*.625;x=70 if w else W/2;an='start' if w else 'middle';o=''
    if w: o+=f'<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".88"/><stop offset=".62" stop-color="#000" stop-opacity=".45"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient><rect width="{W*.56:.0f}" height="{H}" fill="url(#sh)"/>'
    else: o+=f'<linearGradient id="sh" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".3" stop-color="#000" stop-opacity=".8"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></linearGradient><rect y="{H*.5:.0f}" width="{W}" height="{H*.5:.0f}" fill="url(#sh)"/>'
    o+=f'<g transform="rotate(-3 {x} {y+tot/2:.0f})">';yy=y
    for i,(t,z) in enumerate(zip(L,zs)):
        yy+=hs[i]*.82;hot=i==n-1;a=f'x="{x}" y="{yy:.0f}" font-size="{z:.0f}" text-anchor="{an}" font-family="Kanit" font-weight="900" stroke-linejoin="round"'
        o+=(f'<text {a} fill="#ff1a24" stroke="#ff1a24" stroke-width="{z*.2:.0f}" opacity=".5" filter="url(#b22)">{escape(t)}</text>' if hot else '')+f'<text {a} fill="#000" stroke="#000" stroke-width="{z*.17:.0f}">{escape(t)}</text><text {a} fill="{"#ffe11a" if hot else "#ffffff"}">{escape(t)}</text>';yy+=hs[i]*.18
    o+='</g>'
    if tag:
        z=66 if w else 74;b=tw(tag,z)+56;bx=70;by=(y-z*1.55-30) if w else H*.625-z*1.5
        if w: by=max(40,by)
        o+=f'<g transform="rotate(-3 {bx+b/2:.0f} {by:.0f})"><rect x="{bx:.0f}" y="{by:.0f}" width="{b:.0f}" height="{z*1.42:.0f}" rx="16" fill="#e0101c" stroke="#000" stroke-width="8"/><text x="{bx+b/2:.0f}" y="{by+z*1.06:.0f}" font-size="{z}" text-anchor="middle" font-family="Kanit" font-weight="900" fill="#fff">{escape(tag)}</text></g>'
    return o
def scene(P,W,H,w):
    """เรื่องที่ไม่มีผี: ใช้ภาพฉากเด่น ไม่มีซับ ซูมเข้า เร่งแสง"""
    import render,thai,wide,rider
    S=P['scenes'];sc={k:v for k,v in S[min(int(P.get('thumb',0) or 0),len(S)-1)].items() if k!='title'}
    return rider.defs()+'<g transform="translate(%d,%d) scale(1.12)">'%(-.06*W,-.06*H)+(thai.SHOTS[sc['shot']](w,{**sc,**{k:escape(str(sc[k])) for k in('name','status') if k in sc}}) if sc.get('shot') in thai.SHOTS else render.bg_svg(sc,w)+render.chars_svg(sc,w))+'</g>'
def cover(P,path,w):
    import resvg_py
    from PIL import Image,ImageEnhance
    W,H=(1920,1080) if w else (1080,1920);c=spec(P);inner=scene(P,W,H,w) if c['art']=='scene' else ART[c['art']](W,H,w,*([c['mood']] if c['art']=='road' and c.get('mood') else []))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{inner}{label(c["text"],W,H,w,c["tag"])}</svg>'
    im=Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True,font_dirs=[os.path.join(HERE,'fonts')],font_family='Kanit')))).convert('RGB')
    if c['art']=='scene': im=ImageEnhance.Brightness(im).enhance(1.25)
    im=ImageEnhance.Color(im).enhance(1.15)
    for q in(92,85,75,65):
        im.save(path,quality=q,subsampling=0)
        if os.path.getsize(path)<1900000: break      # YouTube รับภาพปกไม่เกิน 2 MB
def covers(P,base): cover(P,base+'_thumb.jpg',False);cover(P,base+'_thumb_wide.jpg',True)
if __name__=='__main__':
    P=json.load(open(sys.argv[1],encoding='utf-8'));os.makedirs(sys.argv[2],exist_ok=True);covers(P,os.path.join(sys.argv[2],os.path.splitext(os.path.basename(sys.argv[1]))[0]))
