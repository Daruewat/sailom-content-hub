"""รูปช่อง: เจ๋ง (hero เสื้อฟ้า) อยู่หน้า ผียืนข้างหลัง   python3 studio/brand/channel_tuppa.py ชื่อช่อง โฟลเดอร์ปลายทาง"""
import sys,io,os;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
import cine as C,people as P,resvg_py
from PIL import Image,ImageDraw
NAME,OUT=sys.argv[1],sys.argv[2];os.makedirs(OUT,exist_ok=True);F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fonts');SUB='การ์ตูนผีไทย เรื่องสั้นจบในไม่กี่ตอน'
def out(svg,W,H,f):
    b=bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{C.DEFS}{C._old()}{svg}</svg>',skip_system_fonts=True,font_dirs=[F],font_family='Kanit'));im=Image.open(io.BytesIO(b)).convert('RGB');im.save(f'{OUT}/{f}',quality=93);return im
def T(x,y,z,c,t,w=900,k=.16): a=f'x="{x}" y="{y}" font-size="{z}" font-family="Kanit" font-weight="{w}" stroke-linejoin="round"';return f'<text {a} fill="#000" stroke="#000" stroke-width="{z*k:.0f}">{t}</text><text {a} fill="{c}">{t}</text>'
def V(W,H): return f'<rect width="{W}" height="{H}" fill="url(#vig2)"/>'
a=out(C.night(1000,1000,820,7,0,None,False)+C.glow(700,330,430,'red',1)+P.ghost(735,345,.98)+P.man(400,560,1.42,1,'shock'),1000,1000,'โปรไฟล์.jpg')
W,H=2560,1440
b=out(C.night(W,H,860,11,.8,(700,250),True)+C.road(W,H,860,1640,1.1,0,1.1)+C.glow(1862,660,380,'red',1)+P.ghost(1862,680,.66,full=True)+P.man(1585,745,.80,1,'shock',full=True)+V(W,H)+T(545,745,200,'#ffe11a',NAME)+T(555,850,56,'#ffffff',SUB,700),W,H,'ปก YouTube.jpg')
W,H=1640,624
c=out(C.night(W,H,430,11,.72,(420,110),True)+C.road(W,H,430,1080,1.1,0,1.1)+C.glow(1235,300,280,'red',1)+P.ghost(1235,300,.50,full=True)+P.man(1040,345,.60,1,'shock',full=True)+V(W,H)+T(290,330,136,'#ffe11a',NAME)+T(296,402,37,'#ffffff',SUB,700),W,H,'ปก Facebook.jpg')
s=Image.new('RGB',(1500,900),(24,26,30));m=Image.new('L',(400,400),0);ImageDraw.Draw(m).ellipse((0,0,399,399),fill=255);s.paste(a.resize((400,400)),(10,10),m);s.paste(a.resize((56,56),Image.LANCZOS),(425,20),m.resize((56,56)))
s.paste(b.crop((507,508,2053,931)).resize((1000,274)),(490,90));s.paste(b.resize((800,450)),(10,430));s.paste(c.resize((670,255)),(820,430));s.save('/tmp/chan.png')
