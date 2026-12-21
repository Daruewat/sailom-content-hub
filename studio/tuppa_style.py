from rider import *
import subprocess

def hero(x,y,s,face):
    hy=-335;b=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="6" rx="86" ry="14" fill="#000" opacity=".45"/>'
    b+=line(-26,-110,-26,-6,14,"#262c44")+line(26,-110,26,-6,14,"#262c44")+f'<ellipse cx="-30" cy="0" rx="26" ry="9" fill="{OL}"/><ellipse cx="30" cy="0" rx="26" ry="9" fill="{OL}"/>'
    b+=f'<path d="M-52 -222 Q-92 -170 -84 -120" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M52 -222 Q92 -170 84 -120" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
    b+=f'<circle cx="-84" cy="-114" r="13" fill="#e9b88c" stroke="{OL}" stroke-width="4"/><circle cx="84" cy="-114" r="13" fill="#e9b88c" stroke="{OL}" stroke-width="4"/>'
    b+=f'<rect x="-62" y="-262" width="124" height="170" rx="52" fill="#3e6fa8" stroke="{OL}" stroke-width="{SW}"/><path d="M-22 -262 L0 -228 L22 -262" fill="none" stroke="{OL}" stroke-width="4"/>'
    b+=f'<circle cx="0" cy="{hy}" r="102" fill="#e9b88c" stroke="{OL}" stroke-width="{SW+1}"/>'
    b+=f'<path d="M-100 {hy-8} Q-98 {hy-104} 0 {hy-104} Q98 {hy-104} 100 {hy-8} Q60 {hy-60} 0 {hy-52} Q-60 {hy-60} -100 {hy-8}Z" fill="#1b1626" stroke="{OL}" stroke-width="5"/>'
    return b+eyes(face,hy)+'</g>'

def lady(x,y,s,face='ghost',alpha=1):
    hy=-335;H_="#14101c"
    b=f'<g transform="translate({x},{y}) scale({s})" opacity="{alpha}"><ellipse cx="0" cy="6" rx="86" ry="14" fill="#000" opacity=".4"/>'
    b+=f'<path d="M-64 -250 Q-80 -110 -92 -30 Q-60 -12 -34 -30 Q-10 -8 0 -28 Q12 -8 36 -30 Q62 -12 92 -30 Q80 -110 64 -250Z" fill="#eef0f6" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
    b+=f'<path d="M-52 -222 Q-92 -170 -84 -120" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M52 -222 Q92 -170 84 -120" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>'
    b+=f'<circle cx="-84" cy="-114" r="13" fill="#e8e8ea" stroke="{OL}" stroke-width="4"/><circle cx="84" cy="-114" r="13" fill="#e8e8ea" stroke="{OL}" stroke-width="4"/>'
    b+=f'<path d="M-104 {hy-6} Q-120 -150 -100 -60 Q-70 -110 -70 {hy+30}Z M104 {hy-6} Q120 -150 100 -60 Q70 -110 70 {hy+30}Z" fill="{H_}" stroke="{OL}" stroke-width="4"/>'
    b+=f'<circle cx="0" cy="{hy}" r="102" fill="#dfe2e8" stroke="{OL}" stroke-width="{SW+1}"/>'
    b+=f'<path d="M-104 {hy-4} Q-108 {hy-112} 0 {hy-108} Q108 {hy-112} 104 {hy-4} Q70 {hy-30} 34 {hy-62} L0 {hy-40} L-34 {hy-62} Q-70 {hy-30} -104 {hy-4}Z" fill="{H_}" stroke="{OL}" stroke-width="5"/>'
    b+=f'<path d="M-6 {hy-44} Q-14 {hy+30} -10 {hy+70} M8 {hy-44} Q16 {hy+20} 14 {hy+60}" fill="none" stroke="{H_}" stroke-width="10" stroke-linecap="round"/>'
    return b+eyes(face,hy)+'</g>'

def pine(x,base,h,col):
    o=f'<rect x="{x-8}" y="{base-h*.2}" width="16" height="{h*.2}" fill="{col}"/>'
    for k in range(4):
        w=(0.26-k*.05)*h;yb=base-h*.16-k*h*.2
        o+=f'<polygon points="{x-w:.0f},{yb:.0f} {x+w:.0f},{yb:.0f} {x:.0f},{yb-h*.3:.0f}" fill="{col}"/>'
    return o

def forest_road():
    b='<rect width="1080" height="1920" fill="#080918"/><circle cx="940" cy="150" r="150" fill="url(#mglow)"/><path d="M940 104 A46 46 0 1 0 972 184 A38 38 0 1 1 940 104Z" fill="#d9dcc4"/>'
    import random;r=random.Random(4)
    b+=''.join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,600)}" r="{r.choice([1.5,2,2.5])}" fill="#fff" opacity="{r.uniform(.3,.8):.2f}"/>' for _ in range(60))
    for i in range(9): b+=pine(i*130+r.randint(-20,20),1120,r.randint(430,560),"#161b36")
    for i in range(7): b+=pine(i*170+40,1220,r.randint(520,680),"#0b0d1d")
    b+='<rect y="1180" width="1080" height="740" fill="#14151f"/><polygon points="380,1180 700,1180 1180,1920 -100,1920" fill="#1e2030"/>'
    b+=''.join(f'<polygon points="{538+k*0},{1200+k} {542},{1200+k} {550+k*0.2},{1200+k+60} {530},{1200+k+60}" fill="#cfcdb9" opacity=".5"/>' for k in (0,160,380))
    return b

def car_s(x,y,s=1,beam=True):
    g=f'<g transform="translate({x},{y}) scale({s})"><ellipse cx="0" cy="12" rx="260" ry="22" fill="#000" opacity=".5"/>'
    if beam: g+='<defs><linearGradient id="bm2" x1="0" x2="1"><stop offset="0" stop-color="#ffe9a8" stop-opacity=".4"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></linearGradient></defs><polygon points="230,-80 900,-230 900,60" fill="url(#bm2)"/>'
    g+=f'<path d="M-250 -30 L-250 -110 Q-250 -130 -228 -132 L-150 -140 L-96 -214 Q-84 -224 -66 -224 L90 -224 Q108 -224 120 -210 L172 -140 L228 -130 Q250 -126 250 -104 L250 -30Z" fill="#8a3b3b" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/><path d="M-84 -200 L-130 -142 L-10 -142 L-10 -200Z M6 -200 L6 -142 L150 -142 L106 -200Z" fill="#26324c" stroke="{OL}" stroke-width="5"/>'
    g+=f'<circle cx="-150" cy="-22" r="46" fill="#0d0c16" stroke="{OL}" stroke-width="6"/><circle cx="-150" cy="-22" r="18" fill="#7d8296"/><circle cx="150" cy="-22" r="46" fill="#0d0c16" stroke="{OL}" stroke-width="6"/><circle cx="150" cy="-22" r="18" fill="#7d8296"/><rect x="220" y="-100" width="30" height="22" rx="6" fill="#ffe9a8"/></g>'
    return g

if __name__=='__main__':
    pass
