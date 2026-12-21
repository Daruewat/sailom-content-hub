import math,random
W,H=1080,1920
OL="#15131c"; SW=6
F="font-family=\"Sarabun,Loma\" font-weight=\"700\""

def defs():
    return '''<defs>
<radialGradient id="glow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd98a" stop-opacity=".95"/><stop offset=".25" stop-color="#ffcf70" stop-opacity=".35"/><stop offset="1" stop-color="#ffcf70" stop-opacity="0"/></radialGradient>
<radialGradient id="vig" cx="50%" cy="46%" r="75%"><stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient>
<radialGradient id="mglow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#dfe6ff" stop-opacity=".5"/><stop offset="1" stop-color="#dfe6ff" stop-opacity="0"/></radialGradient>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#262a36"/><stop offset="1" stop-color="#14151d"/></linearGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2b36"/><stop offset="1" stop-color="#0d0d13"/></linearGradient>
</defs>'''

def line(x1,y1,x2,y2,w=12,c=OL): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'

def eyes(kind,ey=-335):
    if kind=='sleepy':  # half-lidded
        o=''
        for sx in(-38,38):
            o+=f'<ellipse cx="{sx}" cy="{ey}" rx="19" ry="9" fill="#fff" stroke="{OL}" stroke-width="3"/><circle cx="{sx}" cy="{ey+2}" r="6" fill="{OL}"/><path d="M{sx-24} {ey-3} Q{sx} {ey-14} {sx+24} {ey-3}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
        return o+f'<line x1="-12" y1="{ey+44}" x2="12" y2="{ey+44}" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>'
    if kind=='smile':
        o=''
        for sx in(-38,38): o+=f'<path d="M{sx-16} {ey+2} Q{sx} {ey-16} {sx+16} {ey+2}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
        return o+f'<path d="M-26 {ey+32} Q0 {ey+58} 26 {ey+32}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/>'
    if kind=='shock':
        o=''
        for sx in(-38,38): o+=f'<circle cx="{sx}" cy="{ey}" r="21" fill="#fff" stroke="{OL}" stroke-width="4"/><circle cx="{sx}" cy="{ey}" r="5" fill="{OL}"/>'
        return o+f'<path d="M62 {ey-30} q8 18 -2 30 q-12 -6 2 -30z" fill="#9fd8ff" stroke="{OL}" stroke-width="3"/><ellipse cx="0" cy="{ey+44}" rx="8" ry="11" fill="{OL}"/>'
    if kind=='ghost':
        o=''
        for sx in(-38,38): o+=f'<ellipse cx="{sx}" cy="{ey}" rx="30" ry="34" fill="#2a2a2f" opacity=".9"/><circle cx="{sx}" cy="{ey+4}" r="10" fill="#e8222a"/>'
        return o+f'<path d="M-40 {ey+46} Q0 {ey+84} 40 {ey+46}" fill="none" stroke="{OL}" stroke-width="7" stroke-linecap="round"/>'
    if kind=='ghostsoft':
        o=''
        for sx in(-38,38): o+=f'<path d="M{sx-18} {ey+4} Q{sx} {ey-14} {sx+18} {ey+4}" fill="none" stroke="{OL}" stroke-width="6" stroke-linecap="round"/><ellipse cx="{sx}" cy="{ey+16}" rx="30" ry="22" fill="#3a3a40" opacity=".55"/>'
        return o+f'<ellipse cx="0" cy="{ey+52}" rx="12" ry="16" fill="{OL}"/>'
    return ''

