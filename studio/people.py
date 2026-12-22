"""ตัวละครชุดเดียวกับภาพปก ใช้ทั้งในคลิปและปก (0,0)=กลางหน้า หน้ากว้างราว 300 หน่วย
ghost = แพร (ผีผมยาว ชุดขาว สไบครีม) mood: grin ตาแดงยิ้ม / soft เศร้า ร้องไห้ / kind ยิ้มแบบตอนมีชีวิต
man   = who: hero คนเล่าเสื้อฟ้า / boy บอยเสื้อเขียว / jae เจ๊ร้านข้าวต้ม  mood: shock tired smile sad"""
import random
OL='#07060c'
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
def _gown():
    """ตัวเต็ม: แขนซีดห้อยข้างตัว ชายกระโปรงจางหาย"""
    o='<path d="M-268 640 Q-300 1000 -330 1190 Q-250 1150 -210 1200 Q-150 1140 -90 1205 Q-30 1150 20 1204 Q80 1146 140 1202 Q200 1148 260 1196 Q300 1160 330 1190 Q300 1000 268 640Z" fill="#7488a0"/><path d="M-268 640 Q-300 1000 -330 1190 Q-250 1150 -210 1200 Q-170 900 -150 640Z M40 640 Q70 950 60 1180 Q80 1146 140 1202 Q170 900 150 640Z" fill="#93a6ba" opacity=".7"/>'
    for sg in(-1,1): o+=f'<path d="M{sg*246} 400 Q{sg*318} 560 {sg*300} 760" fill="none" stroke="#b9c9d8" stroke-width="66" stroke-linecap="round"/><path d="M{sg*300} 760 q{sg*4} 60 {-sg*8} 104 M{sg*318} 770 q{sg*10} 50 {sg*4} 96 M{sg*284} 770 q{-sg*10} 46 {-sg*16} 84" stroke="#dfe9f2" stroke-width="17" stroke-linecap="round" fill="none"/>'
    return o
def _legs(who,pose):
    c='#4f7a3a' if who=='boy' else '#2f5f9c'
    o='<path d="M-206 600 L-190 1150 L-40 1150 L0 760 L40 1150 L190 1150 L206 600Z" fill="#1d2433"/><path d="M-60 640 L-40 1150 M60 640 L40 1150" stroke="#2c374d" stroke-width="8"/><path d="M-210 1140 h176 v44 q-90 22 -190 6Z M210 1140 h-176 v44 q90 22 190 6Z" fill="#0d1018"/>'
    if pose!='pray':
        for sg in(-1,1): o+=f'<path d="M{sg*226} 400 Q{sg*282} 520 {sg*272} 640" fill="none" stroke="{c}" stroke-width="84" stroke-linecap="round"/><path d="M{sg*272} 660 L{sg*262} 800" stroke="#d99c6c" stroke-width="52" stroke-linecap="round"/><circle cx="{sg*260}" cy="826" r="38" fill="#d99c6c"/>'
    return o
