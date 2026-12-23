"""โปรไฟล์และปกของช่อง ปลากินยัง / ห้องเล็กเป๊ะ / Nobody Told Norm   python3 studio/brand/channels.py โฟลเดอร์ปลายทาง"""
import sys,io,os;B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.path.join(B,'..'))
import cine as C,people as P,resvg_py
from PIL import Image,ImageDraw
O=sys.argv[1];K='#10131c'
G='''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2fa8e0"/><stop offset="1" stop-color="#c9f0ee"/></linearGradient><linearGradient id="wat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2aa5a0"/><stop offset="1" stop-color="#0b4f66"/></linearGradient>
<linearGradient id="fishg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#24352f"/><stop offset=".5" stop-color="#4f6b4a"/><stop offset=".62" stop-color="#e9e3c4"/><stop offset="1" stop-color="#fffbe8"/></linearGradient>
<linearGradient id="spc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a0b45"/><stop offset=".6" stop-color="#5a1f9c"/><stop offset="1" stop-color="#ff4fa0"/></linearGradient><radialGradient id="fire"><stop offset="0" stop-color="#fff3a8"/><stop offset=".45" stop-color="#ffb12e" stop-opacity=".9"/><stop offset="1" stop-color="#ff5a1f" stop-opacity="0"/></radialGradient></defs>'''
def out(svg,W,H,d,f):
    os.makedirs(f'{O}/{d}',exist_ok=True)
    b=bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{C.DEFS}{C._old()}{G}{svg}</svg>',skip_system_fonts=True,font_dirs=[os.path.join(B,'..','fonts')],font_family='Kanit'))
    im=Image.open(io.BytesIO(b)).convert('RGB');im.save(f'{O}/{d}/{f}',quality=93);return im
def T(x,y,z,c,t,s=K,w=900,k=.16): a=f'x="{x}" y="{y}" font-size="{z}" font-family="Kanit" font-weight="{w}" stroke-linejoin="round"';return f'<text {a} fill="{s}" stroke="{s}" stroke-width="{z*k:.0f}">{t}</text><text {a} fill="{c}">{t}</text>'
def g(x,y,s,i,r=0): return f'<g transform="translate({x},{y}) rotate({r}) scale({s})">{i}</g>'
# ---------- ปลากินยัง
def lake(W,H,hy):
    o=f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for i,(x,y,r) in enumerate(((.12,.35,60),(.42,.2,75),(.86,.3,66))): X,Y=W*x,hy*y;o+=f'<g fill="#fff" opacity=".9"><ellipse cx="{X}" cy="{Y}" rx="{r*2}" ry="{r*.5}"/><circle cx="{X-r*.5}" cy="{Y-r*.3}" r="{r*.6}"/><circle cx="{X+r*.4}" cy="{Y-r*.45}" r="{r*.75}"/></g>'
    n=int(W/90)+2
    o+=''.join(f'<ellipse cx="{i*90}" cy="{hy-10}" rx="85" ry="{46+(i*37)%50}" fill="#4f9a6a"/>' for i in range(n))+''.join(f'<ellipse cx="{i*90+40}" cy="{hy+6}" rx="75" ry="{26+(i*53)%34}" fill="#2f7a4d"/>' for i in range(n))
    o+=f'<rect y="{hy}" width="{W}" height="{H-hy}" fill="url(#wat)"/>'
    o+=''.join(f'<path d="M{(i*277)%W} {hy+26+(i*61)%max(1,int(H-hy-40))} h{60+(i*31)%90}" stroke="#bff3ec" stroke-width="6" stroke-linecap="round" opacity=".35"/>' for i in range(int(W/70)))
    return o