def person(x,y,s,role,face):
    skin={'rider':'#efe2d6','shop':'#e9b88c','ghost':'#c9ccd1'}[role]
    b=f'<g transform="translate({x},{y}) scale({s})">'
    b+='<ellipse cx="0" cy="6" rx="86" ry="14" fill="#000" opacity=".45"/>'
    # legs
    legc={'rider':'#1b1c24','shop':'#1b1c24','ghost':'#2b2433'}[role]
    b+=line(-26,-110,-26,-6,14,legc)+line(26,-110,26,-6,14,legc)
    b+=f'<ellipse cx="-30" cy="0" rx="26" ry="9" fill="{OL}"/><ellipse cx="30" cy="0" rx="26" ry="9" fill="{OL}"/>'
    if role=='rider': b+='<rect x="-92" y="-300" width="62" height="160" rx="24" fill="#176b3c" stroke="'+OL+'" stroke-width="5"/>'
    # arms
    armc=OL
    b+=f'<path d="M-52 -222 Q-92 -170 -84 -120" fill="none" stroke="{armc}" stroke-width="12" stroke-linecap="round"/><path d="M52 -222 Q92 -170 84 -120" fill="none" stroke="{armc}" stroke-width="12" stroke-linecap="round"/>'
    b+=f'<circle cx="-84" cy="-114" r="13" fill="#f3e9df" stroke="{OL}" stroke-width="4"/><circle cx="84" cy="-114" r="13" fill="#f3e9df" stroke="{OL}" stroke-width="4"/>'
    # body
    if role=='rider':
        b+=f'<rect x="-62" y="-262" width="124" height="170" rx="52" fill="#1f8a4c" stroke="{OL}" stroke-width="{SW}"/><rect x="-62" y="-170" width="124" height="14" fill="#d9e0d6" opacity=".85"/><path d="M-22 -262 L0 -226 L22 -262" fill="none" stroke="{OL}" stroke-width="4"/><rect x="14" y="-218" width="30" height="26" rx="5" fill="none" stroke="#0e5a30" stroke-width="3"/>'
    elif role=='shop':
        b+=f'<rect x="-62" y="-262" width="124" height="170" rx="52" fill="#b9413f" stroke="{OL}" stroke-width="{SW}"/><rect x="-42" y="-200" width="84" height="104" rx="22" fill="#385d9a" stroke="{OL}" stroke-width="4"/><rect x="-18" y="-170" width="36" height="30" rx="5" fill="none" stroke="#223a66" stroke-width="3"/>'
    else:
        b+=f'<path d="M-62 -250 Q-70 -92 -80 -50 L80 -50 Q70 -92 62 -250Z" fill="#6c4d86" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
    # head
    hy=-335
    if role=='ghost': b+=f'<circle cx="0" cy="{hy-70}" r="44" fill="#e8e8ea" stroke="{OL}" stroke-width="5"/>'
    b+=f'<circle cx="0" cy="{hy}" r="102" fill="{skin}" stroke="{OL}" stroke-width="{SW+1}"/>'
    if role=='rider':
        b+=f'<path d="M-104 {hy-6} A104 104 0 0 1 104 {hy-6} L104 {hy-34} A104 104 0 0 0 -104 {hy-34}Z" fill="#1f8a4c"/>'
        b+=f'<path d="M-102 {hy-12} A102 102 0 0 1 102 {hy-12} Z" fill="#1f8a4c" stroke="{OL}" stroke-width="{SW}"/><rect x="-104" y="{hy-48}" width="208" height="26" rx="8" fill="#2d3a55" stroke="{OL}" stroke-width="4"/>'
        b+=f'<line x1="-96" y1="{hy-14}" x2="-84" y2="{hy+70}" stroke="#fff" stroke-width="3" opacity=".7"/><line x1="96" y1="{hy-14}" x2="84" y2="{hy+70}" stroke="#fff" stroke-width="3" opacity=".7"/>'
    elif role=='shop':
        b+=f'<circle cx="86" cy="{hy-92}" r="40" fill="#1d1820" stroke="{OL}" stroke-width="5"/><path d="M-102 {hy-8} Q-92 {hy-110} 0 {hy-108} Q92 {hy-110} 102 {hy-8} Q60 {hy-52} 0 {hy-48} Q-60 {hy-52} -102 {hy-8}Z" fill="#1d1820" stroke="{OL}" stroke-width="5"/>'+''.join(f'<line x1="{a}" y1="{hy-98}" x2="{a*1.05+3}" y2="{hy-62}" stroke="#4a4150" stroke-width="3"/>' for a in(-50,-20,14,46))
    else:
        b+=f'<path d="M-100 {hy-10} Q-96 {hy-98} 0 {hy-100} Q96 {hy-98} 100 {hy-10} Q50 {hy-56} 0 {hy-52} Q-50 {hy-56} -100 {hy-10}Z" fill="#eceff3" stroke="{OL}" stroke-width="5"/>'
    b+=eyes(face,hy+0)
    b+='</g>'
    return b

