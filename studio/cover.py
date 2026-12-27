"""ภาพปกคลิป วาดแยกจากภาพในเรื่อง: python studio/cover.py <project.json> <outdir>
P["cover"]={"art":"mirror|seat|road|face|fish|scene","text":["บรรทัด 1","บรรทัด 2"],"tag":"EP1"}  ไม่ใส่ก็เดาจากชื่อเรื่องและฉากให้
หลัก: หนึ่งจุดเด่น + คำ 2-6 คำตัวใหญ่ อ่านออกตอนย่อเหลือ 160 พิกเซล มุมขวาล่างเว้นไว้ให้ป้ายเวลาของ YouTube"""
import io,json,math,os,random,re,sys
from html import escape
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
FONT=os.path.join(HERE,'fonts','Kanit-Black.ttf')
from people import DEFS,man,OL
import people
WHO_='' # ผีของเรื่องที่กำลังทำปก
def ghost(x,y,s,mood='grin'): return people.ghost(x,y,s,mood,who=WHO_)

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
def art_fish(W,H,w):
    import fish;return fish.art_cover(W,H,w)
ART={'mirror':art_mirror,'seat':art_seat,'road':art_road,'face':art_face,'fish':art_fish}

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
        L=[s for s in S if g(s)];G=[i for i,s in enumerate(S) if g(s) and str(s.get('shot')).startswith('g_')]
        if G and not P.get('thumb'): P['thumb']=G[0]
        c['art']='scene' if not L or G else 'mirror' if any(s.get('shot')=='mirror' for s in L) else 'seat' if any(s.get('shot')=='cabin' for s in L) else 'face'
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
    import cine
    S=P['scenes'];sc={k:v for k,v in S[min(int(P.get('thumb',0) or 0),len(S)-1)].items() if k!='title'};sc.update({k:escape(str(sc[k])) for k in('name','status','sign','line1','line2','button','color') if k in sc})
    return cine.DEFS+cine._old()+(cine.SHOTS[sc['shot']](w,sc) if sc.get('shot') in cine.SHOTS else cine.scene(sc,w))
def cover(P,path,w):
    import resvg_py
    from PIL import Image,ImageEnhance
    global WHO_
    from collections import Counter
    n=Counter((s['lady'].get('who') or '') for s in P['scenes'] if isinstance(s.get('lady'),dict) and s['lady'].get('who')!='ngao');WHO_=(P.get('cover') or {}).get('who') or (n.most_common(1)[0][0] if n else '')      # เงาดำเป็นตัวรอง ขึ้นปกหน้าใกล้ไม่ได้
    W,H=(1920,1080) if w else (1080,1920);c=spec(P);S=P['scenes'];fs=S[min(int(P.get('thumb',0) or 0),len(S)-1)];fs={k:v for k,v in fs.items() if k not in('title','card','price','cta','src','big','list','circle')} if str(fs.get('shot')).startswith(('f_','r_','g_','x_')) and c['art']=='scene' else None;inner='' if fs else scene(P,W,H,w) if c['art']=='scene' else ART[c['art']](W,H,w,*([c['mood']] if c['art']=='road' and c.get('mood') else []))
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{inner}{label(c["text"],W,H,w,c["tag"])}</svg>'
    im=Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True,font_dirs=[os.path.join(HERE,'fonts')],font_family='Kanit')))).convert('RGBA' if fs else 'RGB')
    if c['art']=='scene' and fs:                                   # ฉากช่องตกปลา: ใช้เฟรมจริงจากคลิปเป็นพื้น
        import motion;q=motion.Scene(fs,w,6.,0).frame(3.2);bg=Image.fromarray(q[...,::-1].copy());bg=ImageEnhance.Brightness(bg).enhance(1.35) if str(fs.get('shot')).startswith('g_') or fs.get('shot')=='x_art' and not (fs.get('art') or {}).get('day') else bg;im=Image.alpha_composite(bg.convert('RGBA'),im).convert('RGB')
    elif c['art']=='scene': im=ImageEnhance.Brightness(im).enhance(1.25)
    im=ImageEnhance.Color(im).enhance(1.15)
    for q in(92,85,75,65):
        im.save(path,quality=q,subsampling=0)
        if os.path.getsize(path)<1900000: break      # YouTube รับภาพปกไม่เกิน 2 MB
def covers(P,base): cover(P,base+'_thumb.jpg',False);cover(P,base+'_thumb_wide.jpg',True)
if __name__=='__main__':
    P=json.load(open(sys.argv[1],encoding='utf-8'));os.makedirs(sys.argv[2],exist_ok=True);covers(P,os.path.join(sys.argv[2],os.path.splitext(os.path.basename(sys.argv[1]))[0]))