def snake():  # ปลาชะโด หัวหันซ้าย อ้าปาก
    o='<path d="M330 -40 Q440 -120 470 -70 Q450 0 480 70 Q430 110 330 40Z" fill="#33473d" stroke="#10131c" stroke-width="10" stroke-linejoin="round"/>'
    o+='<path d="M-90 -92 Q60 -170 300 -72 L320 -30 L-80 -60Z" fill="#3d564a" stroke="#10131c" stroke-width="10" stroke-linejoin="round"/>'+''.join(f'<path d="M{x} -{118-abs(x-90)*.16:.0f} l16 40" stroke="#10131c" stroke-width="5" opacity=".5"/>' for x in range(-40,290,46))
    o+='<path d="M60 80 Q180 140 300 62 L310 40 L60 60Z" fill="#8a9a6a" stroke="#10131c" stroke-width="10" stroke-linejoin="round"/>'
    o+='<path d="M-330 -66 Q-230 -112 -90 -98 Q160 -96 350 -36 L350 38 Q160 104 -80 100 Q-200 98 -268 78 L-300 60 Q-240 30 -214 -4 Q-262 -30 -330 -66Z" fill="url(#fishg)" stroke="#10131c" stroke-width="12" stroke-linejoin="round"/>'
    o+='<path d="M-322 -62 Q-256 -34 -214 -4 Q-240 30 -296 58 Q-222 46 -176 -2 Q-214 -46 -322 -62Z" fill="#c4434e" stroke="#10131c" stroke-width="7" stroke-linejoin="round"/>'
    o+=''.join(f'<path d="M{x} {y} l5 {17*d} l10 {-13*d}Z" fill="#fff"/>' for x,y,d in((-300,-58,1),(-274,-49,1),(-250,-38,1),(-282,50,-1),(-258,38,-1),(-238,24,-1)))
    o+='<path d="M-140 12 Q0 -10 100 6 T345 4" fill="none" stroke="#15201c" stroke-width="22" stroke-linecap="round" stroke-dasharray="58 20"/>'
    o+='<path d="M-120 -86 Q-84 0 -116 92" fill="none" stroke="#10131c" stroke-width="8" opacity=".65"/><path d="M-96 28 Q-30 26 -14 66 Q-50 84 -98 62Z" fill="#8a9a6a" stroke="#10131c" stroke-width="8"/>'
    return o+'<circle cx="-206" cy="-62" r="23" fill="#ffd23a" stroke="#10131c" stroke-width="7"/><circle cx="-210" cy="-62" r="10" fill="#10131c"/><circle cx="-214" cy="-67" r="4" fill="#fff"/>'
def splash(s=1): return '<g fill="#e9fffb" stroke="#5cc9c6" stroke-width="6">'+''.join(f'<path d="M{x} 0 q{-w} {-h*.6} {d} {-h} q{w*.4} {h*.5} {w} {h}Z"/>' for x,w,h,d in((-190,60,150,-50),(-110,56,220,-16),(-20,60,130,10),(60,58,200,30),(130,60,130,60)))+''.join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x,y,r in((-250,-170,13),(-160,-240,10),(200,-190,14),(120,-250,10)))+'<ellipse cx="0" cy="4" rx="260" ry="28"/></g>'
def angler(mood='smile',full=False):
    m=P.man(0,0,1,1,mood,'hero','',full)
    for a,b in(('#2f5f9c','#e8742c'),('#234a7c','#a84a14'),('#14111d','#2a1a14'),('#3a4a66','#5a4034')): m=m.replace(a,b)
    vest='<path d="M-214 420 Q-200 330 -110 296 L-60 960 L-250 960Z M214 420 Q200 330 110 296 L60 960 L250 960Z" fill="#3f5b3a" stroke="#10131c" stroke-width="7" stroke-linejoin="round"/><rect x="-196" y="470" width="96" height="86" rx="10" fill="#56774d" stroke="#10131c" stroke-width="6"/><rect x="100" y="470" width="96" height="86" rx="10" fill="#56774d" stroke="#10131c" stroke-width="6"/>' if not full else ''
    hat='<path d="M-150 -132 Q-146 -304 0 -306 Q146 -304 150 -132Z" fill="#cdb98a" stroke="#10131c" stroke-width="9"/><path d="M-152 -166 Q0 -134 152 -166 L150 -128 Q0 -98 -150 -128Z" fill="#6b5a35"/><path d="M-148 -142 Q0 -104 148 -142 Q226 -112 236 -76 Q0 -112 -236 -76 Q-226 -112 -148 -142Z" fill="#dccb9f" stroke="#10131c" stroke-width="9" stroke-linejoin="round"/>'
    return m+vest+hat
