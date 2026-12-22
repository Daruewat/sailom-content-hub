"""ฉากแนวนอน 1920x1080 วาดใหม่ทั้งเฟรม (ไม่ใช่ครอปหรือเติมขอบจากแนวตั้ง)"""
import random
import rider
from rider import OL,F
from tuppa_style import pine
W,H=1920,1080
GY=905  # ระดับเท้าตัวละคร

def forest_road():
    r=random.Random(4)
    b='<rect width="1920" height="1080" fill="#080918"/><circle cx="1690" cy="150" r="170" fill="url(#mglow)"/><path d="M1690 104 A46 46 0 1 0 1722 184 A38 38 0 1 1 1690 104Z" fill="#d9dcc4"/>'
    b+=''.join(f'<circle cx="{r.randint(0,1920)}" cy="{r.randint(0,380)}" r="{r.choice([1.5,2,2.5])}" fill="#fff" opacity="{r.uniform(.3,.8):.2f}"/>' for _ in range(90))
    for i in range(16): b+=pine(i*128+r.randint(-24,24),650,r.randint(330,440),"#161b36")
    for i in range(13): b+=pine(i*160+r.randint(-20,20),700,r.randint(170,250),"#0c0f20")
    b+='<rect y="680" width="1920" height="400" fill="#14151f"/><polygon points="700,680 1220,680 2050,1080 -130,1080" fill="#1e2030"/>'
    for y0,y1 in((700,735),(770,825),(880,960)):
        a,c=4+(y0-680)*.05,4+(y1-680)*.05
        b+=f'<polygon points="{960-a:.0f},{y0} {960+a:.0f},{y0} {960+c:.0f},{y1} {960-c:.0f},{y1}" fill="#cfcdb9" opacity=".5"/>'
    return b

def road(moon=True):
    b='<rect width="1920" height="1080" fill="#06070c"/>'
    if moon: b+='<circle cx="1600" cy="120" r="150" fill="url(#mglow)"/><circle cx="1600" cy="120" r="42" fill="#7c8190"/>'
    b+='<rect y="240" width="1920" height="470" fill="#10121a"/>'
    for i in range(12):
        x=30+i*160
        b+=f'<rect x="{x}" y="320" width="120" height="380" fill="#1a1c26" stroke="#090a10" stroke-width="3"/>'+''.join(f'<line x1="{x}" y1="{355+k*42}" x2="{x+120}" y2="{355+k*42}" stroke="#0b0c12" stroke-width="4"/>' for k in range(8))
    b+=''.join(f'<rect x="{px}" y="120" width="16" height="590" fill="#0c0d13"/><rect x="{px-90}" y="160" width="196" height="12" fill="#0c0d13"/>' for px in(200,900,1600))
    b+='<path d="M0 190 Q500 270 960 170 T1920 190 M0 220 Q500 300 960 200 T1920 220" stroke="#0a0a10" stroke-width="3" fill="none"/>'
    b+='<rect y="710" width="1920" height="370" fill="#15161d"/><rect y="700" width="1920" height="14" fill="#262836"/>'
    return b+''.join(f'<rect x="{x}" y="950" width="120" height="12" fill="#c9c7b8" opacity=".5"/>' for x in range(-20,1920,260))