def _mface(m,look):
    """สีหน้าคน"""
    o='<path d="M-12 40 Q0 58 14 40" fill="none" stroke="#7a4632" stroke-width="7" stroke-linecap="round"/>'
    for sg in(-1,1):
        ex=sg*62;px=ex+look*17
        if m=='shock': o+=f'<ellipse cx="{ex}" cy="-14" rx="46" ry="50" fill="#fff" stroke="{OL}" stroke-width="7"/><circle cx="{px}" cy="-10" r="14" fill="#1a0f12"/><circle cx="{px-5}" cy="-15" r="4" fill="#fff"/><path d="M{ex-sg*34} -96 Q{ex} -118 {ex+sg*44} -80" fill="none" stroke="#14111d" stroke-width="15" stroke-linecap="round"/>'
        elif m=='smile': o+=f'<path d="M{ex-36} -4 Q{ex} -50 {ex+36} -4" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/><path d="M{ex-sg*36} -76 Q{ex} -96 {ex+sg*40} -72" fill="none" stroke="#14111d" stroke-width="14" stroke-linecap="round"/>'
        else:
            o+=f'<ellipse cx="{ex}" cy="-8" rx="42" ry="{30 if m=="tired" else 36}" fill="#fff" stroke="{OL}" stroke-width="6"/><circle cx="{px}" cy="2" r="16" fill="#1a0f12"/><circle cx="{px-5}" cy="-4" r="4" fill="#fff"/><path d="M{ex-48} -8 Q{ex} -{62 if m=="tired" else 52} {ex+48} -8 Q{ex} -{22 if m=="tired" else 34} {ex-48} -8Z" fill="#b97f55" stroke="{OL}" stroke-width="5"/><path d="M{ex-30} 34 Q{ex} 46 {ex+30} 34" fill="none" stroke="#8a5540" stroke-width="6" stroke-linecap="round"/>'
            o+=f'<path d="M{ex-sg*38} {-72 if m=="tired" else -92} L{ex+sg*42} {-76 if m=="tired" else -66}" stroke="#14111d" stroke-width="14" stroke-linecap="round"/>'
            if m=='sad': o+=f'<path d="M{ex+sg*14} 34 q{sg*10} 46 {sg*2} 98" fill="none" stroke="#bfeaff" stroke-width="10" stroke-linecap="round"/>'
    if m=='shock':
        o+=f'<path d="M-46 112 Q0 66 46 112 Q50 168 0 170 Q-50 168 -46 112Z" fill="#2a0a10" stroke="{OL}" stroke-width="7"/><path d="M-32 104 Q0 80 32 104 L28 114 Q0 100 -28 114Z" fill="#fff"/>'
        for a,b,h in((-128,-70,24),(120,-96,28),(132,20,20)): o+=f'<path d="M{a} {b} q-{h*.6:.0f} {h} 0 {h*1.5:.0f} q{h*.6:.0f} -{h*.5:.0f} 0 -{h*1.5:.0f}Z" fill="#bfe9ff" stroke="#2a4a66" stroke-width="3"/>'
    elif m=='smile': o+=f'<path d="M-52 92 Q0 160 52 92 Q0 112 -52 92Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
    elif m=='sad': o+='<path d="M-38 132 Q0 100 38 132" fill="none" stroke="#5a2a22" stroke-width="10" stroke-linecap="round"/>'
    else: o+='<path d="M-30 116 L30 114" fill="none" stroke="#5a2a22" stroke-width="10" stroke-linecap="round"/>'
    return o