# ---------- ห้องเล็กเป๊ะ  ห้องมองเฉียง (isometric)
def iso(x,y,z): return (x-y)*.866,(x+y)*.5-z
def poly(ps,c,sw=5): return '<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in(iso(*p) for p in ps))+f'Z" fill="{c}" stroke="#23413d" stroke-width="{sw}" stroke-linejoin="round"/>'
def box(x,y,z,a,b,h,t,l,r): return poly([(x,y+b,z),(x+a,y+b,z),(x+a,y+b,z+h),(x,y+b,z+h)],l)+poly([(x+a,y,z),(x+a,y+b,z),(x+a,y+b,z+h),(x+a,y,z+h)],r)+poly([(x,y,z+h),(x+a,y,z+h),(x+a,y+b,z+h),(x,y+b,z+h)],t)
def room():
    o=box(-14,-14,-22,428,428,22,'#e9c48c','#b98a50','#a3763f')
    o+=poly([(0,0,0),(400,0,0),(400,0,330),(0,0,330)],'#fff4dc')+poly([(0,0,0),(0,400,0),(0,400,330),(0,0,330)],'#ffe3b0')
    o+=''.join(poly([(0,i*50,0),(400,i*50,0)],'none',2) for i in range(1,8))
    o+=poly([(0,150,150),(0,270,150),(0,270,280),(0,150,280)],'#9bdcf0')+poly([(0,210,150),(0,210,280)],'none')+poly([(0,150,215),(0,270,215)],'none')
    # ชั้นลอยติดผนังขวา
    for z,it in((235,((40,'#e8694a',44),(78,'#2f9e8f',34),(112,'#ffc53a',50))),(150,((44,'#ffc53a',34),(84,'#7a6bd0',46)))):
        o+=box(30,0,z,150,46,10,'#d9a05c','#a8733a','#8f5f2c')
        o+=''.join(box(x,6,z+10,28,30,h,c,c,c) for x,c,h in it)
    # เตียงมีลิ้นชักใต้เตียง
    o+=box(215,20,0,175,290,62,'#f5efe2','#c98f4e','#b07a3c')
    for i in(0,1): o+=poly([(390,40+i*135,10),(390,160+i*135,10),(390,160+i*135,50),(390,40+i*135,50)],'#e0ab68')
    o+=box(215,20,62,175,290,30,'#ffffff','#e8e2d4','#ddd5c4')+box(232,34,92,140,62,18,'#fff','#e9e3d6','#ddd6c6')+box(213,130,64,179,182,34,'#2f9e8f','#247c70','#1f6d62')
    # ตู้ลิ้นชัก + ต้นไม้
    o+=box(20,280,0,110,96,120,'#fff','#f0e8d8','#e2d8c4')
    for i in(0,1,2): o+=poly([(26,376,8+i*38),(124,376,8+i*38),(124,376,38+i*38),(26,376,38+i*38)],'#ffd98a',4)
    X,Y=iso(75,328,120);o+=f'<path d="M{X-24} {Y-34} h48 l-8 40 h-32Z" fill="#e8694a" stroke="#23413d" stroke-width="5" stroke-linejoin="round"/>'+''.join(f'<ellipse cx="{X+a}" cy="{Y-66}" rx="13" ry="38" transform="rotate({a*1.5} {X} {Y-34})" fill="#3fae5f" stroke="#23413d" stroke-width="5"/>' for a in(-22,22,0))
    return o
def tick(r=100): return f'<circle r="{r}" fill="#ff6a3d" stroke="#fff" stroke-width="{r*.13}"/><path d="M{-r*.45} {r*.03} L{-r*.1} {r*.38} L{r*.48} {-r*.34}" fill="none" stroke="#fff" stroke-width="{r*.24}" stroke-linecap="round" stroke-linejoin="round"/>'
def wall(W,H):
    o=f'<rect width="{W}" height="{H}" fill="#1f8a7d"/>'
    return o+''.join(f'<rect x="{i*160}" width="80" height="{H}" fill="#fff" opacity=".045"/>' for i in range(int(W/160)+1))
