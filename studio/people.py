"""ตัวละครชุดเดียวกับภาพปก ใช้ทั้งในคลิปและปก (0,0)=กลางหน้า หน้ากว้างราว 300 หน่วย
ghost = แพร (ผีผมยาว ชุดขาว สไบครีม) mood: grin ตาแดงยิ้ม / soft เศร้า ร้องไห้ / kind ยิ้มแบบตอนมีชีวิต
man   = who: hero คนเล่าเสื้อฟ้า / boy บอยเสื้อเขียว / jae เจ๊ร้านข้าวต้ม / angler น้าช่องปลากินยัง  mood: shock tired smile sad"""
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
<filter id="b6" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter><filter id="b22" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="22"/></filter><linearGradient id="gown" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dfe9f1"/><stop offset=".3" stop-color="#b9c8d6"/><stop offset="1" stop-color="#5f748b"/></linearGradient></defs>'''

# ทุกตัวแยกเป็นชิ้น (dict เรียงจากหลังไปหน้า) เพื่อให้ motion.py ขยับทีละชิ้นได้ ghost()/man() คือเอาทุกชิ้นมาวางนิ่งๆ
def ghost_parts(mood='grin',seed=4,full=False):
    r=random.Random(seed);P={}
    P['back']='<path d="M-215 -40 Q-235 -265 0 -272 Q235 -265 215 -40 Q232 190 250 430 Q236 470 222 448 Q206 496 188 452 Q100 480 0 470 Q-100 480 -188 452 Q-206 496 -222 448 Q-236 470 -250 430 Q-232 190 -215 -40Z" fill="url(#hair)"/>'
    b=''
    if full:       # ชุดยาวชิ้นเดียวจากไหล่ถึงชาย ไม่มีรอยต่อเอว มีรอยพับผ้า
        for sg in(-1,1): b+=f'<path d="M{sg*222} 372 Q{sg*296} 540 {sg*286} 742" fill="none" stroke="#a9bccd" stroke-width="58" stroke-linecap="round"/><path d="M{sg*222} 372 Q{sg*286} 500 {sg*288} 600" fill="none" stroke="#c9d6e2" stroke-width="76" stroke-linecap="round"/><path d="M{sg*286} 748 q{sg*4} 56 {-sg*8} 98 M{sg*304} 756 q{sg*10} 48 {sg*4} 90 M{sg*270} 756 q{-sg*10} 44 {-sg*16} 80" stroke="#dfe9f2" stroke-width="16" stroke-linecap="round" fill="none"/>'
        b+='<path d="M-52 150 L-60 262 Q-190 276 -246 360 L-206 650 Q-250 960 -312 1186 Q-250 1150 -206 1196 Q-150 1142 -92 1204 Q-34 1150 18 1204 Q78 1146 138 1202 Q196 1150 250 1194 Q286 1158 312 1186 Q250 960 206 650 L246 360 Q190 276 60 262 L52 150Z" fill="url(#gown)"/>'
        b+='<path d="M-150 660 Q-190 960 -206 1190 M-60 640 Q-70 940 -92 1196 M40 640 Q30 940 18 1196 M120 650 Q150 940 140 1194 M180 660 Q224 940 250 1186" fill="none" stroke="#56697f" stroke-width="9" opacity=".45" stroke-linecap="round"/><path d="M-110 660 Q-132 940 -150 1160 M84 650 Q92 930 82 1160" fill="none" stroke="#eef5fa" stroke-width="12" opacity=".3" stroke-linecap="round"/><path d="M-206 650 Q0 706 206 650" fill="none" stroke="#7e92a6" stroke-width="8" opacity=".5"/>'
    else: b+='<path d="M-52 150 L-60 262 Q-190 276 -262 350 L-300 560 L300 560 L262 350 Q190 276 60 262 L52 150Z" fill="#8396aa"/><path d="M-60 262 Q-190 276 -262 350 L-310 900 L310 900 L262 350 Q190 276 60 262 Q0 312 -60 262Z" fill="url(#cloth)"/>'
    b+='<path d="M-52 150 L-60 262 Q0 312 60 262 L52 150Z" fill="#8fa2b5"/>'
    if full: b+='<path d="M-212 312 Q-60 420 212 546 L206 640 Q-90 520 -240 384Z" fill="#d8c48c"/><path d="M-212 312 Q-60 420 212 546 L212 560 Q-66 436 -218 324Z" fill="#fff0bd"/><path d="M-236 372 Q-90 506 206 626 L206 640 Q-90 520 -240 384Z" fill="#a5843f"/>'
    else: b+='<path d="M-226 306 Q-60 420 250 560 L262 660 Q-90 520 -262 372Z" fill="#d8c48c"/><path d="M-226 306 Q-60 420 250 560 L252 576 Q-66 436 -236 320Z" fill="#fff0bd"/><path d="M-256 360 Q-90 506 260 646 L262 660 Q-90 520 -262 372Z" fill="#a5843f"/>'
    P['body']=b+'<path d="M-52 150 Q0 214 52 150 L56 226 Q0 262 -56 226Z" fill="#3a4a60" opacity=".75"/>'
    f='<path d="M0 -216 C118 -216 158 -128 152 -20 C147 82 82 188 0 192 C-82 188 -147 82 -152 -20 C-158 -128 -118 -216 0 -216Z" fill="url(#skin)"/><path d="M-128 44 Q-96 74 -78 128 M128 44 Q96 74 78 128" fill="none" stroke="#4d6078" stroke-width="16" opacity=".55" filter="url(#b6)"/>'
    if mood not in('alive','cross'):
        for q in('M-150 -70 l24 18 l6 26 l18 12 M-126 -52 l22 -10','M146 30 l-20 -6 l-12 18 l-20 0 M114 42 l-4 22'): f+=f'<path d="{q}" fill="none" stroke="#51607c" stroke-width="4" opacity=".7"/>'
    f+='<path d="M-10 42 Q-20 62 -6 66 M10 42 Q20 62 6 66" fill="none" stroke="#4d6078" stroke-width="6" stroke-linecap="round"/>'
    e=l=''
    for sg in(-1,1):
        ex=sg*66
        if mood=='cross':
            z=f'<path d="M{ex-38} -16 Q{ex} -52 {ex+38} -16 Q{ex} 8 {ex-38} -16Z" fill="#fff" stroke="#1c1420" stroke-width="8"/><circle cx="{ex}" cy="-20" r="15" fill="#2a1712"/>';e+=z;l+=f'<path d="M{ex-38} -14 Q{ex} 6 {ex+38} -14" fill="none" stroke="#1c1420" stroke-width="10" stroke-linecap="round"/>'
            f+=f'<path d="M{ex-sg*40} -58 L{ex+sg*42} -84" fill="none" stroke="#1a1826" stroke-width="11" stroke-linecap="round"/>';continue
        if mood not in('kind','alive'): z=f'<ellipse cx="{ex}" cy="-22" rx="66" ry="60" fill="url(#sock)"/>';e+=z+f'<path d="M{ex-52} -18 Q{ex} {-66 if mood=="grin" else -58} {ex+52} -18 Q{ex} 26 {ex-52} -18Z" fill="#0a0509"/>';l+=z+f'<path d="M{ex-50} -14 Q{ex} 22 {ex+50} -14 Q{ex} -52 {ex-50} -14Z" fill="#8f9fb2"/><path d="M{ex-50} -14 Q{ex} 24 {ex+50} -14" fill="none" stroke="#0a0509" stroke-width="9" stroke-linecap="round"/>'
        if mood in('kind','alive'): z=f'<path d="M{ex-40} -10 Q{ex} -58 {ex+40} -10" fill="none" stroke="#1c1420" stroke-width="13" stroke-linecap="round"/>';e+=z;l+=z
        elif mood=='soft': t=f'<path d="M{ex+sg*8} 12 q{sg*6} 48 {sg*2} 92" fill="none" stroke="#bfeaff" stroke-width="7" stroke-linecap="round" opacity=".9"/>';e+=f'<circle cx="{ex}" cy="-20" r="21" fill="#dff6ff"/><circle cx="{ex}" cy="-20" r="13" fill="#12202c"/><circle cx="{ex-5}" cy="-27" r="6" fill="#fff"/>'+t;l+=t
        else: e+=f'<circle cx="{ex}" cy="-20" r="74" fill="url(#red)"/><circle cx="{ex}" cy="-20" r="23" fill="url(#iris)"/><circle cx="{ex}" cy="-20" r="7" fill="#1c0003"/><circle cx="{ex-7}" cy="-28" r="5" fill="#fff"/>'
        z=f'<path d="M{ex-sg*46} {-62 if mood=="grin" else -86} Q{ex} -92 {ex+sg*52} {-88 if mood=="grin" else -66}" fill="none" stroke="#1a1826" stroke-width="9" stroke-linecap="round" opacity=".8"/>';f+=z
    P['face']=f;P['eyes']=e;P['lids']=l
    if mood=='grin':
        for n,j in enumerate((0,16,34)):       # ฟันบนอยู่กับที่ กรามล่างขยับลง
            m=f'<clipPath id="gm{n}"><path d="M-104 74 Q0 118 104 74 Q72 {168+j} 0 {172+j} Q-72 {168+j} -104 74Z"/></clipPath><path d="M-104 74 Q0 118 104 74 Q72 {168+j} 0 {172+j} Q-72 {168+j} -104 74Z" fill="#12020a"/><g clip-path="url(#gm{n})">'
            for k in range(-5,6): m+=f'<path d="M{k*18-9} {70+34*(1-(k/5.5)**2):.0f} l18 0 l-2 24 q-7 7 -14 0Z" fill="#e9e6d2"/><path d="M{k*17-8} {176+j-10*(k/5)**2-30*(abs(k)/5):.0f} l16 0 l-2 -20 q-6 -5 -12 0Z" fill="#cfcab4"/>'
            P[f'mouth{n}']=m+'</g><path d="M-116 66 Q0 120 116 66" fill="none" stroke="#5b1222" stroke-width="7" stroke-linecap="round"/>'
    else:
        P['mouth0']='<path d="M-52 98 Q0 156 52 98" fill="none" stroke="#8a3347" stroke-width="12" stroke-linecap="round"/><ellipse cx="-92" cy="62" rx="30" ry="18" fill="#e58a8a" opacity=".4"/><ellipse cx="92" cy="62" rx="30" ry="18" fill="#e58a8a" opacity=".4"/>' if mood in('kind','alive') else '<path d="M-38 124 Q0 106 38 124" fill="none" stroke="#6c3a4a" stroke-width="10" stroke-linecap="round"/>'
        P['mouth1']='<path d="M-32 116 Q0 98 32 116 Q0 138 -32 116Z" fill="#26070f" stroke="#6c3a4a" stroke-width="8" stroke-linejoin="round"/>'
        P['mouth2']='<path d="M-32 112 Q0 88 32 112 Q30 152 0 154 Q-30 152 -32 112Z" fill="#26070f" stroke="#6c3a4a" stroke-width="8" stroke-linejoin="round"/>'
    h=''
    for sg in(-1,1):
        h+=f'<path d="M{sg*-8} -246 Q{sg*190} -262 {sg*196} -40 Q{sg*196} 170 {sg*232} 440 Q{sg*226} 486 {sg*212} 452 Q{sg*204} 508 {sg*190} 462 Q{sg*178} 494 {sg*168} 440 Q{sg*156} 470 {sg*152} 420 Q{sg*170} 230 {sg*140} 60 Q{sg*136} -120 {sg*2} -196Z" fill="url(#hair)"/>'
        for k in range(16): a=r.uniform(0,1);x0=sg*(12+a*120);xe=sg*(156+a*64+r.uniform(-6,6));h+=f'<path d="M{x0:.0f} {-238+a*30:.0f} Q{sg*(150+a*44):.0f} {-190+a*40:.0f} {sg*(148+a*40):.0f} 60 T{xe:.0f} {r.randint(340,440)}" fill="none" stroke="{r.choice(["#3d5573","#26364e","#527390"])}" stroke-width="{r.uniform(1.6,3.4):.1f}" opacity=".75"/>'
    if mood=='grin':
        for q in('M-4 -232 Q-70 -170 -92 -40 Q-104 60 -86 168 Q-116 60 -108 -40 Q-90 -170 -4 -232Z','M6 -232 Q96 -190 116 -70 Q130 30 112 128 Q144 30 134 -70 Q116 -190 6 -232Z','M2 -230 Q-26 -150 -22 -76 Q-34 -150 2 -230Z'): h+=f'<path d="{q}" fill="#07070d"/>'
    P['front']=h
    if mood in('alive','cross'):
        for k in P: P[k]=P[k].replace('url(#skin)','#f0c49c').replace('#8fa2b5','#dba87f').replace('#8396aa','#d9a57c').replace('#3a4a60','#a06a48').replace('#4d6078','#a8704c').replace('url(#cloth)','#fbf6ea').replace('url(#gown)','#f3ede0').replace('#a9bccd','#e3b48c').replace('#c9d6e2','#f3ede0').replace('#dfe9f2','#e3b48c').replace('#56697f','#b9ae98').replace('#7e92a6','#c9bda4')
    return P