def ghost(x,y,s,mood='grin',seed=4,full=False):
    """ผีผู้หญิงคนเดียวกับในเรื่อง (ผมยาวแสกกลาง ชุดขาว สไบครีม ตาแดง) แบบโคลสอัพละเอียด (0,0)=กลางหน้า หน้ากว้างราว 300"""
    r=random.Random(seed);o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">'
    o+='<path d="M-215 -40 Q-235 -265 0 -272 Q235 -265 215 -40 Q232 190 262 470 L-262 470 Q-232 190 -215 -40Z" fill="url(#hair)"/>'          # ผมด้านหลัง
    if full: o+=_gown()
    o+='<path d="M-52 150 L-60 262 Q-190 276 -262 350 L-300 560 L300 560 L262 350 Q190 276 60 262 L52 150Z" fill="#8396aa"/><path d="M-60 262 Q-190 276 -262 350 '+('L-268 700 L268 700' if full else 'L-310 760 L310 760')+' L262 350 Q190 276 60 262 Q0 312 -60 262Z" fill="url(#cloth)"/>'
    o+='<path d="M-226 306 Q-60 420 250 560 L262 660 Q-90 520 -262 372Z" fill="#d8c48c"/><path d="M-226 306 Q-60 420 250 560 L252 576 Q-66 436 -236 320Z" fill="#fff0bd"/><path d="M-256 360 Q-90 506 260 646 L262 660 Q-90 520 -262 372Z" fill="#a5843f"/>'
    o+='<path d="M-52 150 Q0 214 52 150 L56 226 Q0 262 -56 226Z" fill="#3a4a60" opacity=".75"/>'
    o+='<path d="M0 -216 C118 -216 158 -128 152 -20 C147 82 82 188 0 192 C-82 188 -147 82 -152 -20 C-158 -128 -118 -216 0 -216Z" fill="url(#skin)"/>'
    o+='<path d="M-128 44 Q-96 74 -78 128 M128 44 Q96 74 78 128" fill="none" stroke="#4d6078" stroke-width="16" opacity=".55" filter="url(#b6)"/>'
    for q in('M-150 -70 l24 18 l6 26 l18 12 M-126 -52 l22 -10','M146 30 l-20 -6 l-12 18 l-20 0 M114 42 l-4 22'): o+=f'<path d="{q}" fill="none" stroke="#51607c" stroke-width="4" opacity=".7"/>'
    for sg in(-1,1):
        ex=sg*66
        if mood!='kind': o+=f'<ellipse cx="{ex}" cy="-22" rx="66" ry="60" fill="url(#sock)"/><path d="M{ex-52} -18 Q{ex} {-66 if mood=="grin" else -58} {ex+52} -18 Q{ex} 26 {ex-52} -18Z" fill="#0a0509"/>'
        if mood=='kind': o+=f'<path d="M{ex-40} -10 Q{ex} -58 {ex+40} -10" fill="none" stroke="#1c1420" stroke-width="13" stroke-linecap="round"/>'
        elif mood=='soft': o+=f'<circle cx="{ex}" cy="-20" r="21" fill="#dff6ff"/><circle cx="{ex}" cy="-20" r="13" fill="#12202c"/><circle cx="{ex-5}" cy="-27" r="6" fill="#fff"/><path d="M{ex+sg*8} 12 q{sg*6} 48 {sg*2} 92" fill="none" stroke="#bfeaff" stroke-width="7" stroke-linecap="round" opacity=".9"/>'
        else: o+=f'<circle cx="{ex}" cy="-20" r="74" fill="url(#red)"/><circle cx="{ex}" cy="-20" r="23" fill="url(#iris)"/><circle cx="{ex}" cy="-20" r="7" fill="#1c0003"/><circle cx="{ex-7}" cy="-28" r="5" fill="#fff"/>'
        o+=f'<path d="M{ex-sg*46} {-62 if mood=="grin" else -86} Q{ex} {-92 if mood=="grin" else -92} {ex+sg*52} {-88 if mood=="grin" else -66}" fill="none" stroke="#1a1826" stroke-width="9" stroke-linecap="round" opacity=".8"/>'
    o+='<path d="M-10 42 Q-20 62 -6 66 M10 42 Q20 62 6 66" fill="none" stroke="#4d6078" stroke-width="6" stroke-linecap="round"/>'
    if mood=='kind': o+='<path d="M-52 98 Q0 156 52 98" fill="none" stroke="#8a3347" stroke-width="12" stroke-linecap="round"/><ellipse cx="-92" cy="62" rx="30" ry="18" fill="#e58a8a" opacity=".4"/><ellipse cx="92" cy="62" rx="30" ry="18" fill="#e58a8a" opacity=".4"/>'
    elif mood=='soft': o+='<path d="M-40 112 Q0 132 40 112" fill="none" stroke="#6c3a4a" stroke-width="10" stroke-linecap="round"/>'
    else:
        o+='<clipPath id="gm"><path d="M-104 74 Q0 118 104 74 Q72 168 0 172 Q-72 168 -104 74Z"/></clipPath><path d="M-104 74 Q0 118 104 74 Q72 168 0 172 Q-72 168 -104 74Z" fill="#12020a"/><g clip-path="url(#gm)">'
        for k in range(-5,6): o+=f'<path d="M{k*18-9} {70+34*(1-(k/5.5)**2):.0f} l18 0 l-2 24 q-7 7 -14 0Z" fill="#e9e6d2"/><path d="M{k*17-8} {176-10*(k/5)**2-30*(abs(k)/5):.0f} l16 0 l-2 -20 q-6 -5 -12 0Z" fill="#cfcab4"/>'
        o+='</g><path d="M-116 66 Q0 120 116 66" fill="none" stroke="#5b1222" stroke-width="7" stroke-linecap="round"/>'
    # ผมด้านหน้าแสกกลาง + ปอยผม
    for sg in(-1,1):
        o+=f'<path d="M{sg*-8} -246 Q{sg*190} -262 {sg*196} -40 Q{sg*196} 170 {sg*236} 480 L{sg*150} 480 Q{sg*172} 240 {sg*140} 60 Q{sg*136} -120 {sg*2} -196Z" fill="url(#hair)"/>'
        for k in range(16):
            a=r.uniform(0,1);x0=sg*(12+a*120);xe=sg*(142+a*76+r.uniform(-8,8));o+=f'<path d="M{x0:.0f} {-238+a*30:.0f} Q{sg*(150+a*44):.0f} {-190+a*40:.0f} {sg*(148+a*40):.0f} 60 T{xe:.0f} {r.randint(380,470)}" fill="none" stroke="{r.choice(["#3d5573","#26364e","#527390"])}" stroke-width="{r.uniform(1.6,3.4):.1f}" opacity=".75"/>'
    if mood=='grin':
        for q in('M-4 -232 Q-70 -170 -92 -40 Q-104 60 -86 168 Q-116 60 -108 -40 Q-90 -170 -4 -232Z','M6 -232 Q96 -190 116 -70 Q130 30 112 128 Q144 30 134 -70 Q116 -190 6 -232Z','M2 -230 Q-26 -150 -22 -76 Q-34 -150 2 -230Z'): o+=f'<path d="{q}" fill="#07070d"/>'
    return o+'</g>'