# ---------- Nobody Told Norm
def space(W,H,cx,cy,R):
    o=f'<rect width="{W}" height="{H}" fill="url(#spc)"/>'+''.join(f'<circle cx="{(i*397)%W}" cy="{(i*211)%int(H*.7)}" r="{2+i%3}" fill="#fff" opacity=".8"/>' for i in range(int(W/22)))
    o+=f'<circle cx="{cx}" cy="{cy}" r="{R*2}" fill="url(#fire)"/>'
    # ดวงจันทร์แตก
    o+=f'<g stroke="{K}" stroke-width="{R*.045}" stroke-linejoin="round"><g transform="translate({cx},{cy}) scale({R/100})"><path d="M8 -100 A100 100 0 1 0 -8 99 L14 62 L-16 30 L18 -8 L-12 -44Z" fill="#fff0c2" stroke-width="5"/><circle cx="-52" cy="-26" r="17" fill="#e6cf92" stroke-width="4"/><circle cx="-34" cy="42" r="11" fill="#e6cf92" stroke-width="4"/><path d="M38 -94 A100 100 0 0 1 30 100 L46 62 L18 32 L50 -6 L20 -42Z" transform="translate(16,-6) rotate(7)" fill="#fff0c2" stroke-width="5"/><circle cx="86" cy="10" r="14" fill="#e6cf92" stroke-width="4"/><path d="M4 -132 l22 -14 l12 20 l-20 12Z M118 -86 l20 -4 l2 20 l-18 4Z M6 122 l18 8 l-8 18 l-18 -8Z" fill="#ffd25a" stroke-width="4"/></g></g>'
    return o
def city(W,H,hy):
    o=f'<rect y="{hy-8}" width="{W}" height="{H}" fill="#2a1260"/>';x=-20;i=0
    while x<W: w=70+(i*47)%80;h=60+(i*83)%150;o+=f'<rect x="{x}" y="{hy-h}" width="{w}" height="{H}" fill="#2a1260"/>'+''.join(f'<rect x="{x+14+a*26}" y="{hy-h+18+b*34}" width="12" height="16" fill="{"#38f0ff" if (a+b+i)%3 else "#ffe14a"}" opacity=".85"/>' for a in range(int((w-20)/26)) for b in range(int(h/34)+1) if (a*3+b*5+i)%4);x+=w+6;i+=1
    return o
def norm():
    st=f'stroke="{K}" stroke-width="13" stroke-linejoin="round" stroke-linecap="round"'
    o=f'<path d="M-60 150 Q-230 190 -262 380 L-290 900 L290 900 L262 380 Q230 190 60 150Z" fill="#19c7d9" {st}/><path d="M-96 172 Q0 268 96 172 Q120 220 70 262 Q0 304 -70 262 Q-120 220 -96 172Z" fill="#0f97a8" {st}/><path d="M-36 280 v96 M36 280 v96" stroke="#fff" stroke-width="11" stroke-linecap="round"/>'
    o+=f'<ellipse cx="-190" cy="6" rx="30" ry="40" fill="#f2b98f" {st}/><ellipse cx="190" cy="6" rx="30" ry="40" fill="#f2b98f" {st}/><ellipse rx="188" ry="180" fill="#ffd0a6" {st}/>'
    o+=f'<path d="M-184 -40 Q-200 -210 -20 -214 Q30 -262 70 -236 Q56 -226 60 -208 Q196 -196 184 -40 Q150 -96 90 -106 Q0 -76 -84 -112 Q-150 -100 -184 -40Z" fill="#ff8a1f" {st}/>'
    for s in(-1,1): o+=f'<circle cx="{s*74}" cy="4" r="58" fill="#fff" {st}/><circle cx="{s*74}" cy="10" r="15" fill="{K}"/><path d="M{s*74-58} 0 A58 58 0 0 1 {s*74+58} 0Z" fill="#ffd0a6" {st}/>'
    o+=f'<path d="M-16 0 h32" {st}/><path d="M-34 104 h68" {st}/>'
    # แก้วกาแฟ
    o+=f'<g transform="translate(168,330)"><path d="M66 -34 q60 0 54 44 q-6 40 -58 36" fill="none" {st}/><path d="M-70 -72 h140 l-10 150 q-60 18 -120 0Z" fill="#fff" {st}/><ellipse cy="-72" rx="70" ry="17" fill="#6b3a1e" {st}/><path d="M-82 6 q-20 40 14 62 h64 q22 -18 4 -36 q18 -18 -4 -34 q-40 -14 -78 8Z" fill="#ffd0a6" {st}/><path d="M-24 -110 q-22 -28 0 -54 M22 -112 q-20 -30 4 -60" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".85"/></g>'
    return o