def bag(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})"><path d="M-62 -150 Q-72 -40 -56 0 L56 0 Q72 -40 62 -150Z" fill="#cfd6dd" opacity=".85" stroke="{OL}" stroke-width="5"/><rect x="-46" y="-90" width="92" height="82" rx="8" fill="#f1efe8" stroke="{OL}" stroke-width="3"/><ellipse cx="0" cy="-86" rx="46" ry="10" fill="#e7dfc8"/><circle cx="-10" cy="-88" r="3" fill="#6aa84f"/><circle cx="10" cy="-86" r="3" fill="#6aa84f"/><circle cx="-26" cy="-168" r="22" fill="none" stroke="#e8edf2" stroke-width="7"/><circle cx="26" cy="-168" r="22" fill="none" stroke="#e8edf2" stroke-width="7"/></g>'''

def subtitle(lines,y=1500):
    t=''
    for i,l in enumerate(lines):
        t+=f'<text x="540" y="{y+i*74}" text-anchor="middle" font-size="58" {F} fill="#fff" stroke="#000" stroke-width="9" paint-order="stroke" stroke-linejoin="round">{l}</text>'
    return t

def title(txt):
    return f'<text x="540" y="210" text-anchor="middle" font-size="64" {F} fill="#ffd633" stroke="#000" stroke-width="10" paint-order="stroke" stroke-linejoin="round">{txt}</text>'

def shopfront(sign='ข้าวต้มโต้รุ่ง'):
    b='<rect width="1080" height="1920" fill="url(#wall)"/>'
    b+=f'<rect x="120" y="160" width="840" height="170" rx="6" fill="#4a1d22" stroke="{OL}" stroke-width="8"/><rect x="134" y="174" width="812" height="142" fill="none" stroke="#7a2e34" stroke-width="3"/><text x="540" y="286" text-anchor="middle" font-size="124" {F} fill="#e4b24a">{sign}</text>'
    # awning
    for i in range(18):
        c='#f4f6fa' if i%2==0 else '#3a6fb8'
        b+=f'<rect x="{i*60}" y="360" width="60" height="150" fill="{c}"/><path d="M{i*60} 510 q30 40 60 0z" fill="{c}"/>'
    b+='<rect y="352" width="1080" height="10" fill="#101018"/>'
    # counter + pots
    b+=f'<rect x="60" y="760" width="900" height="300" fill="#4b4f5e" stroke="{OL}" stroke-width="6"/><rect x="60" y="1040" width="900" height="30" fill="#2a2c36"/>'
    b+='<ellipse cx="500" cy="740" rx="230" ry="52" fill="#d9dde3"/><rect x="270" y="690" width="460" height="60" fill="#c9ced6"/>'
    for cx,col in((170,'#c85a3a'),(860,'#d6b24a')): b+=f'<ellipse cx="{cx}" cy="810" rx="90" ry="26" fill="#f1efe8" stroke="{OL}" stroke-width="4"/><ellipse cx="{cx}" cy="806" rx="64" ry="16" fill="{col}"/>'
    # steam
    for sx in(210,300,600,700): b+=f'<path d="M{sx} 690 q-20 -40 0 -80 q20 -40 0 -80" fill="none" stroke="#dfe6ef" stroke-width="5" opacity=".55" stroke-linecap="round"/>'
    # bulb + glow
    b+='<line x1="330" y1="510" x2="330" y2="620" stroke="#111" stroke-width="4"/><circle cx="330" cy="640" r="24" fill="#ffe7a8"/><circle cx="330" cy="640" r="320" fill="url(#glow)" opacity=".7"/>'
    b+='<rect x="760" y="580" width="190" height="200" fill="#e8ebef" stroke="#444" stroke-width="3"/>'+''.join(f'<line x1="780" y1="{620+i*28}" x2="930" y2="{620+i*28}" stroke="#7b8190" stroke-width="5"/>' for i in range(5))
    # floor tiles
    b+='<rect y="1070" width="1080" height="850" fill="url(#floor)"/>'
    for i in range(0,1081,120): b+=f'<line x1="{i}" y1="1070" x2="{(i-540)*1.9+540}" y2="1920" stroke="#000" stroke-width="3" opacity=".35"/>'
    for yy in(1130,1210,1310,1440,1600,1800): b+=f'<line x1="0" y1="{yy}" x2="1080" y2="{yy}" stroke="#000" stroke-width="3" opacity=".3"/>'
    return b