def man(x,y,s,look=0,mood='shock',who='hero',pose='',full=False):
    """คนเล่า (ผมสั้นดำ เสื้อฟ้า) ตกใจ แสงหน้าปัดส่องจากด้านล่าง"""
    o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">'+(_legs(who,pose) if full else '')+f'<path d="M-70 150 L-76 250 Q-230 270 {-236 if full else -290} 420 '+('L-226 640 L226 640' if full else 'L-310 700 L310 700')+f' L{"236" if full else "290"} 420 Q230 270 76 250 L70 150Z" fill="#2f5f9c"/><path d="M-70 150 L-74 246 Q0 320 74 246 L70 150Z" fill="#b97f55"/><path d="M-76 250 Q0 330 76 250 L98 268 Q0 372 -98 268Z" fill="#234a7c"/>'
    o+='<ellipse cx="-158" cy="6" rx="26" ry="44" fill="#c98d62"/><ellipse cx="158" cy="6" rx="26" ry="44" fill="#c98d62"/><path d="M0 -206 C122 -206 162 -112 156 -4 C150 104 84 196 0 200 C-84 196 -150 104 -156 -4 C-162 -112 -122 -206 0 -206Z" fill="url(#face)"/>'
    o+='<path d="M-168 -6 Q-190 -250 0 -262 Q190 -250 168 -6 Q150 -60 138 -104 Q96 -92 70 -138 Q30 -92 -30 -128 Q-70 -86 -128 -104 Q-150 -60 -168 -6Z" fill="#14111d"/><path d="M-120 -190 Q-40 -240 60 -224" fill="none" stroke="#3a4a66" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
    o+=_mface(mood,look)
    if who=='boy': o=o.replace('#14111d','#3a2418').replace('#3a4a66','#7a5238').replace('#2f5f9c','#4f7a3a').replace('#234a7c','#36572a')
    if who=='jae': o=o.replace('#2f5f9c','#b5303a').replace('#234a7c','#7f1d27').replace('</g>','')+'<ellipse cx="20" cy="-292" rx="74" ry="58" fill="#14111d"/><path d="M-10 -300 q30 -26 60 0" fill="none" stroke="#3a4a66" stroke-width="7"/><circle cx="-160" cy="44" r="13" fill="#ffd257"/><circle cx="160" cy="44" r="13" fill="#ffd257"/><path d="M-150 420 L-120 330 M150 420 L120 330" stroke="#f3efe2" stroke-width="22"/><path d="M-170 420 L170 420 L190 760 L-190 760Z" fill="#f3efe2"/><path d="M-90 520 L90 520 L80 640 L-80 640Z" fill="#dcd5c0"/>'
    if pose=='pray': o+='<path d="M-250 420 Q-240 640 -40 560 L-10 470 M250 420 Q240 640 40 560 L10 470" fill="none" stroke="#d99c6c" stroke-width="62" stroke-linecap="round"/><path d="M-6 590 Q-58 500 -8 330 L-2 330 L-2 590Z M6 590 Q58 500 8 330 L2 330 L2 590Z" fill="#e7b183" stroke="#07060c" stroke-width="5"/>'
    return o+'</g>'