S=[]
d='ช่อง ปลากินยัง';sub='การ์ตูนสอนตกปลา รู้ไว้ก่อนเหวี่ยงเบ็ด'
a=out(lake(1000,1000,560)+g(800,800,.85,splash())+g(775,570,.86,snake(),62)+g(335,560,1.12,angler()),1000,1000,d,'โปรไฟล์.jpg')
W,H=2560,1440;b=out(lake(W,H,800)+g(1850,890,.62,splash())+g(1850,735,.50,snake(),40)+g(1535,750,.66,angler())+T(545,745,176,'#ffe11a','ปลากินยัง','#0b3a4f')+T(553,840,47,'#ffffff',sub,'#0b3a4f',700),W,H,d,'ปก YouTube.jpg')
W,H=1640,624;c=out(lake(W,H,350)+g(1270,470,.62,splash())+g(1275,335,.42,snake(),34)+g(1065,345,.50,angler())+T(290,320,122,'#ffe11a','ปลากินยัง','#0b3a4f')+T(296,388,33,'#ffffff',sub,'#0b3a4f',700),W,H,d,'ปก Facebook.jpg');S+=[(a,b,c)]
d='ช่อง ห้องเล็กเป๊ะ';sub='ของจัดห้อง ใช้ดี ราคาเบา'
a=out(wall(1000,1000)+g(500,430,1.02,room())+g(735,745,1,tick(105)),1000,1000,d,'โปรไฟล์.jpg')
W,H=2560,1440;b=out(wall(W,H)+g(1740,697,.50,room())+g(1905,850,1,tick(44))+T(545,740,186,'#ffffff','ห้องเล็กเป๊ะ','#0d4a43')+T(555,850,60,'#ffe08a',sub,'#0d4a43',700),W,H,d,'ปก YouTube.jpg')
W,H=1640,624;c=out(wall(W,H)+g(1150,300,.68,room())+T(290,320,124,'#ffffff','ห้องเล็กเป๊ะ','#0d4a43')+T(296,396,44,'#ffe08a',sub,'#0d4a43',700),W,H,d,'ปก Facebook.jpg');S+=[(a,b,c)]
d='ช่อง Nobody Told Norm'
a=out(space(1000,1000,690,300,190)+city(1000,1000,760)+g(430,560,1.25,norm()),1000,1000,d,'Profile.jpg')
W,H=2560,1440;b=out(space(W,H,1870,650,105)+city(W,H,960)+g(1630,680,.54,norm())+T(545,690,150,'#ffe14a','Nobody',k=.17)+T(545,840,150,'#ffffff','Told Norm',k=.17),W,H,d,'YouTube banner.jpg');S+=[(a,b,None)]
s=Image.new('RGB',(1500,1260),(24,26,30));m=Image.new('L',(400,400),0);ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255)
for i,(a,b,c) in enumerate(S):
    y=10+i*415;s.paste(a.resize((400,400)),(10,y),m);s.paste(a.resize((56,56),Image.LANCZOS),(420,y),m.resize((56,56)));s.paste(b.crop((507,508,2053,931)).resize((1000,274)),(490,y))
    s.paste(b.resize((220,124)),(490,y+280))
    if c:s.paste(c.resize((320,122)),(730,y+280))
s.save('/tmp/chan.png')