def road(moon=True):
    b='<rect width="1080" height="1920" fill="#06070c"/>'
    if moon: b+='<circle cx="860" cy="170" r="150" fill="url(#mglow)"/><circle cx="860" cy="170" r="42" fill="#7c8190"/>'
    # building + poles
    b+='<rect x="0" y="420" width="1080" height="780" fill="#10121a"/>'
    for i in range(7): b+=f'<rect x="{30+i*160}" y="560" width="120" height="480" fill="#1a1c26" stroke="#090a10" stroke-width="3"/>'+''.join(f'<line x1="{30+i*160}" y1="{600+k*45}" x2="{150+i*160}" y2="{600+k*45}" stroke="#0b0c12" stroke-width="4"/>' for k in range(10))
    b+=''.join(f'<rect x="{px}" y="260" width="16" height="940" fill="#0c0d13"/><rect x="{px-90}" y="300" width="196" height="12" fill="#0c0d13"/>' for px in(110,700))
    b+='<path d="M0 340 Q360 420 1080 330 M0 372 Q360 450 1080 360" stroke="#0a0a10" stroke-width="3" fill="none"/>'
    b+='<rect y="1200" width="1080" height="720" fill="#15161d"/><rect y="1190" width="1080" height="14" fill="#262836"/>'
    b+=''.join(f'<rect x="{x}" y="1620" width="120" height="14" fill="#c9c7b8" opacity=".55"/>' for x in range(-20,1080,260))
    return b

def bike(x,y,s=1):
    return f'''<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="12" rx="180" ry="20" fill="#000" opacity=".5"/>
<path d="M-150 -30 L-110 -150 L-40 -168 L60 -120 L130 -110 L150 -30Z" fill="#191b24" stroke="{OL}" stroke-width="5"/><rect x="-170" y="-60" width="70" height="26" rx="10" fill="#8f1a22"/><rect x="100" y="-110" width="64" height="24" rx="8" fill="#ffe7a8"/>
<circle cx="-110" cy="-10" r="50" fill="#0b0b10" stroke="{OL}" stroke-width="5"/><circle cx="110" cy="-10" r="50" fill="#0b0b10" stroke="{OL}" stroke-width="5"/></g>'''

def phone(txt1,txt2,btn='โทรหาลูกค้า'):
    b='<rect width="1080" height="1920" fill="#07080c"/>'
    b+='<g transform="translate(0,-190)"><rect x="190" y="360" width="700" height="1140" rx="70" fill="#0d1a14" stroke="#1ec769" stroke-width="10"/><rect x="160" y="330" width="760" height="1200" rx="90" fill="#1ec769" opacity=".13"/>'
    b+=f'<text x="260" y="560" font-size="150" {F} fill="#fff">03:51</text>'
    b+=f'<rect x="250" y="640" width="580" height="480" rx="30" fill="#f1f6f2" stroke="#222" stroke-width="3"/><rect x="250" y="640" width="580" height="86" rx="30" fill="#1b9a52"/><text x="285" y="700" font-size="50" {F} fill="#fff">ข้อมูลลูกค้า</text>'
    b+=f'<text x="285" y="810" font-size="76" {F} fill="#18241d">{txt1}</text><text x="285" y="870" font-size="36" {F} fill="#8a948d">{txt2}</text>'
    b+=''.join(f'<polygon points="{300+i*100},930 {315+i*100},968 {357+i*100},972 {325+i*100},1000 {334+i*100},1040 {300+i*100},1018 {266+i*100},1040 {275+i*100},1000 {243+i*100},972 {285+i*100},968" fill="#f2b01e" transform="translate(20,0)"/>' for i in range(5))
    b+=f'<rect x="250" y="1180" width="580" height="110" rx="55" fill="#1b9a52"/><text x="540" y="1252" text-anchor="middle" font-size="54" {F} fill="#fff">{btn}</text></g>'
    return b

def frame(inner,sub=None,ttl=None):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs()}{inner}<rect width="{W}" height="{H}" fill="url(#vig)"/>'
    if ttl: s+=title(ttl)
    if sub: s+=subtitle(sub)
    return s+'</svg>'

def post(png_in,png_out,seed=1):
    from PIL import Image
    import numpy as np
    im=np.asarray(Image.open(png_in).convert('RGB')).astype('float32')
    r=np.random.RandomState(seed);n=r.normal(0,7,im.shape[:2])[...,None]
    Image.fromarray(np.clip(im+n,0,255).astype('uint8')).save(png_out)