def shopfront(sign='ข้าวต้มโต้รุ่ง'):
    b='<rect width="1920" height="1080" fill="url(#wall)"/>'
    b+=f'<rect x="560" y="30" width="800" height="140" rx="6" fill="#4a1d22" stroke="{OL}" stroke-width="8"/><rect x="573" y="43" width="774" height="114" fill="none" stroke="#7a2e34" stroke-width="3"/><text x="960" y="137" text-anchor="middle" font-size="100" {F} fill="#e4b24a">{sign}</text>'
    for i in range(32):
        c='#f4f6fa' if i%2==0 else '#3a6fb8'
        b+=f'<rect x="{i*60}" y="196" width="60" height="90" fill="{c}"/><path d="M{i*60} 285 q30 36 60 0z" fill="{c}"/>'
    b+='<rect y="188" width="1920" height="10" fill="#101018"/>'
    b+='<rect x="1580" y="350" width="190" height="200" fill="#e8ebef" stroke="#444" stroke-width="3"/>'+''.join(f'<line x1="1600" y1="{390+i*28}" x2="1750" y2="{390+i*28}" stroke="#7b8190" stroke-width="5"/>' for i in range(5))
    b+=f'<ellipse cx="960" cy="520" rx="230" ry="48" fill="#d9dde3"/><rect x="730" y="470" width="460" height="56" fill="#c9ced6"/><rect x="300" y="535" width="1320" height="205" fill="#4b4f5e" stroke="{OL}" stroke-width="6"/><rect x="300" y="722" width="1320" height="26" fill="#2a2c36"/>'
    for cx,col in((480,'#c85a3a'),(1440,'#d6b24a')): b+=f'<ellipse cx="{cx}" cy="575" rx="90" ry="24" fill="#f1efe8" stroke="{OL}" stroke-width="4"/><ellipse cx="{cx}" cy="571" rx="64" ry="15" fill="{col}"/>'
    for sx in(820,910,1010,1100): b+=f'<path d="M{sx} 465 q-18 -34 0 -68 q18 -34 0 -68" fill="none" stroke="#dfe6ef" stroke-width="5" opacity=".55" stroke-linecap="round"/>'
    b+='<line x1="420" y1="290" x2="420" y2="370" stroke="#111" stroke-width="4"/><circle cx="420" cy="390" r="24" fill="#ffe7a8"/><circle cx="420" cy="390" r="320" fill="url(#glow)" opacity=".7"/>'
    b+='<rect y="748" width="1920" height="332" fill="url(#floor)"/>'
    b+=''.join(f'<line x1="{i}" y1="748" x2="{(i-960)*1.7+960:.0f}" y2="1080" stroke="#000" stroke-width="3" opacity=".35"/>' for i in range(0,1921,120))
    return b+''.join(f'<line x1="0" y1="{y}" x2="1920" y2="{y}" stroke="#000" stroke-width="3" opacity=".3"/>' for y in(785,835,900,985))

def phone(a,b_,btn):
    return '<rect width="1920" height="1080" fill="#07080c"/><g transform="translate(554,-55) scale(.75)">'+rider.phone(a,b_,btn).replace('<rect width="1080" height="1920" fill="#07080c"/>','')+'</g>'

def place(c):
    """พิกัดแนวตั้ง (1080x1920) -> จัดวางใหม่ในเฟรมกว้าง; ใส่ค่า "wide":{x,y,s} ในตัวละครเพื่อกำหนดเองได้"""
    x,y,s=c.get('x',540),c.get('y',1380),c.get('s',1.5)
    if s>=2.5: q=dict(x=960+(x-540)*1.4,y=470+335*2.35,s=2.35)       # โคลสอัพ: หน้าอยู่กลางจอ
    else: q=dict(x=960+(x-540)*1.6,y=GY+(y-1400)*.35,s=s*.95)
    q.update(c.get('wide') or {});return {**c,**q}

def frame(inner,sub=None,ttl=None):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{rider.defs()}{inner}<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    st=f'text-anchor="middle" {F} stroke="#000" paint-order="stroke" stroke-linejoin="round"'
    if ttl: s+=f'<text x="960" y="110" font-size="68" fill="#ffd633" stroke-width="10" {st}>{ttl}</text>'
    n=len(sub or [])
    for i,l in enumerate(sub or []): s+=f'<text x="960" y="{1015-(n-1-i)*62}" font-size="{54 if n==1 else 50}" fill="#fff" stroke-width="9" {st}>{l}</text>'
    return s+'</svg>'