def _still(P,x,y,s): return f'<g transform="translate({x:.0f},{y:.0f}) scale({s})">'+''.join(v for k,v in P.items() if k not in('lids','mouth1','mouth2'))+'</g>'
def ghost(x,y,s,mood='grin',seed=4,full=False): return _still(ghost_parts(mood,seed,full),x,y,s)

def man_parts(mood='shock',who='hero',pose='',full=False,look=0):
    P={};c={'boy':'#4f7a3a','jae':'#b5303a','angler':'#e8742c'}.get(who,'#2f5f9c');k=''
    if full:
        k='<path d="M-206 600 L-190 1150 L-40 1150 L0 760 L40 1150 L190 1150 L206 600Z" fill="#1d2433"/><path d="M-60 640 L-40 1150 M60 640 L40 1150" stroke="#2c374d" stroke-width="8"/><path d="M-210 1140 h176 v44 q-90 22 -190 6Z M210 1140 h-176 v44 q90 22 190 6Z" fill="#0d1018"/>'
        P['legs']=k
        if pose!='pray': P['arms']=''.join(f'<path d="M{sg*214} 392 Q{sg*262} 510 {sg*256} 630" fill="none" stroke="{c}" stroke-width="80" stroke-linecap="round"/><path d="M{sg*256} 650 L{sg*250} 790" stroke="#d99c6c" stroke-width="48" stroke-linecap="round"/><path d="M{sg*216} 662 h{sg*80}" stroke="#000" stroke-width="10" opacity=".25"/><rect x="{sg*249-33}" y="784" width="66" height="80" rx="30" fill="#d99c6c"/><path d="M{sg*249-12} 836 v24 M{sg*249+10} 836 v24" stroke="#a8704c" stroke-width="5" stroke-linecap="round"/>' for sg in(-1,1))
    a,b,d=(236,226,640) if full else (290,330,960)
    t=f'<path d="M-70 150 L-76 250 Q-230 270 -{a} 420 L-{b} {d} L{b} {d} L{a} 420 Q230 270 76 250 L70 150Z" fill="#2f5f9c"/>'
    t+=f'<path d="M-{a-36} 430 Q-{a-50} 540 -{a-34} {d-8} M{a-36} 430 Q{a-50} 540 {a-34} {d-8}" fill="none" stroke="#000" stroke-width="9" opacity=".2" stroke-linecap="round"/><path d="M-70 150 L-74 246 Q0 320 74 246 L70 150Z" fill="#b97f55"/><path d="M-70 156 Q0 236 70 156 L72 206 Q0 262 -72 206Z" fill="#8a5a3c" opacity=".55"/><path d="M-76 250 Q0 330 76 250 L98 268 Q0 372 -98 268Z" fill="#234a7c"/>'
    if who=='jae': t+='<path d="M-150 420 L-120 312 M150 420 L120 312" stroke="#f3efe2" stroke-width="22"/><path d="M-176 420 Q0 446 176 420 L214 960 L-214 960Z" fill="#f3efe2"/><path d="M-96 560 L96 560 L86 690 L-86 690Z" fill="#dcd5c0"/>'
    if who=='angler': t+='<path d="M-214 420 Q-200 330 -110 296 L-60 960 L-272 960Z M214 420 Q200 330 110 296 L60 960 L272 960Z" fill="#3f5b3a" stroke="#10131c" stroke-width="7" stroke-linejoin="round"/><rect x="-206" y="500" width="100" height="90" rx="10" fill="#56774d" stroke="#10131c" stroke-width="6"/><rect x="106" y="500" width="100" height="90" rx="10" fill="#56774d" stroke="#10131c" stroke-width="6"/>'   # เสื้อกั๊กตกปลา
    P['body']=t
    if pose=='pray': P['pray']='<path d="M-226 408 Q-226 600 -58 566" fill="none" stroke="#2f5f9c" stroke-width="78" stroke-linecap="round"/><path d="M226 408 Q226 600 58 566" fill="none" stroke="#2f5f9c" stroke-width="78" stroke-linecap="round"/><path d="M-120 566 Q-50 556 -14 470 M120 566 Q50 556 14 470" fill="none" stroke="#d99c6c" stroke-width="54" stroke-linecap="round"/><path d="M-4 540 Q-52 470 -10 322 L-1 322 L-1 540Z M4 540 Q52 470 10 322 L1 322 L1 540Z" fill="#e7b183" stroke="#07060c" stroke-width="5"/>'
    h='<ellipse cx="-158" cy="6" rx="26" ry="44" fill="#c98d62"/><ellipse cx="158" cy="6" rx="26" ry="44" fill="#c98d62"/><path d="M-160 -8 q-12 14 -2 34 M160 -8 q12 14 2 34" fill="none" stroke="#96613f" stroke-width="6" stroke-linecap="round"/><path d="M0 -206 C122 -206 162 -112 156 -4 C150 104 84 196 0 200 C-84 196 -150 104 -156 -4 C-162 -112 -122 -206 0 -206Z" fill="url(#face)"/><path d="M-12 40 Q0 58 14 40" fill="none" stroke="#7a4632" stroke-width="7" stroke-linecap="round"/>'
    e=p=l=w=''
    for sg in(-1,1):
        ex=sg*62;px=ex+look*17
        lid=lambda y,rx:f'<path d="M{ex-rx} {y} Q{ex} {y-56} {ex+rx} {y} Q{ex} {y+34} {ex-rx} {y}Z" fill="#c98d62"/><path d="M{ex-rx} {y} Q{ex} {y+34} {ex+rx} {y}" fill="none" stroke="{OL}" stroke-width="9" stroke-linecap="round"/>'
        if mood=='shock':
            e+=f'<ellipse cx="{ex}" cy="-14" rx="46" ry="50" fill="#fff" stroke="{OL}" stroke-width="7"/>';p+=f'<circle cx="{px}" cy="-10" r="15" fill="#1a0f12"/><circle cx="{px-5}" cy="-16" r="4.500" fill="#fff"/>';l+=f'<ellipse cx="{ex}" cy="-14" rx="49" ry="53" fill="#cf9468"/>'+lid(-10,46)
            w+=f'<path d="M{ex-sg*34} -96 Q{ex} -118 {ex+sg*44} -80" fill="none" stroke="#14111d" stroke-width="15" stroke-linecap="round"/>'
        elif mood=='smile': z=f'<path d="M{ex-36} -4 Q{ex} -50 {ex+36} -4" fill="none" stroke="{OL}" stroke-width="12" stroke-linecap="round"/>';e+=z;l+=z;w+=f'<path d="M{ex-sg*36} -76 Q{ex} -96 {ex+sg*40} -72" fill="none" stroke="#14111d" stroke-width="14" stroke-linecap="round"/>'
        else:
            T=mood=='tired';e+=f'<ellipse cx="{ex}" cy="-8" rx="42" ry="{30 if T else 36}" fill="#fff" stroke="{OL}" stroke-width="6"/>';p+=f'<circle cx="{px}" cy="2" r="16" fill="#1a0f12"/><circle cx="{px-5}" cy="-4" r="4" fill="#fff"/>'
            P.setdefault('_lid','');P['_lid']+=f'<path d="M{ex-48} -8 Q{ex} -{62 if T else 52} {ex+48} -8 Q{ex} -{22 if T else 34} {ex-48} -8Z" fill="#b97f55" stroke="{OL}" stroke-width="5"/>'
            h+=f'<path d="M{ex-30} 34 Q{ex} 46 {ex+30} 34" fill="none" stroke="#8a5540" stroke-width="6" stroke-linecap="round"/>';l+=f'<ellipse cx="{ex}" cy="-8" rx="46" ry="40" fill="#cf9468"/>'+lid(-2,44)
            w+=f'<path d="M{ex-sg*38} {-72 if T else -92} L{ex+sg*42} {-76 if T else -66}" stroke="#14111d" stroke-width="14" stroke-linecap="round"/>'
    ul=P.pop('_lid','')
    if mood=='sad': l+=''.join(f'<path d="M{sg*62+sg*14} 34 q{sg*10} 46 {sg*2} 98" fill="none" stroke="#bfeaff" stroke-width="10" stroke-linecap="round"/>' for sg in(-1,1));ul+=''.join(f'<path d="M{sg*62+sg*14} 34 q{sg*10} 46 {sg*2} 98" fill="none" stroke="#bfeaff" stroke-width="10" stroke-linecap="round"/>' for sg in(-1,1))
    P['head']=h;P['eyes']=e;P['pupils']=p;P['upper']=ul;P['lids']=l
    M1=f'<path d="M-32 116 Q0 96 32 116 Q0 142 -32 116Z" fill="#2a0a10" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>';M2=f'<path d="M-38 110 Q0 78 38 110 Q38 158 0 160 Q-38 158 -38 110Z" fill="#2a0a10" stroke="{OL}" stroke-width="7"/><path d="M-26 105 Q0 88 26 105 L22 114 Q0 102 -22 114Z" fill="#fff"/><path d="M-20 148 Q0 130 20 148 Q0 158 -20 148Z" fill="#a83a48"/>'
    P['mouth0']={'shock':f'<path d="M-36 118 Q0 88 36 118 Q32 148 0 150 Q-32 148 -36 118Z" fill="#2a0a10" stroke="{OL}" stroke-width="7"/><path d="M-24 111 Q0 96 24 111 L20 119 Q0 108 -20 119Z" fill="#fff"/>','smile':f'<path d="M-52 92 Q0 160 52 92 Q0 112 -52 92Z" fill="#fff" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>','sad':'<path d="M-38 132 Q0 100 38 132" fill="none" stroke="#5a2a22" stroke-width="10" stroke-linecap="round"/>'}.get(mood,'<path d="M-30 116 L30 114" fill="none" stroke="#5a2a22" stroke-width="10" stroke-linecap="round"/>')
    P['mouth1']=M1;P['mouth2']=M2
    if mood=='shock': P['sweat']=''.join(f'<path d="M{a} {b} q-{h_*.6:.0f} {h_} 0 {h_*1.5:.0f} q{h_*.6:.0f} -{h_*.5:.0f} 0 -{h_*1.5:.0f}Z" fill="#bfe9ff" stroke="#2a4a66" stroke-width="3"/>' for a,b,h_ in((-134,-66,24),(124,-92,28),(134,24,20)))
    t='<path d="M-168 -6 Q-190 -250 0 -262 Q190 -250 168 -6 Q150 -60 138 -104 Q96 -92 70 -138 Q30 -92 -30 -128 Q-70 -86 -128 -104 Q-150 -60 -168 -6Z" fill="#14111d"/><path d="M-120 -190 Q-40 -240 60 -224" fill="none" stroke="#3a4a66" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
    if who=='jae': t='<ellipse cx="20" cy="-292" rx="74" ry="58" fill="#14111d"/><path d="M-10 -300 q30 -26 60 0" fill="none" stroke="#3a4a66" stroke-width="7"/>'+t+'<circle cx="-160" cy="52" r="13" fill="#ffd257"/><circle cx="160" cy="52" r="13" fill="#ffd257"/>'
    if who=='angler': t+='<path d="M-150 -132 Q-146 -304 0 -306 Q146 -304 150 -132Z" fill="#cdb98a" stroke="#10131c" stroke-width="9"/><path d="M-152 -166 Q0 -134 152 -166 L150 -128 Q0 -98 -150 -128Z" fill="#6b5a35"/><path d="M-148 -142 Q0 -104 148 -142 Q226 -112 236 -76 Q0 -112 -236 -76 Q-226 -112 -148 -142Z" fill="#dccb9f" stroke="#10131c" stroke-width="9" stroke-linejoin="round"/>'
    P['hair']=t;P['brows']=w
    for q in P:
        if who=='boy': P[q]=P[q].replace('#14111d','#3a2418').replace('#3a4a66','#7a5238').replace('#2f5f9c','#4f7a3a').replace('#234a7c','#36572a')
        if who=='jae': P[q]=P[q].replace('#2f5f9c','#b5303a').replace('#234a7c','#7f1d27')
        if who=='angler': P[q]=P[q].replace('#2f5f9c','#e8742c').replace('#234a7c','#a84a14').replace('#14111d','#2a1a14').replace('#3a4a66','#5a4034')
    return P
def man(x,y,s,look=0,mood='shock',who='hero',pose='',full=False): return _still(man_parts(mood,who,pose,full,look),x,y,s)
