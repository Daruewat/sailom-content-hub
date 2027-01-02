"""ฉากตกปลาแบบประกอบได้ เลือก ปลา x เหยื่อ x สถานที่ x เหตุการณ์
f_under act: roam look nibble bite chase hide gulp   f_bait   f_cast act: cast wait fight   (f_host f_catch รับ place, f_catch รับ fish)
fish: chado chon kasup krai kod duk nil   bait: ผิวน้ำ frog popper / กบกระโดด jump ตะโขง takhong / ลาก plug minnow kradi shad spoon spinner softworm / สดใช้ทุ่น baitfish shrimp earthworm bread
place: lake river canal res dam rain dawn pond
ข้อมูลที่ภาพต้องถูก: นิลลำตัวแบนลึก หางมีลายเส้นตั้ง  ช่อนไม่มีแถบดำยาว มีบั้งเฉียงใต้ข้างตัว  กระสูบมีแถบดำตั้งใต้ครีบหลัง หางแดงขอบดำ  ดุกหนวด 4 คู่
กรายมีจุดดำขอบขาวเรียงท้ายตัว ครีบก้นยาวติดหาง  กดคังหางแดง หนวดยาว
ช่อน ชะโด กราย ดุก ขึ้นมาฮุบอากาศที่ผิวน้ำ (นิล กระสูบ กดคัง ไม่ทำ)  ขนมปังกับไส้เดือนใช้ทุ่น เหยื่อปลอมใช้การลาก"""
import math,random
import numpy as np,cv2
import motion as M
from motion import Sp,put,T,mul,ease,TAU,D
import fish as F1
from cover import tw
K=F1.K;ST=f'stroke="{K}" stroke-linejoin="round" stroke-linecap="round"'
PLACES=('lake','river','canal','res','dam','rain','dawn','pond','hya','lotus','bridge');AIR=('chon','chado','krai','duk');FLOAT=('bread','earthworm','baitfish','shrimp');SURF=('frog','popper','jump','takhong')
SKY={'bridge':('#3f9fdd','#e6f3ea'),'lake':('#2fa8e0','#d3f3ee'),'pond':('#48b4e8','#e6f7e4'),'rain':('#5d7280','#a9bcc0'),'dawn':('#4a5fa8','#ffc27a'),'dam':('#2c8fdc','#cfeefa'),'river':('#4aa7dd','#f3efd0'),'canal':('#45b0dc','#dff5dc'),'hya':('#45b0dc','#dff5dc'),'lotus':('#3aa8e4','#e2f6ec'),'res':('#3a9ae0','#d8f0f4')}
WAT={'bridge':('#8fc0a0','#3b8276','#153f48'),'lake':('#3fb3a4','#1b7f80','#0a3d4c'),'pond':('#7dbb7a','#3f8a5c','#1a4a3c'),'rain':('#b09a68','#7f6b42','#433a26'),'dawn':('#d59a78','#3f6f80','#16324e'),'dam':('#4fb8dc','#1c74ac','#0b3560'),'river':('#b3b878','#6f8a52','#2c4634'),'canal':('#86bf80','#3c8a68','#154640'),'hya':('#5f9a68','#2a6650','#0e322e'),'lotus':('#6fb58c','#2c7463','#0f3a3a'),'res':('#5cbccb','#207f98','#0c3f58')}
def grads(p):
    a,b=SKY[p];c=WAT[p];return f'<defs><linearGradient id="psky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient><linearGradient id="pwat" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c[0]}"/><stop offset=".45" stop-color="{c[1]}"/><stop offset="1" stop-color="{c[2]}"/></linearGradient></defs>'
S_=lambda p,q,W,H,ox=0,oy=0:F1.S_(grads(p)+q,W,H,ox,oy)
def place(sc): return sc.get('place') if sc.get('place') in PLACES else 'lake'

# ---------- ปลา หัวหันขวา (0,0)=กลางตัว ----------
def eye(x,y,r=20,c='#ffd23a'): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{K}" stroke-width="7"/><circle cx="{x+4}" cy="{y}" r="{r*.5:.0f}" fill="{K}"/><circle cx="{x+8}" cy="{y-5}" r="{r*.2:.0f}" fill="#fff"/>'
def nil(op=0):
    r=random.Random(3);o=f'<path d="M-206 -34 L-318 -96 Q-300 0 -318 96 L-206 34Z" fill="#93a09a" {ST} stroke-width="9"/>'+''.join(f'<path d="M{-300+i*17} {-78+i*8} Q{-290+i*17} 0 {-300+i*17} {78-i*8}" fill="none" stroke="#4d5a56" stroke-width="6"/>' for i in range(5))
    o+=f'<path d="M150 -120 '+' '.join(f'L{140-i*32} {-176+abs(i-4)*2} L{124-i*32} {-140+i*3}' for i in range(9))+f' Q-190 -150 -236 -92 L-190 -60 L120 -96Z" fill="#7d8b86" {ST} stroke-width="8"/><path d="M-20 122 L-44 176 Q-140 170 -190 96 L-160 60Z" fill="#a08f8c" {ST} stroke-width="8"/>'
    m='L286 6 Q252 20 262 44' if op else 'Q286 14 262 40'
    o+=f'<path d="M282 -6 Q236 -92 130 -130 Q-40 -164 -180 -66 L-218 -36 L-218 36 L-180 70 Q-40 158 110 132 Q210 108 262 40 {"Q250 18 282 -6" if op else "Q290 14 282 -6"}Z" fill="#a9b6ae" {ST} stroke-width="11"/><path d="M-196 46 Q-20 96 250 48 Q200 104 108 122 Q-40 146 -172 62Z" fill="#f0d9c8"/>'
    o+=''.join(f'<path d="M{x} {-118+abs(x+20)*.22:.0f} Q{x-12} 0 {x} {86-abs(x+20)*.16:.0f}" stroke="#5e6d66" stroke-width="20" opacity=".45" fill="none"/>' for x in range(-170,110,44))
    o+=''.join(f'<path d="M{x} {y} q11 10 0 20" fill="none" stroke="{K}" stroke-width="3.5" opacity=".22"/>' for x in range(-160,110,36) for y in range(-88,70,34))
    if op: o+=f'<path d="M282 -6 Q240 14 262 42 Q226 22 228 6Z" fill="#c4434e" {ST} stroke-width="6"/>'
    else: o+=f'<path d="M280 12 Q252 24 226 20" fill="none" {ST} stroke-width="7"/>'
    return o+f'<path d="M140 -112 Q104 0 136 118" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M104 18 Q30 14 -8 58 Q40 86 108 54Z" fill="#c9b3a8" {ST} stroke-width="7"/>'+eye(200,-36,22)
def chon(op=0):
    o=f'<path d="M-340 -30 Q-430 -92 -452 -54 Q-436 0 -452 58 Q-424 90 -340 32Z" fill="#5a4a34" {ST} stroke-width="9"/>'
    o+=f'<path d="M96 -76 Q-80 -140 -310 -62 L-326 -26 L90 -50Z" fill="#5c4c36" {ST} stroke-width="8"/>'+''.join(f'<path d="M{x} -{62+26*math.cos((x+90)/200):.0f} l-13 -24" stroke="{K}" stroke-width="4" opacity=".45"/>' for x in range(-280,84,34))
    o+=f'<path d="M-40 70 Q-180 116 -316 52 L-322 30 L-40 50Z" fill="#8c7a58" {ST} stroke-width="8"/>'
    b='M330 -44 Q240 -84 90 -80 Q-160 -78 -350 -32 L-350 34 Q-160 86 80 82 Q210 80 290 52 Q244 22 232 0 Q268 -20 330 -44Z' if op else 'M356 4 Q330 -40 236 -66 Q160 -84 90 -80 Q-160 -78 -350 -32 L-350 34 Q-160 86 80 82 Q230 80 312 44 Q346 28 356 4Z'
    o+=f'<path d="{b}" fill="#7a6445" {ST} stroke-width="11"/><path d="M-340 28 Q-160 40 80 40 Q210 42 {"270 40" if op else "332 24"} Q220 72 80 76 Q-150 80 -340 30Z" fill="#f4ead0"/>'
    o+=''.join(f'<path d="M{x} {-8+abs(i%2)*4} l-26 26 l16 26" fill="none" stroke="#33281a" stroke-width="15" stroke-linecap="round" stroke-linejoin="round" opacity=".85"/>' for i,x in enumerate(range(-280,110,54)))
    o+=''.join(f'<path d="M{x} {-52} q-8 18 -22 26" fill="none" stroke="#33281a" stroke-width="10" stroke-linecap="round" opacity=".5"/>' for x in range(-250,120,60))
    if op: o+=f'<path d="M322 -42 Q262 -18 232 0 Q246 24 284 48 Q222 40 190 2 Q224 -32 322 -42Z" fill="#c4434e" {ST} stroke-width="6"/>'
    else: o+=f'<path d="M354 12 Q300 18 236 30" fill="none" {ST} stroke-width="7"/>'
    return o+f'<path d="M122 -76 Q92 0 118 78" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M96 28 Q30 28 16 62 Q50 80 98 58Z" fill="#9a8661" {ST} stroke-width="7"/>'+eye(222,-36,19)
def kasup(op=0):
    o=f'<path d="M-216 -20 L-344 -112 Q-300 -50 -286 0 Q-300 50 -344 112 L-216 22Z" fill="#e8543a" {ST} stroke-width="9"/><path d="M-236 -34 L-338 -106 M-236 36 L-338 106" stroke="#1b1b1f" stroke-width="16" stroke-linecap="round"/>'
    o+=f'<path d="M44 -98 L10 -184 Q-20 -140 -74 -92Z" fill="#e8765a" {ST} stroke-width="8"/><path d="M-60 88 L-96 140 L-128 72Z" fill="#f08c6c" {ST} stroke-width="8"/>'
    b='M270 -16 Q190 -84 60 -100 Q-100 -104 -226 -26 L-226 26 Q-100 98 50 98 Q170 88 246 40 Q228 16 270 -16Z' if op else 'M280 6 Q210 -82 60 -100 Q-100 -104 -226 -26 L-226 26 Q-100 98 50 98 Q210 86 280 6Z'
    o+=f'<path d="{b}" fill="#b9c8cf" {ST} stroke-width="11"/><path d="M-214 16 Q0 44 {"240 38" if op else "268 16"} Q180 78 50 90 Q-100 90 -214 16Z" fill="#f7fafa"/><path d="M22 -96 Q-6 -30 6 44" stroke="#1d2328" stroke-width="30" stroke-linecap="round" fill="none"/>'
    o+=''.join(f'<path d="M{x} {y} q14 12 0 24" fill="none" stroke="{K}" stroke-width="4" opacity=".25"/>' for x in range(-180,120,40) for y in(-62,-28,6))
    o+=f'<path d="M270 -14 Q232 14 246 38 Q212 22 208 2Z" fill="#c4434e" {ST} stroke-width="6"/>' if op else f'<path d="M276 14 Q240 26 210 20" fill="none" {ST} stroke-width="7"/>'
    return o+f'<path d="M136 -84 Q106 0 134 82" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M104 34 Q50 40 34 70 Q70 84 108 60Z" fill="#f08c6c" {ST} stroke-width="7"/>'+eye(196,-30,21,'#fff')
def duk(op=0):
    o=f'<path d="M-330 -24 Q-420 -76 -440 -40 Q-426 2 -440 44 Q-416 78 -330 26Z" fill="#49505c" {ST} stroke-width="9"/><path d="M110 -66 Q-80 -116 -316 -54 L-326 -20 L100 -44Z" fill="#4c5460" {ST} stroke-width="8"/><path d="M10 64 Q-160 108 -312 48 L-318 24 L10 44Z" fill="#6a7180" {ST} stroke-width="8"/>'
    b='M322 -22 Q250 -76 130 -76 Q-140 -72 -340 -26 L-340 30 Q-140 78 110 78 Q230 74 296 44 Q262 16 322 -22Z' if op else 'M336 8 Q316 -50 220 -68 Q170 -78 130 -76 Q-140 -72 -340 -26 L-340 30 Q-140 78 110 78 Q290 72 336 8Z'
    o+=f'<path d="{b}" fill="#5c6472" {ST} stroke-width="11"/><path d="M-330 22 Q-120 36 100 36 Q230 38 {"286 38" if op else "322 22"} Q240 66 110 70 Q-140 70 -330 24Z" fill="#dfe0dc"/>'
    r=random.Random(6);o+=''.join(f'<circle cx="{r.randint(-290,110)}" cy="{r.randint(-52,10)}" r="4" fill="#d5dade" opacity=".5"/>' for _ in range(26))
    o+=''.join(f'<path d="M{x} {y} q{a} {b} {c} {d}" fill="none" stroke="{K}" stroke-width="9" stroke-linecap="round"/>' for x,y,a,b,c,d in((300,-28,50,-60,120,-56),(318,-6,70,-24,130,2),(306,30,60,20,104,64),(270,46,30,50,60,86)))
    if op: o+=f'<path d="M318 -20 Q270 12 294 42 Q250 30 240 6Z" fill="#c4434e" {ST} stroke-width="6"/>'
    return o+f'<path d="M136 -74 Q104 0 132 76" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M110 30 Q40 34 24 64 Q64 80 114 58Z" fill="#6a7180" {ST} stroke-width="7"/>'+eye(236,-34,13,'#f4efc9')
def krai(op=0):
    b='M300 -6 Q210 -58 120 -64 Q40 -120 -60 -118 Q-200 -96 -330 -4 Q-352 14 -330 26 Q-180 150 -20 132 Q120 118 200 72 Q250 56 270 38 Q236 16 300 -6Z' if op else 'M306 18 Q250 -40 120 -62 Q40 -120 -60 -118 Q-200 -96 -330 -4 Q-352 14 -330 26 Q-180 150 -20 132 Q130 116 210 72 Q286 52 306 18Z'
    o=f'<path d="{b}" fill="#c3ccd0" {ST} stroke-width="11"/><path d="M-322 22 Q-180 78 -10 80 Q70 84 120 98 Q50 130 -20 126 Q-180 142 -322 22Z" fill="#8d9aa2" {ST} stroke-width="7"/>'+''.join(f'<path d="M{x} {44+36*math.sin(math.pi*(x+330)/480):.0f} l-14 {34*math.sin(math.pi*(x+340)/500)+8:.0f}" stroke="{K}" stroke-width="4" opacity=".4"/>' for x in range(-290,100,26))
    o+=f'<path d="M-66 -114 Q-60 -176 -108 -186 Q-124 -150 -112 -108Z" fill="#8d9aa2" {ST} stroke-width="7"/><path d="M-250 -46 Q-100 -108 40 -92 Q120 -58 200 -36 Q60 -52 -60 -56 Q-170 -44 -300 -4Z" fill="#7f8c94" opacity=".7"/>'
    o+=''.join(f'<circle cx="{x}" cy="{y}" r="{q+7}" fill="#f4f7f7"/><circle cx="{x}" cy="{y}" r="{q}" fill="#171b1f"/>' for x,y,q in((-20,34,15),(-74,36,16),(-128,34,16),(-180,30,14),(-228,24,12),(-270,18,9)))
    if op: o+=f'<path d="M296 -4 Q240 16 266 38 Q222 30 206 10Z" fill="#c4434e" {ST} stroke-width="6"/>'
    else: o+=f'<path d="M302 22 Q252 34 206 26" fill="none" {ST} stroke-width="7"/>'
    return o+f'<path d="M130 -58 Q98 20 128 104" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M106 40 Q54 42 34 70 Q72 88 110 66Z" fill="#a3afb5" {ST} stroke-width="7"/>'+eye(212,-10,21)
def kod(op=0):
    o=f'<path d="M-300 -26 L-442 -112 Q-396 -52 -372 -2 Q-396 50 -438 104 L-300 30Z" fill="#e23b2c" {ST} stroke-width="9"/><path d="M-60 -74 Q-120 -128 -232 -92 L-250 -44Z" fill="#565d66" {ST} stroke-width="8"/><path d="M96 -80 L74 -184 Q30 -150 -10 -78Z" fill="#565d66" {ST} stroke-width="8"/><path d="M-120 72 L-160 124 L-216 56Z" fill="#6f7780" {ST} stroke-width="8"/>'
    b='M318 -20 Q250 -84 120 -88 Q-120 -92 -312 -30 L-312 32 Q-110 90 110 86 Q236 82 294 48 Q256 18 318 -20Z' if op else 'M334 12 Q312 -56 214 -78 Q160 -90 116 -88 Q-120 -92 -312 -30 L-312 32 Q-110 90 110 86 Q292 80 334 12Z'
    o+=f'<path d="{b}" fill="#676f79" {ST} stroke-width="11"/><path d="M-304 24 Q-100 44 110 44 Q230 46 {"284 40" if op else "320 26"} Q240 74 110 78 Q-110 82 -304 26Z" fill="#eceae2"/>'
    o+=''.join(f'<path d="M{x} {y} q{a} {b_} {c} {d}" fill="none" stroke="{K}" stroke-width="13" stroke-linecap="round"/><path d="M{x} {y} q{a} {b_} {c} {d}" fill="none" stroke="#f1efe8" stroke-width="5" stroke-linecap="round"/>' for x,y,a,b_,c,d in((296,-26,20,-70,96,-86),(262,54,-60,90,-170,80),(284,48,10,60,-40,92)))
    if op: o+=f'<path d="M314 -18 Q268 14 292 46 Q246 32 236 6Z" fill="#c4434e" {ST} stroke-width="6"/>'
    else: o+=f'<path d="M330 18 Q280 34 226 26" fill="none" {ST} stroke-width="7"/>'
    return o+f'<path d="M136 -86 Q104 0 132 84" fill="none" {ST} stroke-width="7" opacity=".6"/><path d="M110 34 Q40 40 26 72 Q66 88 114 62Z" fill="#7d858e" {ST} stroke-width="7"/>'+eye(228,-32,16,'#f4efc9')
# ชื่อ: (วาด, ระยะปาก, ขนาดในฉาก)
FISH={'chado':(lambda op=0:F1.chado(op),290,.80),'chon':(chon,300,.74),'nil':(nil,272,.74),'kasup':(kasup,262,.74),'duk':(duk,300,.70),'krai':(krai,284,.76),'kod':(kod,306,.80)}

# ---------- เหยื่อ (0,0)=กลาง หัว/จุดผูกสายอยู่ขวา ----------
def treble(x,y): return f'<g transform="translate({x},{y})" fill="none" stroke="{K}" stroke-width="7" stroke-linecap="round"><path d="M0 -12 V18 Q0 44 -22 34 l-2 -14"/><path d="M0 18 Q0 44 22 34 l2 -14"/><path d="M0 18 V36"/></g>'
def jhook(w=9): return f'<path d="M0 -74 V26 Q0 70 -40 62 Q-70 54 -62 14 l14 16" fill="none" stroke="#2a3038" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def bread(): return jhook()+f'<path d="M-44 -14 Q-52 -52 -12 -56 Q30 -66 48 -34 Q68 2 40 34 Q10 58 -26 44 Q-58 26 -44 -14Z" fill="#f3dca6" {ST} stroke-width="8"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{a*.7:.0f}" fill="#d9b36c"/>' for x,y,a in((-16,-22,7),(18,-30,5),(26,4,8),(-10,16,6),(2,-6,4)))+f'<path d="M-62 14 l14 16" stroke="#2a3038" stroke-width="9" stroke-linecap="round"/>'
def earthworm():
    p='M8 -58 Q46 -40 14 -14 Q-30 10 16 34 Q52 58 20 92 Q-6 116 -40 98';return jhook()+f'<path d="{p}" fill="none" stroke="{K}" stroke-width="34" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#d9786e" stroke-width="22" stroke-linecap="round"/><path d="{p}" fill="none" stroke="#a84e4a" stroke-width="22" stroke-dasharray="4 13"/><path d="M22 2 Q-2 8 2 20" fill="none" stroke="#f2a99c" stroke-width="22" stroke-linecap="round"/>'
def softworm():
    b='M92 0 Q40 -20 -60 -12 Q-104 -8 -122 14 Q-144 46 -112 56 Q-92 58 -92 40';return f'<path d="{b}" fill="none" stroke="{K}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><path d="{b}" fill="none" stroke="#7a3fc0" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/><path d="M80 -6 Q30 -24 -56 -18" fill="none" stroke="#c79bf2" stroke-width="7" stroke-linecap="round"/><path d="M106 -4 L84 8 Q40 20 24 34 Q-14 60 -30 24 L-18 -14 l12 14" fill="none" stroke="#2a3038" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M118 0 L72 -24 L66 22Z" fill="#59616c" {ST} stroke-width="7"/>'
def plug():
    """ปลั๊กใหญ่ ตัวป้อม ลิ้นยาวใสดำลึก"""
    return treble(18,44)+treble(-92,18)+f'<path d="M84 18 L186 92 Q200 112 176 112 Q150 108 60 40Z" fill="#e2f4fb" opacity=".9" {ST} stroke-width="7"/><path d="M92 34 L170 96" stroke="#9fc3d2" stroke-width="5"/><path d="M118 10 Q92 -56 10 -58 Q-72 -46 -122 6 Q-66 52 14 54 Q92 48 118 10Z" fill="#8fe03a" {ST} stroke-width="9"/><path d="M-112 8 Q0 22 114 14 Q88 44 14 48 Q-60 46 -112 8Z" fill="#fff4b8"/><path d="M-116 4 Q-60 -46 10 -54 Q84 -52 108 -8 Q40 -30 -20 -24 Q-70 -16 -116 4Z" fill="#2f7a2a"/>'+''.join(f'<path d="M{x} {y} q-10 18 -4 36" stroke="#1d3a14" stroke-width="10" stroke-linecap="round" fill="none"/>' for x,y in((-60,-22),(-26,-28),(10,-30)))+f'<path d="M58 -40 Q40 4 60 44" fill="none" stroke="{K}" stroke-width="6" opacity=".55"/>'+eye(84,-10,15,'#ff5a3a')
def minnow():
    """มินนาว ตัวเพรียวยาว ลิ้นสั้น"""
    return treble(40,24)+treble(-28,24)+treble(-138,14)+f'<path d="M128 6 L164 38 Q166 48 148 46 L112 18Z" fill="#e2f4fb" opacity=".9" {ST} stroke-width="6"/><path d="M146 0 Q104 -32 20 -32 Q-80 -28 -142 2 Q-80 28 20 28 Q104 26 146 0Z" fill="#dfe8ee" {ST} stroke-width="9"/><path d="M-136 0 Q-80 -24 20 -28 Q100 -28 136 -4 Q60 -8 -20 -6 Q-90 -4 -136 0Z" fill="#2f78c8"/><path d="M-118 6 H92" stroke="#ff6a4a" stroke-width="6" stroke-linecap="round"/>'+''.join(f'<path d="M{x} 12 q8 6 0 12" stroke="#8aa0ac" stroke-width="4" fill="none"/>' for x in range(-90,80,26))+f'<path d="M92 -24 Q80 0 92 22" fill="none" stroke="{K}" stroke-width="6" opacity=".5"/>'+eye(114,-6,12,'#ffd23a')
def kradi():
    """กระดี่ แผ่นโลหะบาง หัวถึงท้องเป็นตะกั่วสี ตะขอท้าย"""
    return treble(-128,6)+f'<path d="M96 6 Q60 -46 -20 -70 Q-90 -76 -124 -8 Q-60 -2 -20 26 Q50 40 96 6Z" fill="#dbe3e8" {ST} stroke-width="8"/><path d="M-100 -20 Q-60 -52 0 -50" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M108 6 Q92 -34 44 -36 Q4 -30 -40 12 Q-6 54 44 56 Q94 46 108 6Z" fill="#e8322c" {ST} stroke-width="9"/><path d="M-30 16 Q30 26 102 14 Q84 46 44 50 Q0 48 -30 16Z" fill="#ffd23a"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="6" fill="{K}"/>' for x,y in((-6,-52),(-40,-54),(-72,-46)))+f'<circle cx="26" cy="-54" r="9" fill="none" stroke="{K}" stroke-width="6"/>'+eye(66,-2,17,'#fff')
def shad():
    """ปลายาง หางกระดก"""
    return treble(6,34)+f'<path d="M-96 4 Q-124 -6 -140 -40 Q-176 -34 -172 6 Q-168 46 -138 44 Q-126 14 -96 14Z" fill="#ff4a3a" {ST} stroke-width="8"/><path d="M122 4 Q92 -42 20 -42 Q-50 -34 -104 0 L-100 18 Q-40 34 24 34 Q92 36 122 4Z" fill="#f3e08a" {ST} stroke-width="9"/><path d="M116 -2 Q88 -38 20 -38 Q-46 -30 -100 2 Q-20 -8 40 -10 Q90 -10 116 -2Z" fill="#4f7f35"/>'+''.join(f'<path d="M{x} -22 q-6 14 0 28" stroke="#24401a" stroke-width="9" stroke-linecap="round" fill="none"/>' for x in(-54,-20,14,46))+eye(86,-8,14,'#ffd23a')+f'<path d="M30 -38 V-74 Q30 -100 2 -94 Q-16 -86 -10 -66 l14 -4" fill="none" stroke="#2a3038" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="130" cy="2" r="9" fill="none" stroke="{K}" stroke-width="6"/>'
def takhong():
    """ตะโขง ตัวเป็นปล้องคล้ายจระเข้ ขาเล็ก หางพายงอน เบ็ดเดี่ยวซ่อนหลัง"""
    c='#8a34c8';o=f'<path d="M-58 8 Q-104 14 -128 -6 Q-150 -30 -130 -52 Q-104 -72 -88 -50 Q-80 -34 -96 -24" fill="none" stroke="{K}" stroke-width="36" stroke-linecap="round"/><path d="M-58 8 Q-104 14 -128 -6 Q-150 -30 -130 -52 Q-104 -72 -88 -50 Q-80 -34 -96 -24" fill="none" stroke="{c}" stroke-width="22" stroke-linecap="round"/>'
    o+=''.join(f'<path d="M{x} 22 l{-14} 30 l16 4 l12 -26Z" fill="{c}" {ST} stroke-width="7"/>' for x in(-20,52))
    o+=f'<path d="M132 4 Q118 -16 82 -22 Q30 -42 -24 -32 Q-62 -22 -72 4 Q-62 28 -24 34 Q40 40 84 24 Q122 20 132 4Z" fill="{c}" {ST} stroke-width="9"/>'+''.join(f'<path d="M{x} -30 Q{x-10} 2 {x} 32" fill="none" stroke="#4d1476" stroke-width="7"/>' for x in(-36,-8,20,48))+''.join(f'<path d="M{x} -30 l8 -16 l12 14Z" fill="#b56af0" {ST} stroke-width="5"/>' for x in(-44,-16,12,40))
    return o+f'<path d="M-30 -18 Q30 -26 70 -14" stroke="#d2a4f7" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M130 6 Q104 12 84 10" fill="none" stroke="#4d1476" stroke-width="6"/>'+eye(86,-12,10,'#c8f03a')+f'<path d="M128 2 L104 -6 M98 26 Q60 60 6 56 Q-34 50 -28 20 l12 12" fill="none" stroke="#2a3038" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>'
def jump():
    """กบกระโดด ตัวไม้ทรงหยดน้ำ หน้าตัดเฉียง พู่ยางบานรอบท้าย"""
    q=random.Random(7);o=f'<path d="M-36 4 H-118 Q-168 6 -160 -38 l-16 16 M-60 8 H-112 Q-150 26 -146 48" fill="none" stroke="#2a3038" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/><path d="M-50 4 H-104" stroke="#d8322c" stroke-width="17" stroke-linecap="round"/>'
    for i in range(34): a=math.radians(60+i*240/33);L=q.uniform(62,96);o+=f'<path d="M-34 2 L{-40+L*math.cos(a):.0f} {2+L*math.sin(a):.0f}" stroke="{("#ffd21f","#1f8fd0","#ff5a2a")[i%3]}" stroke-width="7" stroke-linecap="round"/>'
    return o+f'<path d="M118 -40 Q136 -10 104 30 Q50 36 0 24 Q-40 12 -40 0 Q-36 -14 0 -26 Q56 -46 118 -40Z" fill="#2fb45a" {ST} stroke-width="9"/><path d="M-34 4 Q30 18 108 22 L104 30 Q50 36 0 24 Q-30 14 -34 4Z" fill="#ffe36a"/><path d="M118 -40 Q136 -10 104 30 Q92 -4 118 -40Z" fill="#1c7a3c" {ST} stroke-width="6"/>'+''.join(f'<path d="M{x} -28 l10 18 l-14 14" fill="none" stroke="#12351f" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' for x in(-4,24))+eye(74,-14,15,'#fff')+f'<circle cx="130" cy="-8" r="10" fill="none" stroke="{K}" stroke-width="7"/>'
def blade(z=1.):
    return f'<path d="M-84 8 L-112 4" stroke="{K}" stroke-width="9" stroke-linecap="round"/><circle cx="-116" cy="4" r="9" fill="none" stroke="{K}" stroke-width="6"/><g transform="translate(-122,4) scale({z}) translate(122,-4)"><path d="M-122 4 Q-150 -30 -196 -18 Q-222 0 -198 26 Q-152 40 -122 4Z" fill="#dfe6ea" {ST} stroke-width="8"/><path d="M-192 2 Q-166 -14 -142 0" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round"/></g>'
def frogth():
    """กบยางไทย มีใบพัดห้อยท้าย"""
    return blade()+F1.frogbody()+F1.hook()
def spoon(): return treble(-112,20)+f'<path d="M108 0 Q70 -52 -30 -46 Q-104 -38 -108 0 Q-104 40 -30 46 Q70 50 108 0Z" fill="#dfe7ec" {ST} stroke-width="9"/><path d="M80 -12 Q20 -36 -60 -26 Q-10 -10 60 -4Z" fill="#fff"/><path d="M-92 14 Q-20 40 74 14" stroke="#8fa0ab" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M-20 -46 Q4 0 -20 46 L-54 44 Q-30 0 -54 -44Z" fill="#e8382e"/><circle cx="112" cy="0" r="11" fill="none" stroke="{K}" stroke-width="7"/>'
def popper(): return treble(16,36)+treble(-86,28)+f'<path d="M108 -34 Q60 -52 0 -46 Q-90 -36 -124 -4 Q-90 34 0 42 Q60 46 108 32 Q86 0 108 -34Z" fill="#e8382e" {ST} stroke-width="9"/><path d="M-116 0 Q-20 20 92 12 L100 30 Q50 42 0 38 Q-84 32 -116 0Z" fill="#fff6e0"/><path d="M108 -34 Q86 0 108 32 Q122 0 108 -34Z" fill="#7a1a14" {ST} stroke-width="6"/><path d="M-124 -4 l-52 -16 M-124 -4 l-58 2 M-124 -4 l-50 20" stroke="#ffd23a" stroke-width="7" stroke-linecap="round"/>'+eye(66,-16,14,'#fff')
def spinner(): return f'<path d="M108 0 L20 -96 L-60 -104" fill="none" stroke="#5b646e" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><path d="M108 0 L30 40" stroke="#5b646e" stroke-width="9" stroke-linecap="round"/><path d="M-62 -104 Q-104 -148 -150 -120 Q-172 -92 -136 -78 Q-96 -72 -62 -104Z" fill="#f2c230" {ST} stroke-width="8"/><path d="M-140 -108 Q-112 -126 -84 -108" stroke="#fff6c2" stroke-width="7" fill="none" stroke-linecap="round"/>'+''.join(f'<path d="M14 44 q-60 {a} -128 {b}" fill="none" stroke="{c}" stroke-width="10" stroke-linecap="round"/>' for a,b,c in((-30,-24,'#9be03a'),(-14,-2,'#fff'),(0,18,'#9be03a'),(16,36,'#fff'),(30,56,'#9be03a')))+f'<path d="M10 46 H-70 Q-104 46 -100 16 l14 10" fill="none" stroke="#2a3038" stroke-width="8" stroke-linecap="round"/><circle cx="26" cy="42" r="25" fill="#ffffff" {ST} stroke-width="8"/>'+eye(32,38,8,'#ffd23a')+f'<circle cx="112" cy="0" r="9" fill="none" stroke="{K}" stroke-width="6"/>'
def baitfish(): return f'<path d="M-70 40 L-124 6 L-112 42 L-126 76Z" fill="#8fa3ad" {ST} stroke-width="7"/><path d="M106 44 Q60 2 0 4 Q-50 14 -76 40 Q-46 74 4 80 Q64 82 106 44Z" fill="#cfdbe0" {ST} stroke-width="8"/><path d="M-66 44 Q10 58 96 48 Q60 74 4 74 Q-40 68 -66 44Z" fill="#fff"/><path d="M-50 38 H60" stroke="#5a7482" stroke-width="7"/>'+eye(72,36,9,'#fff')+f'<path d="M4 -74 V6 M-6 4 Q-34 -28 -8 -34 l4 14" fill="none" stroke="#2a3038" stroke-width="8" stroke-linecap="round"/>'
def shrimp(): return jhook(8)+f'<path d="M58 -8 Q30 -44 -14 -36 Q-62 -20 -58 34 Q-54 66 -22 78 L-44 98 M-22 78 L-6 102" fill="none" stroke="{K}" stroke-width="42" stroke-linecap="round" stroke-linejoin="round"/><path d="M58 -8 Q30 -44 -14 -36 Q-62 -20 -58 34 Q-54 66 -22 78 L-44 98 M-22 78 L-6 102" fill="none" stroke="#f4b59a" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/><path d="M-6 -54 L2 -20 M-44 -34 L-24 -8 M-74 4 L-42 12 M-74 42 L-42 38" stroke="#c97658" stroke-width="6"/><path d="M66 -14 Q110 -40 128 -84 M68 -6 Q120 -10 146 -40" fill="none" stroke="#c97658" stroke-width="5"/><path d="M20 4 l14 26 M-4 6 l10 28 M-24 18 l0 28" stroke="#c97658" stroke-width="6" stroke-linecap="round"/><circle cx="52" cy="-16" r="7" fill="{K}"/>'
BAIT={'frog':(frogth,122,.62),'bread':(bread,0,.72),'earthworm':(earthworm,0,.70),'softworm':(softworm,116,.62),'plug':(plug,118,.66),'minnow':(minnow,146,.60),'kradi':(kradi,30,.56),'shad':(shad,134,.62),'takhong':(takhong,132,.62),'jump':(jump,132,.62),'spoon':(spoon,122,.56),'popper':(popper,118,.60),'spinner':(spinner,116,.62),'baitfish':(baitfish,0,.66),'shrimp':(shrimp,0,.58)}
BOX=('frog','jump','takhong','shad','softworm','plug','minnow','kradi','spoon','popper')
def bobber(): return f'<path d="M0 -92 V70" stroke="{K}" stroke-width="7" stroke-linecap="round"/><path d="M0 -34 Q30 -22 26 6 Q22 40 0 46 Q-22 40 -26 6 Q-30 -22 0 -34Z" fill="#fff" {ST} stroke-width="7"/><path d="M0 -34 Q30 -22 27 4 L-27 4 Q-30 -22 0 -34Z" fill="#ff3b2e" {ST} stroke-width="7"/><path d="M0 -92 V-44" stroke="#ffb01f" stroke-width="10" stroke-linecap="round"/>'

# ---------- สถานที่ ----------
def umbrella(x,y,s,c): return f'<g transform="translate({x:.0f},{y:.0f}) scale({s})"><path d="M0 0 V-150" stroke="#6b4a2a" stroke-width="9"/><path d="M-110 -138 Q0 -236 110 -138 Q82 -152 55 -138 Q28 -152 0 -138 Q-28 -152 -55 -138 Q-82 -152 -110 -138Z" fill="{c}" {ST} stroke-width="7"/><path d="M-20 -140 Q0 -200 0 -216 Q0 -200 20 -140" fill="#fff" opacity=".55"/><rect x="-46" y="-46" width="34" height="46" rx="6" fill="#d8453a" stroke="{K}" stroke-width="5"/></g>'
def hyacinth(x,y,s,r,flower=False,root=0):
    """กอผักตบชวา: ใบกลมมัน ก้านพองเป็นกระเปาะ ดอกม่วง (y = ผิวน้ำ) root = ความยาวรากใต้น้ำ"""
    o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})">'
    if root:
        for i in range(7):
            a=(i-3)*13+r.uniform(-5,5);L=root*r.uniform(.6,1.)/s;q=r.uniform(-26,26);o+=f'<path d="M{a*.5:.0f} 0 Q{a+q:.0f} {L*.5:.0f} {a*1.7-q*.4:.0f} {L:.0f}" fill="none" stroke="#2a2430" stroke-width="13" stroke-linecap="round" opacity=".85"/><path d="M{a*.5:.0f} 0 Q{a+q:.0f} {L*.5:.0f} {a*1.7-q*.4:.0f} {L:.0f}" fill="none" stroke="#6b5570" stroke-width="5" stroke-linecap="round" stroke-dasharray="5 9"/>'
    if flower: o+='<path d="M4 -20 V-176" stroke="#4f8f3a" stroke-width="12" stroke-linecap="round"/>'+''.join(f'<ellipse cx="{4+dx}" cy="{dy}" rx="21" ry="26" fill="{c}" stroke="#5a3f96" stroke-width="4"/>' for dx,dy,c in((-20,-122,'#a889e6'),(26,-126,'#b79bee'),(-16,-162,'#b79bee'),(22,-166,'#a889e6'),(4,-194,'#c3abf4')))+'<ellipse cx="4" cy="-138" rx="9" ry="12" fill="#ffd84a"/>'
    for a,h in((-64,92),(62,98),(-32,124),(34,118),(0,74)):
        h*=r.uniform(.88,1.12);x1=math.sin(math.radians(a))*h*1.05;y1=-math.cos(math.radians(a))*h-6;c=r.choice(('#4fae45','#5fbf4e','#45a040'))
        o+=f'<path d="M0 4 L{x1:.0f} {y1:.0f}" stroke="#2f6f34" stroke-width="22" stroke-linecap="round"/><path d="M0 4 L{x1:.0f} {y1:.0f}" stroke="#8fd06a" stroke-width="12" stroke-linecap="round"/><ellipse cx="{x1*.42:.0f}" cy="{y1*.42:.0f}" rx="15" ry="21" transform="rotate({a} {x1*.42:.0f} {y1*.42:.0f})" fill="#a4dc7c" stroke="#2f6f34" stroke-width="4"/><g transform="translate({x1:.0f},{y1:.0f}) rotate({a*.8:.0f})"><path d="M0 14 Q-46 6 -42 -26 Q-34 -58 0 -60 Q34 -58 42 -26 Q46 6 0 14Z" fill="{c}" stroke="#2f6f34" stroke-width="5" stroke-linejoin="round"/><path d="M0 8 V-42 M-20 -44 Q-30 -30 -27 -14" fill="none" stroke="#c4f0a4" stroke-width="5" stroke-linecap="round" opacity=".8"/></g>'
    return o+'</g>'
def hyamat(W,y,s,seed,step=92,root=0,gap=None,jit=10):
    r=random.Random(seed);o='';x=-30;i=0
    while x<W+60:
        if not(gap and gap[0]<x<gap[1]): o+=hyacinth(x,y+r.uniform(-jit,jit),s*r.uniform(.88,1.12),r,i%4==1,root)
        x+=step*s*r.uniform(.8,1.1);i+=1
    return o
def lotus(x,y,s,r,kind='up',stem=0):
    """บัวหลวง (y = ผิวน้ำ) kind: up=ใบชูพ้นน้ำ pad=ใบลอยน้ำ flower=ดอกบาน bud=ดอกตูม pod=ฝักบัว  stem=ก้านใต้น้ำยาวเท่าไร"""
    o=f'<g transform="translate({x:.0f},{y:.0f}) scale({s:.2f})">';g='#2f6f34';c=r.choice(('#4fae5c','#3f9c52','#63bb62'));d=r.uniform(-26,26)
    if stem: q=r.uniform(-34,34);L=stem/s;o+=f'<path d="M0 0 Q{q:.0f} {L*.5:.0f} {q*.3:.0f} {L:.0f}" fill="none" stroke="{K}" stroke-width="19" stroke-linecap="round"/><path d="M0 0 Q{q:.0f} {L*.5:.0f} {q*.3:.0f} {L:.0f}" fill="none" stroke="#5f9a4c" stroke-width="11" stroke-linecap="round"/><path d="M0 0 Q{q:.0f} {L*.5:.0f} {q*.3:.0f} {L:.0f}" fill="none" stroke="#2f5f34" stroke-width="5" stroke-dasharray="2 15"/>'
    if kind=='pad':
        w=r.uniform(92,118);o+=f'<ellipse cx="4" cy="12" rx="{w}" ry="{w*.26:.0f}" fill="#0f3a3a" opacity=".30"/><ellipse rx="{w:.0f}" ry="{w*.27:.0f}" fill="{c}" stroke="{g}" stroke-width="6"/><ellipse cx="0" cy="-3" rx="{w*.82:.0f}" ry="{w*.19:.0f}" fill="#8fd67c" opacity=".55"/>'+''.join(f'<path d="M0 -2 L{w*.86*math.cos(a):.0f} {w*.22*math.sin(a):.0f}" stroke="#c9f2b0" stroke-width="4" opacity=".85"/>' for a in [i*TAU/9+.2 for i in range(9)])+f'<ellipse cx="{w*.36:.0f}" cy="{-w*.08:.0f}" rx="9" ry="5" fill="#fff" opacity=".9"/>'
        return o+'</g>'
    h=r.uniform(120,205) if kind=='up' else r.uniform(190,250);o+=f'<path d="M0 6 Q{d*.2:.0f} {-h*.5:.0f} {d:.0f} {-h:.0f}" fill="none" stroke="{g}" stroke-width="17" stroke-linecap="round"/><path d="M0 6 Q{d*.2:.0f} {-h*.5:.0f} {d:.0f} {-h:.0f}" fill="none" stroke="#7fc05e" stroke-width="9" stroke-linecap="round"/><g transform="translate({d:.0f},{-h:.0f}) rotate({d*.5:.0f})">'
    if kind=='up':                                                             # ใบเป็นจานบาน ขอบหยักพลิ้ว เห็นเส้นใบ
        w=r.uniform(96,124);v=w*r.uniform(.40,.50);P=[(w*(1+.05*math.sin(6*a+d))*math.cos(a),v*(1+.09*math.sin(5*a+d))*math.sin(a)-v*.30) for a in [i*TAU/40 for i in range(40)]]
        o+=f'<path d="M{-w*.72:.0f} {v*.2:.0f} Q0 {v*1.35:.0f} {w*.72:.0f} {v*.2:.0f}Z" fill="#2f7d46" stroke="{g}" stroke-width="6"/><path d="M'+' L'.join(f'{a:.0f} {b:.0f}' for a,b in P)+f'Z" fill="{c}" stroke="{g}" stroke-width="7" stroke-linejoin="round"/><ellipse cx="0" cy="{-v*.20:.0f}" rx="{w*.66:.0f}" ry="{v*.60:.0f}" fill="#2f8a4c" opacity=".32"/>'+''.join(f'<path d="M0 {-v*.14:.0f} L{w*.88*math.cos(a):.0f} {v*.86*math.sin(a)-v*.30:.0f}" stroke="#c4efab" stroke-width="4.5" stroke-linecap="round" opacity=".85"/>' for a in [i*TAU/12+.15 for i in range(12)])+f'<ellipse cx="0" cy="{-v*.14:.0f}" rx="11" ry="7" fill="#dff7c4"/><ellipse cx="{w*.40:.0f}" cy="{-v*.42:.0f}" rx="12" ry="7" fill="#fff" opacity=".92"/><path d="M{-w*.78:.0f} {-v*.62:.0f} Q{-w*.4:.0f} {-v*1.08:.0f} {w*.1:.0f} {-v*1.10:.0f}" fill="none" stroke="#c9f7b0" stroke-width="7" stroke-linecap="round" opacity=".8"/>'
    elif kind=='flower':
        pt=lambda a,L,z,f:f'<path transform="rotate({a})" d="M0 14 Q{-z} {-L*.45:.0f} 0 {-L} Q{z} {-L*.45:.0f} 0 14Z" fill="{f}" stroke="#b0447a" stroke-width="5" stroke-linejoin="round"/>'
        o+=''.join(pt(a,86,34,'#f08cb8') for a in(-78,78,-56,56,-30,30,0))+'<ellipse cx="0" cy="-26" rx="26" ry="20" fill="#ffd84a" stroke="#b8862a" stroke-width="5"/>'+''.join(pt(a,66,30,'#ffb9d6') for a in(-92,92,-64,64,-34,34))+pt(0,54,30,'#ffd3e5')
    elif kind=='bud': o+='<path d="M0 12 Q-44 -20 -22 -64 Q-10 -88 0 -100 Q10 -88 22 -64 Q44 -20 0 12Z" fill="#f59ac2" stroke="#b0447a" stroke-width="6" stroke-linejoin="round"/><path d="M0 10 Q-16 -40 0 -92 Q16 -40 0 10" fill="#ffc6de" stroke="#b0447a" stroke-width="4"/>'
    else: o+=f'<path d="M-14 8 Q-20 -18 -44 -36 L44 -36 Q20 -18 14 8Z" fill="#7fae4a" stroke="{g}" stroke-width="6" stroke-linejoin="round"/><ellipse cx="0" cy="-37" rx="45" ry="16" fill="#b5d46a" stroke="{g}" stroke-width="6"/>'+''.join(f'<ellipse cx="{a}" cy="{b}" rx="6" ry="4" fill="#4d6b2a"/>' for a,b in((-24,-39),(0,-44),(24,-39),(-11,-32),(12,-32)))
    return o+'</g></g>'
def lotusbed(W,y,s,seed,step=104,gap=None,jit=12,stem=0,pads=1):
    """แถวกอบัว ใบลอยก่อน แล้วใบชูสลับดอก gap=(x0,x1) ช่องว่างกลางกอ"""
    r=random.Random(seed);A='';B='';x=-40;i=seed
    while x<W+70:
        if not(gap and gap[0]<x<gap[1]):
            z=s*r.uniform(.86,1.14);yy=y+r.uniform(-jit,jit)
            if pads: A+=lotus(x+r.uniform(-20,40),yy+16*s,z*.86,r,'pad')
            B+=lotus(x,yy,z,r,('up','flower','up','up','bud','up','pod')[i%7],stem);i+=1
        elif pads and r.random()<.35: A+=lotus(x,y+20*s,s*.62,r,'pad')
        x+=step*s*r.uniform(.8,1.15)
    return A+B
def pier(x,w,y0,y1,seed=1,wl=None,dim=0):
    """เสาตอม่อคอนกรีต (x=กลาง) wl=ระดับน้ำ ใต้เส้นนี้มีตะไคร่กับเพรียงเกาะ dim=อยู่ไกล"""
    r=random.Random(seed);l=x-w/2;sw=max(5,w*.035);h=y1-y0;a,b,c=('#a9b3ae','#c3ccc6','#7f8c88') if not dim else ('#6f958f','#7fa69d','#557c78')
    o=f'<rect x="{l:.0f}" y="{y0:.0f}" width="{w:.0f}" height="{h:.0f}" fill="{a}"/><rect x="{l+w*.10:.0f}" y="{y0:.0f}" width="{w*.20:.0f}" height="{h:.0f}" fill="{b}"/><rect x="{l+w*.72:.0f}" y="{y0:.0f}" width="{w*.28:.0f}" height="{h:.0f}" fill="{c}"/>'
    for i in range(1,int(h/(w*.95))+1): o+=f'<path d="M{l:.0f} {y0+i*w*.95:.0f} h{w:.0f}" stroke="{c}" stroke-width="{sw*.7:.0f}"/>'
    if wl is not None and wl<y1:
        o+=f'<rect x="{l:.0f}" y="{max(y0,wl-w*.16):.0f}" width="{w:.0f}" height="{w*.16:.0f}" fill="#5f6b52" opacity=".55"/><rect x="{l:.0f}" y="{wl:.0f}" width="{w:.0f}" height="{y1-wl:.0f}" fill="#2f6d5c" opacity="{.30 if not dim else .45}"/>'
        for i in range(int((y1-wl)/(w*.16))):
            X=l+r.choice((r.uniform(.14,.28),r.uniform(.70,.86),r.uniform(.14,.86)))*w;Y=wl+(i+.4)*w*.16;q=w*r.uniform(.05,.12);o+=f'<ellipse cx="{X:.0f}" cy="{Y:.0f}" rx="{q:.0f}" ry="{q*.6:.0f}" fill="{r.choice(("#4f8f4a","#3f7a48","#6aa653"))}" opacity="{.9 if not dim else .4}"/>'
            if not dim and i%2==0: X=l+r.uniform(.08,.9)*w;L=w*r.uniform(.16,.34);o+=f'<path d="M{X:.0f} {Y:.0f} q{w*.05:.0f} {L*.5:.0f} {-w*.02:.0f} {L:.0f}" fill="none" stroke="#3f7f3f" stroke-width="{w*.035:.0f}" stroke-linecap="round"/>'
        if not dim:
            for _ in range(16): X=l+r.uniform(.05,.95)*w;Y=wl+r.uniform(.02,.5)*w;o+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{w*.022:.0f}" fill="#e6e0c8" stroke="{K}" stroke-width="2"/>'
    return o+f'<path d="M{l:.0f} {y0:.0f} V{y1:.0f} M{l+w:.0f} {y0:.0f} V{y1:.0f}" stroke="{K}" stroke-width="{sw if not dim else sw*.6:.0f}" opacity="{1 if not dim else .5}"/>'
def deck(W,y,h,dim=0):
    """ตัวสะพาน: ราวกันตก พื้นถนน คานใต้สะพาน (y=ขอบล่าง)"""
    n=int(W/110)+2;return ''.join(f'<path d="M{i*110-20} {y-h:.0f} v{-h*.62:.0f}" stroke="{K}" stroke-width="15"/><path d="M{i*110-20} {y-h:.0f} v{-h*.62:.0f}" stroke="#dfe5e0" stroke-width="7"/>' for i in range(n))+''.join(f'<path d="M-20 {y-h*q:.0f} H{W+20}" stroke="{K}" stroke-width="15"/><path d="M-20 {y-h*q:.0f} H{W+20}" stroke="#eef2ee" stroke-width="7"/>' for q in(1.62,1.30))+f'<rect x="-20" y="{y-h:.0f}" width="{W+40}" height="{h:.0f}" fill="#b9c3bd" stroke="{K}" stroke-width="8"/><rect x="-20" y="{y-h*.42:.0f}" width="{W+40}" height="{h*.42:.0f}" fill="#8b9893"/><path d="M-20 {y-h*.42:.0f} H{W+20}" stroke="#6c7975" stroke-width="6"/>'
def shore(p,W,hy):
    """ท้องฟ้ากับฝั่งตรงข้าม เส้นน้ำอยู่ที่ hy"""
    r=random.Random(11)
    if p=='lake': return F1.bank(W,hy)
    if p=='pond':
        o=''.join(f'<ellipse cx="{x}" cy="{hy-66}" rx="{r.randint(80,120)}" ry="{r.randint(60,100)}" fill="{r.choice(("#7cc08a","#5aa870"))}"/>' for x in range(-40,W+80,96))
        o+=f'<path d="M-20 {hy-58} H{W+20} V{hy} H-20Z" fill="#c9a36a"/><path d="M-20 {hy-58} H{W+20}" stroke="#8a6638" stroke-width="7"/><path d="M-20 {hy-52} H{W+20}" stroke="#7fbf5a" stroke-width="12"/>'
        for i,x in enumerate(np.linspace(W*.10,W*.92,6 if W>1200 else 3)): o+=umbrella(x,hy-44,.92 if W>1200 else 1.12,('#ff8a3c','#3fa0e8','#ffd23a','#e8586a','#59b86a','#9a6ae0')[i%6])
        x0=W*.60;return o+f'<path d="M{x0:.0f} {hy-34} h{W*.2:.0f} v14 h{-W*.2:.0f}Z" fill="#b57d45" stroke="{K}" stroke-width="5"/>'+''.join(f'<path d="M{x0+W*.2*q:.0f} {hy-22} v30" stroke="#6b4424" stroke-width="11"/>' for q in(.06,.5,.94))
    if p=='rain':
        o=''
        for c,h,st in(('#5f7f76',150,88),('#3f655a',100,74)):
            x=-40
            while x<W+80: o+=f'<ellipse cx="{x:.0f}" cy="{hy}" rx="{r.uniform(70,110):.0f}" ry="{h*r.uniform(.7,1.1):.0f}" fill="{c}"/>';x+=st*r.uniform(.6,1.1)
        x=W*.76;o+=f'<g transform="translate({x:.0f},{hy-20}) scale({1.1 if W>1200 else 1.25})"><path d="M-110 -110 H110 V0 H-110Z" fill="#a9825a" stroke="{K}" stroke-width="7"/><path d="M-140 -104 L0 -196 L140 -104Z" fill="#7b4a3a" stroke="{K}" stroke-width="7" stroke-linejoin="round"/><rect x="-26" y="-74" width="52" height="74" fill="#ffd98a" stroke="{K}" stroke-width="6"/><path d="M-90 0 v46 M-30 0 v46 M30 0 v46 M90 0 v46" stroke="#5c4028" stroke-width="12"/></g>'
        return o+f'<path d="M-20 {hy-14} H{W+20} V{hy} H-20Z" fill="#5a7a44"/>'
    if p=='river':                                                             # กอไผ่ หาดทราย
        o=''.join(f'<ellipse cx="{x}" cy="{hy-40}" rx="{r.randint(80,130)}" ry="{r.randint(60,110)}" fill="{r.choice(("#8abf78","#6aa566"))}"/>' for x in range(-40,W+80,92))
        for q in(.14,.5,.9):
            x=W*q
            for i in range(9): a=(i-4)*.13;h=r.uniform(190,270);o+=f'<path d="M{x+i*9-36:.0f} {hy-20} Q{x+(i-4)*22:.0f} {hy-h*.6:.0f} {x+math.sin(a)*h*1.05:.0f} {hy-h*math.cos(a):.0f}" fill="none" stroke="#4d8a3f" stroke-width="9"/>'+''.join(f'<ellipse cx="{x+math.sin(a)*h*u*1.05+z:.0f}" cy="{hy-h*math.cos(a)*u:.0f}" rx="30" ry="9" transform="rotate({z} {x+math.sin(a)*h*u:.0f} {hy-h*math.cos(a)*u:.0f})" fill="#6cb04c"/>' for u,z in((.7,-24),(.85,20),(1.,-14)))
        return o+f'<path d="M-20 {hy} Q{W*.2:.0f} {hy-46} {W*.48:.0f} {hy-20} T{W+20} {hy-26} V{hy+4} H-20Z" fill="#e6cf96"/><path d="M-20 {hy-2} H{W+20}" stroke="#c7a968" stroke-width="7"/>'
    if p=='bridge':                                                            # แม่น้ำใต้สะพานคอนกรีต
        o=''
        for c,h,st in(('#8fc4a0',130,100),('#5a9c6a',84,84)):
            x=-60
            while x<W+100: o+=f'<ellipse cx="{x:.0f}" cy="{hy-18}" rx="{r.uniform(80,130):.0f}" ry="{h*r.uniform(.7,1.05):.0f}" fill="{c}"/>';x+=st*r.uniform(.7,1.1)
        o+=f'<path d="M-20 {hy-16} H{W+20} V{hy+4} H-20Z" fill="#c9b98a"/>';y=hy-(150 if W>1200 else 230);u=96 if W>1200 else 104
        for q in((.10,.37,.64,.91) if W>1200 else (.13,.50,.87)): x=W*q;o+=pier(x,u,y,hy+6,int(q*100),hy-8)+f'<path d="M{x-u*.95:.0f} {y} H{x+u*.95:.0f} L{x+u*.5:.0f} {y+62} H{x-u*.5:.0f}Z" fill="#aab5af" stroke="{K}" stroke-width="7" stroke-linejoin="round"/>'
        return o+deck(W,y,70 if W>1200 else 84)
    if p=='hya':                                                               # คลองที่ผักตบชวาคลุม
        o=''
        for c,h,st in(('#6fb57a',210,96),('#3f8a58',140,84)):
            x=-60
            while x<W+100: o+=f'<ellipse cx="{x:.0f}" cy="{hy-30}" rx="{r.uniform(80,130):.0f}" ry="{h*r.uniform(.7,1.05):.0f}" fill="{c}"/>';x+=st*r.uniform(.7,1.1)
        return o+f'<path d="M-20 {hy-26} H{W+20} V{hy} H-20Z" fill="#7da452"/>'+hyamat(W,hy-2,.5,5)
    if p=='lotus':                                                             # บึงบัว แนวต้นไม้ไกลๆ
        o=''
        for c,h,st in(('#8ccf9a',150,110),('#54a06a',96,92)):
            x=-60
            while x<W+100: o+=f'<ellipse cx="{x:.0f}" cy="{hy-26}" rx="{r.uniform(80,140):.0f}" ry="{h*r.uniform(.7,1.05):.0f}" fill="{c}"/>';x+=st*r.uniform(.7,1.1)
        return o+f'<path d="M-20 {hy-24} H{W+20} V{hy} H-20Z" fill="#7dae52"/>'+lotusbed(W,hy-2,.36,5,92,None,4)
    if p=='canal':                                                             # ต้นไม้ครึ้ม สะพานไม้ ผักตบ
        o=''
        for c,h,st in(('#6fb57a',210,96),('#3f8a58',140,84)):
            x=-60
            while x<W+100: o+=f'<ellipse cx="{x:.0f}" cy="{hy-30}" rx="{r.uniform(80,130):.0f}" ry="{h*r.uniform(.7,1.05):.0f}" fill="{c}"/>';x+=st*r.uniform(.7,1.1)
        x=W*.5;L=W*.34;o+=f'<path d="M{x-L:.0f} {hy-74} Q{x:.0f} {hy-150} {x+L:.0f} {hy-74}" fill="none" stroke="{K}" stroke-width="26"/><path d="M{x-L:.0f} {hy-74} Q{x:.0f} {hy-150} {x+L:.0f} {hy-74}" fill="none" stroke="#b57d45" stroke-width="15"/>'+''.join(f'<path d="M{x+L*q:.0f} {hy-112+38*q*q:.0f} v-54 M{x+L*q:.0f} {hy-112+38*q*q:.0f} V{hy+6}" stroke="#7d5228" stroke-width="11"/>' for q in(-.8,-.4,0,.4,.8))+f'<path d="M{x-L*.8:.0f} {hy-138} Q{x:.0f} {hy-204} {x+L*.8:.0f} {hy-138}" fill="none" stroke="#7d5228" stroke-width="9"/>'
        o+=f'<path d="M-20 {hy-26} H{W+20} V{hy} H-20Z" fill="#7da452"/>'
        for q in(.05,.13,.9,.97):
            for i in range(4): o+=f'<ellipse cx="{W*q+i*30-40:.0f}" cy="{hy-10-r.randint(0,18)}" rx="26" ry="15" fill="#5fbf4e" stroke="#2f6f34" stroke-width="4"/>'
        return o
    if p=='res':                                                               # เนินเขาเตี้ย ตอไม้ยืนต้นตายกลางน้ำ
        o=f'<path d="M-20 {hy} V{hy-90} Q{W*.16:.0f} {hy-190} {W*.34:.0f} {hy-96} T{W*.7:.0f} {hy-120} T{W+20} {hy-100} V{hy}Z" fill="#8fbcae"/><path d="M-20 {hy} V{hy-44} Q{W*.24:.0f} {hy-110} {W*.46:.0f} {hy-46} T{W+20} {hy-58} V{hy}Z" fill="#569a72"/>'
        for q,h in((.16,210),(.27,130),(.74,240),(.88,150)):
            x=W*q;b=f'M{x:.0f} {hy+10} Q{x-8:.0f} {hy-h*.5:.0f} {x+6:.0f} {hy-h} M{x-2:.0f} {hy-h*.45:.0f} l-46 -52 M{x:.0f} {hy-h*.62:.0f} l44 -50 l6 -34 M{x-30:.0f} {hy-h*.45-32:.0f} l-4 -32';o+=f'<path d="{b}" fill="none" stroke="{K}" stroke-width="24" stroke-linecap="round" stroke-linejoin="round"/><path d="{b}" fill="none" stroke="#9c8a74" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/>'
        return o
    if p=='dawn':
        o=f'<circle cx="{W*.66:.0f}" cy="{hy-70}" r="{230}" fill="#ffe3a0" opacity=".35"/><circle cx="{W*.66:.0f}" cy="{hy-70}" r="96" fill="#fff0b8"/>'
        for c,h,st in(('#8a6f8e',150,100),('#4c4a74',86,78)):
            x=-40
            while x<W+80: o+=f'<ellipse cx="{x:.0f}" cy="{hy}" rx="{r.uniform(80,120):.0f}" ry="{h*r.uniform(.5,1.05):.0f}" fill="{c}"/>';x+=st*r.uniform(.6,1.1)
        return o+''.join(f'<ellipse cx="{W*a:.0f}" cy="{hy-q}" rx="{W*.3:.0f}" ry="16" fill="#ffe9cf" opacity=".5"/>' for a,q in((.18,26),(.6,46),(.95,18)))
    o=f'<path d="M-20 {hy} L{W*.12:.0f} {hy-170} L{W*.26:.0f} {hy-80} L{W*.44:.0f} {hy-250} L{W*.62:.0f} {hy-90} L{W*.80:.0f} {hy-210} L{W+20} {hy-60} V{hy}Z" fill="#7fa9c4"/><path d="M-20 {hy} V{hy-70} L{W*.2:.0f} {hy-130} L{W*.38:.0f} {hy-50} L{W*.56:.0f} {hy-150} L{W*.78:.0f} {hy-60} L{W+20} {hy-140} V{hy}Z" fill="#4f8a78"/>'
    return o+f'<g transform="translate({W*.24:.0f},{hy-6})"><path d="M-150 0 H150 V-22 H-150Z" fill="#c98f55" stroke="{K}" stroke-width="6"/><path d="M-96 -22 V-96 H96 V-22" fill="#e8c890" stroke="{K}" stroke-width="6"/><path d="M-124 -92 L0 -146 L124 -92Z" fill="#c2543c" stroke="{K}" stroke-width="6" stroke-linejoin="round"/><path d="M-130 4 h260" stroke="#2f6fa8" stroke-width="16"/></g>'
def sky(p,W,H,hy): return S_(p,f'<rect width="{W}" height="{H}" fill="url(#psky)"/>'+('' if p in('rain','dawn') else F1.clouds(W,hy))+(''.join(f'<ellipse cx="{W*a:.0f}" cy="{hy*b:.0f}" rx="{W*.34:.0f}" ry="{hy*.12:.0f}" fill="#46575f" opacity=".55"/>' for a,b in((.1,.12),(.55,.05),(.95,.2),(.35,.28))) if p=='rain' else ''),W,H)
def pier_near(W,H,hy):
    o=f'<path d="M-20 {hy} H{W+20} V{hy+58} Q{W/2:.0f} {hy+84} -20 {hy+54}Z" fill="#143c42" opacity=".34"/>'
    for q in((.10,.37,.64,.91) if W>1200 else (.13,.50,.87)): x=W*q;o+=f'<path d="M{x-46:.0f} {hy+4} h92 l-8 150 h-76Z" fill="#143c42" opacity=".30"/><ellipse cx="{x:.0f}" cy="{hy+8}" rx="66" ry="11" fill="none" stroke="#eafff6" stroke-width="6" opacity=".8"/>'
    return o
def bg(p,W,H,hy):
    r=random.Random(7);c={'rain':'#e9dfc0','dawn':'#ffe2b8'}.get(p,'#d8fff6')
    a=sky(p,W,H,hy);b=S_(p,shore(p,W,hy)+f'<rect y="{hy}" width="{W}" height="{H-hy}" fill="url(#pwat)"/>'+(f'<path d="M{W*.58:.0f} {hy} L{W*.74:.0f} {hy} L{W*.86:.0f} {H} L{W*.46:.0f} {H}Z" fill="#ffd9a0" opacity=".28"/>' if p=='dawn' else '')+''.join(f'<path d="M{r.randint(0,W)} {r.randint(int(hy)+20,H)} h{r.randint(50,170)}" stroke="{c}" stroke-width="6" stroke-linecap="round" opacity=".3"/>' for _ in range(46))+(pier_near(W,H,hy) if p=='bridge' else '')+(hyamat(W,hy+54,.72,8)+hyamat(W,hy+128,.95,9,96)+hyamat(W,hy+226,1.2,10,100,0,(W*.52,W*.80)) if p=='hya' else lotusbed(W,hy+62,.56,8,104,(W*.50,W*.70))+lotusbed(W,hy+156,.80,9,108,(W*.50,W*.84))+lotusbed(W,hy+300,1.08,10,112,(W*.40,W*.96)) if p=='lotus' else ''),W,H)
    return a,b
class Rain:
    def __init__(s,W,H,seed=1,n=130): r=random.Random(seed);s.W,s.H=W,H;s.p=[(r.random(),r.random(),r.uniform(.8,1.3)) for _ in range(n)]
    def draw(s,F,t,top=0,bot=None):
        b=bot or s.H;c=F.copy()
        for x,y,v in s.p:
            q=(y+t*1.9*v)%1;Y=top+q*(b-top);X=(x*s.W*1.1-q*70)%s.W;cv2.line(c,(int(X),int(Y)),(int(X-9*v),int(min(b,Y+46*v))),(236,226,214),3,cv2.LINE_AA)
        cv2.addWeighted(c,.55,F,.45,0,F)
        for i,(x,y,v) in enumerate(s.p[:26]):
            u=(t*1.3*v+y)%1;Y=(b+8) if bot else s.H*(.62+.36*((i*.37)%1));cv2.ellipse(F,(int(x*s.W),int(Y)),(int(6+34*u),int(2+7*u)),0,0,360,(230,240,236),2 if u<.7 else 1,cv2.LINE_AA)
def line(F,P,tight=False):
    q=np.round(np.array(P)*16).astype(np.int32);cv2.polylines(F,[q],False,(40,40,30),5,cv2.LINE_AA,4);cv2.polylines(F,[q],False,(160,255,235),2,cv2.LINE_AA,4)

# ---------- ใต้น้ำ ----------
def s_under(w,sc,dur):
    W,H=D(w);p=place(sc);act=sc.get('act','look');fk=sc.get('fish');fk=fk if fk in FISH else 'nil';bk=sc.get('bait');bk=bk if bk in BAIT else 'bread'
    if act=='gulp' and fk not in AIR: act='roam'
    if act=='chase' and bk in FLOAT: act='bite'
    wy=300 if w else 560;r=random.Random(5);fl=H-(110 if w else 230);art,hd,ks=FISH[fk];z=ks*(1.06 if w else 1.);fs=F1.Chado(z,art);hd*=z
    a=sky(p,W,H,wy);b=S_(p,shore(p,W,wy-26)+f'<rect y="{wy-26}" width="{W}" height="34" fill="{WAT[p][0]}"/><rect y="{wy-26}" width="{W}" height="5" fill="#fff" opacity=".6"/>',W,H)
    deep=S_(p,f'<rect y="{wy}" width="{W}" height="{H-wy}" fill="url(#pwat)"/>',W,H);mat=S_(p,hyamat(W+200,wy+6,1.,12,100,(H-wy)*.24),W+200,H,-100) if p=='hya' else S_(p,lotusbed(W+200,wy+6,.98,12,104,(W*.30+100,W*.86+100),8,(fl-wy)*1.02),W+200,H,-100) if p=='lotus' else None;ray=None if p in('rain','hya') else S_(p,''.join(f'<path d="M{x:.0f} {wy} l{q} 0 l{q*.8+150:.0f} {(H-wy)*.86:.0f} l{-q*2.2:.0f} 0Z" fill="url(#ray)"/>' for x,q in((W*.02,60),(W*.24,110),(W*.5,70),(W*.72,120))),W+500,H,-250)
    mud={'rain':('#5a4c30','#40361f'),'pond':('#4f6140','#38482e'),'dam':('#6d7f86','#4a5a62'),'river':('#8a7a50','#5c5236'),'res':('#5f7268','#41524c')}.get(p,('#3c5a45','#2b4637'))
    bed=f'<path d="M-20 {fl+30} Q{W*.25:.0f} {fl-26} {W*.5:.0f} {fl+20} T{W+20} {fl} L{W+20} {H} L-20 {H}Z" fill="{mud[0]}"/><path d="M-20 {fl+70} Q{W*.3:.0f} {fl+30} {W*.6:.0f} {fl+76} T{W+20} {fl+50} L{W+20} {H} L-20 {H}Z" fill="{mud[1]}"/>'+''.join(f'<ellipse cx="{r.randint(0,W)}" cy="{fl+r.randint(50,90)}" rx="{r.randint(16,46)}" ry="{r.randint(10,22)}" fill="{mud[0]}" stroke="{K}" stroke-width="5"/>' for _ in range(7))
    log=f'<g transform="translate({W*(.30 if w else .36):.0f},{fl+6})"><path d="M-330 34 L250 -26 Q292 -26 288 14 Q286 44 254 44 L-320 92 Q-350 66 -330 34Z" fill="#7b5533" {ST} stroke-width="9"/><ellipse cx="266" cy="10" rx="24" ry="36" fill="#c79a66" {ST} stroke-width="7"/><path d="M-60 6 q-20 -60 -70 -84" {ST} stroke-width="38" fill="none"/><path d="M-60 10 q-20 -60 -70 -84" stroke="#7b5533" stroke-width="22" stroke-linecap="round" fill="none"/><path d="M-240 46 L150 8 M-180 66 L200 26" stroke="#4d3219" stroke-width="6" fill="none"/></g>' if act=='hide' else ''
    near=None
    if p=='bridge':                                                            # ตอม่อใต้น้ำ: เสาไกลจาง เสาใกล้ชัด ซุ่ม=ปลาโผล่หัวจากหลังเสา
        pw=300 if w else 290;px=W*((.17 if w else .15) if act=='hide' else (.90 if w else .93));fx=W*((.72 if w else .80) if act=='hide' else (.20 if w else .22))
        foot=lambda x,g:f'<path d="M{x-g*.72:.0f} {fl+70} L{x-g*.62:.0f} {fl-34} H{x+g*.62:.0f} L{x+g*.72:.0f} {fl+70}Z" fill="#8b9893" stroke="{K}" stroke-width="10" stroke-linejoin="round"/>'+''.join(f'<ellipse cx="{x+g*q:.0f}" cy="{fl+66+6*(i%2)}" rx="{44+9*(i%3)}" ry="{30+5*(i%2)}" fill="#6f7d78" stroke="{K}" stroke-width="7"/>' for i,q in enumerate((-.74,-.45,-.1,.25,.55,.82)))
        bed=pier(fx,pw*.52,wy-26,fl+40,3,wy,1)+bed;near=S_(p,pier(px,pw,-20,fl+10,5,wy)+foot(px,pw),W,H);log=''
    bed=S_(p,bed,W,H);log=S_(p,log,W,H) if log else None;wc=('#6f7a3c','#5a6630','#838a4c') if p=='rain' else ('#2f7d5a','#3c9464','#22664c')
    ws=[(x,S_(p,F1.reeds(200,700,h,r,7,wc),400,720),front) for x,h,front in((W*.05,430,0),(W*.95,400,0),(W*(.44 if w else .74),300,0))+(((W*(.16 if w else .12),520 if near is None else 300,1),(W*(.36 if w else .46),470,1)) [:1 if near is not None else 2] if act=='hide' else ())]
    bub=S_(p,'<circle cx="16" cy="16" r="11" fill="#eafff8" opacity=".5" stroke="#fff" stroke-width="3"/>',32,32);ring=S_(p,'<ellipse cx="200" cy="30" rx="180" ry="20" fill="none" stroke="#fff" stroke-width="6"/>',400,60)
    has=act in('look','nibble','bite','chase');fb,nose,bs=BAIT[bk];bs*=1.18;flo=bk in FLOAT;rn=Rain(W,H,3) if p=='rain' else None
    bt=S_(p,f'<g transform="translate(180,180) scale({bs})">{fb()}</g>',360,360) if has else None;bo=S_(p,f'<g transform="translate(60,140) scale(1.15)">{bobber()}</g>',120,240) if flo and has else None
    X0,Y0=W*(.62 if w else .60),wy+(H-wy)*(.46 if w else .42);sf=bk in SURF;Y0=wy-4 if sf else Y0;ds=F1.Drops(X0 if act!='chase' else W*.30+W*.52*.72,wy,1.,tb if act=='bite' else dur*.72,4,90) if sf and act in('bite','chase') else None;tip=(W+30,wy-(260 if w else 420));tb=dur*(.34 if act=='bite' else .5);low=fl-(70 if w else 90)
    dr=F1.Drops(W*.5,wy,.8,dur*.42,3,60) if act=='gulp' else None
    P0=random.Random(8);sch=[(P0.uniform(-.1,1.),P0.uniform(.16,.80),P0.uniform(.40,.62),P0.choice((-1,1)),P0.random()*6) for _ in range(5)]
    def mouth(hx,hy_,rot): a=math.radians(rot);return hx-hd*math.cos(a),hy_-hd*math.sin(a)
    def draw(F,t,talk):
        put(F,a);put(F,b)
        if rn: rn.draw(F,t,0,wy)
        put(F,deep);ray and put(F,ray,T(0,0,30*math.sin(t*.5)),.75+.25*math.sin(t*.9))
        for i,(x,s,fr) in enumerate(ws):
            if not fr: put(F,s,T(200,700,x-200,fl-680,0,1,1,-.09*math.sin(t*1.2+i*1.7)))
        put(F,bed);near is not None and act!='hide' and put(F,near);mat is not None and put(F,mat,T(W/2,wy,14*math.sin(t*.5),4*math.sin(t*1.1)))
        for i in range(9): u=(t*.16+i*.137)%1;put(F,bub,T(16,16,(W*(.08+.11*i))%W+14*math.sin(u*9+i),fl-u*(fl-wy-20),0,.5+.07*i),.8*min(1,(1-u)*6))
        bx,by,brot,dip,tight=X0,Y0+(3 if sf else 7)*math.sin(t*1.6),(4 if bk not in('baitfish','shrimp') else 9)*math.sin(t*(1.3 if bk not in('baitfish','shrimp') else 7)),0.,0
        if act=='roam':
            for x,y,s,d,q in sorted(sch,key=lambda e:e[2]): xx=((x+d*t*.055*(1.4-s)*2+.35)%1.7-.35)*W;fs.draw(F,xx,wy+(fl-wy)*y+14*math.sin(t*1.2+q),3*math.sin(t+q),0,t*TAU*1.2+q,.7,d<0,1.,s*(1.25 if w else 1.2))
            fs.draw(F,W*.30+W*.40*ease(t/dur),wy+(fl-wy)*.5+12*math.sin(t*1.4),-3,0,t*TAU*1.4,.9)
        elif act=='hide':
            fs.draw(F,W*(.30 if w else .38 if near is None else .43)+(6 if near is None else 26)*math.sin(t*.8),low+(16 if near is None else -150 if w else -430)+5*math.sin(t*1.3),-3,0,t*TAU*.8,.35);log and put(F,log);near is not None and put(F,near)
            for i,(x,s,fr) in enumerate(ws):
                if fr: put(F,s,T(200,700,x-200,fl-640,0,1,1,-.07*math.sin(t*1.1+i*1.3)))
        elif act=='gulp':
            q=dur*.42;sx,sy=W*.5,wy+26;u=ease((t-q+1.5)/1.5) if t<q else 1-ease((t-q-.25)/1.6);rot=-44*(u if t<q else 0)+(26*math.sin(math.pi*min(1,max(0,(t-q-.25)/1.6))) if t>q+.25 else -44*(1-ease((t-q)/.25)) if t>q else 0)
            hx,hy_=W*.40+(sx-W*.40)*u+(t>q)*W*.12*(1-u),low-120+(sy-low+120)*u;cx,cy=mouth(hx,hy_,rot);fs.draw(F,cx,cy,rot,1 if abs(t-q)<.42 else 0,t*TAU*1.7,.9)
            if t>q:
                for j in(0,.3):
                    v=(t-q-j)/1.4
                    if 0<v<1: put(F,ring,T(200,30,sx-200,wy-22,0,.4+1.8*v,.5+.9*v),.8*(1-v))
                for j in range(6): v=(t-q-.35-j*.12)/1.5; 0<v<1 and put(F,bub,T(16,16,hx+20*math.sin(j*2+t*4),hy_-v*(hy_-wy),0,.6+.12*j),1-v)
        else:
            far=(W*.10,Y0+(120 if w else 220)+(240 if sf else 0));op=0;wg=.7;hx,hy_,rot=far[0],far[1],-6
            tx,ty=bx-(20 if flo else nose*bs+10),by+(16*bs if flo else 0)+(54 if sf else 0)
            if act=='look':
                u=ease(t/(dur*.38));bk_=ease((t-dur*.62)/(dur*.3));hx=far[0]+(tx-120-far[0])*u-(W*.24)*bk_+8*math.sin(t*2);hy_=far[1]+(ty-far[1])*u+40*bk_;rot=-8+4*math.sin(t*1.7)*u
            elif act=='nibble':
                u=ease(t/(dur*.28));c=(t-dur*.28)%1.5;n=math.sin(math.pi*min(1,c/.42)) if t>dur*.28 else 0;hx=far[0]+(tx-70-far[0])*u+66*n;hy_=far[1]+(ty-far[1])*u;op=1 if n>.55 else 0;dip=16*n;brot+=10*n;bx+=12*n;wg=.6
            elif act=='chase':
                s=t/dur;bx=W*.30+W*.52*s;by=Y0+(4 if sf else 18)*math.sin(t*3.2);brot=-7*math.sin(t*9) if bk!='softworm' else 9*math.sin(t*3.2);tx,ty=bx-max(nose,96)*bs*.9,by;g=1-ease((t-dur*.12)/(dur*.60));hx=tx-W*.42*g-14;hy_=ty+(330 if sf else 70)*g-(50 if sf else 0)*(1-g);rot=-4-(34*g*(1-g)*4*.6+12 if sf else 0);wg=1.5;tight=1;op=1 if g<.30 else 0
                if g<=.02: v=t-dur*.72;by+=22*math.sin(t*24)*math.exp(-v*1.4)+(90*ease(v/.5) if sf else 0);hy_=by;op=0;hx=bx-10;bx=hx
            else:
                if t<tb: u=ease(t/tb)**1.4;hx=far[0]+(tx+8-far[0])*u;hy_=far[1]+(ty-far[1])*u;op=1 if u>.72 else 0;wg=1.
                else:
                    v=t-tb;d=ease(v/.9);ys=dur*.70-tb;hx=tx+30-(W*.10)*d;hy_=ty+(110 if w else 170)*d;rot=16*d;dip=230*d;wg=1.3;tight=1 if v>.5 else 0
                    if v>ys: s=ease((v-ys)/.25);q=10*math.sin(t*25)*math.exp(-(v-ys)*1.1);hx+=60*s+q;hy_-=120*s;rot-=46*s;dip-=60*s;wg=2.6
                    bx,by=hx-6,hy_;brot=rot
            cx,cy=mouth(hx,hy_,rot);inm=act=='bite' and t>tb+.12 or act=='chase' and t>dur*.73
            fs.draw(F,cx,cy,rot,op,t*TAU*(1.2+wg*.7),.3+.5*wg);inm or put(F,bt,T(180,180,bx-180,by-180,brot))
            if flo:
                fx,fy=X0+(bx-X0)*.5*(act=='bite'),wy-6+dip+4*math.sin(t*2.3);top=(fx,fy+64);line(F,[top,((top[0]+bx)/2+6*math.sin(t*1.4),(top[1]+by)/2),(bx,by-(0 if inm else 72*bs))]);L=[(fx,fy-70)]+[(fx+(tip[0]-fx)*q,fy-70+(tip[1]-fy+70)*q+(0 if tight else 120)*4*q*(1-q)*.4) for q in(.2,.4,.6,.8,1.)];line(F,L);put(F,bo,T(60,140,fx-60,fy-140,(14*math.sin(t*3) if dip<8 else 0)*.4+(-18 if tight else 0)))
            else:
                q=math.radians(brot);ty0=-60*bs if bk=='kradi' else 0;nx,ny=(bx,by) if inm else (bx+nose*bs*math.cos(q)-ty0*math.sin(q),by+nose*bs*math.sin(q)+ty0*math.cos(q));line(F,[(nx+(tip[0]-nx)*u,ny+(tip[1]-ny)*u+(60 if not tight else 14)*4*u*(1-u)) for u in np.linspace(0,1,12)])
        Q=[(x,wy+5*math.sin(x*.017+t*2.1)+3*math.sin(x*.041-t*3)) for x in range(0,W+25,24)];M.poly(F,Q+[(x,y+13) for x,y in Q[::-1]],(214,232,238) if p=='rain' else (247,250,226),.8)
        dr and dr.draw(F,t);ds and ds.draw(F,t)
    return F1.withcard(draw,sc,W,H,w)

# ---------- เหยื่อบนโต๊ะ ----------
NAME={'frog':'กบยาง','bread':'ขนมปัง','earthworm':'ไส้เดือน','softworm':'หนอนยาง','plug':'ปลั๊กใหญ่','minnow':'มินนาว','kradi':'กระดี่','shad':'ปลายาง','takhong':'ตะโขง','jump':'กบกระโดด','spoon':'สปูน','popper':'ป๊อปเปอร์','spinner':'สปินเนอร์เบท','baitfish':'ลูกปลาเป็น','shrimp':'กุ้งฝอย'}
def s_bait(w,sc,dur):
    W,H=D(w);p=place(sc);bk=sc.get('bait');cx,cy=(W*.52,560) if w else (W*.5,930);r=random.Random(3);y0=cy+(110 if w else 150);r2=random.Random(4)
    o=f'<rect width="{W}" height="{H}" fill="url(#psky)"/>{shore(p,W,int(y0-190))}<rect y="{y0-190:.0f}" width="{W}" height="240" fill="url(#pwat)"/><rect y="{y0:.0f}" width="{W}" height="{H}" fill="url(#wood)"/><rect y="{y0:.0f}" width="{W}" height="14" fill="#e6b278"/>'+''.join(f'<path d="M0 {y} Q{W*.4:.0f} {y+r.randint(-14,14)} {W} {y+r.randint(-10,10)}" stroke="#7a4a22" stroke-width="5" opacity=".5" fill="none"/>' for y in range(int(y0+60),H,78))
    b=S_(p,o,W,H);rn=Rain(W,H,5) if p=='rain' else None;spk=S_(p,'<path d="M40 0 Q44 36 80 40 Q44 44 40 80 Q36 44 0 40 Q36 36 40 0Z" fill="#fff6c2"/>',80,80)
    if bk not in BAIT:                                                         # กล่องรวมเหยื่อ
        bw,bh=(1560,560) if w else (900,860);x0,y1=cx-bw/2,cy-bh*.46 if w else 360;cols=5 if w else 2;cw,ch=bw/cols,bh/(10/cols)
        box=S_(p,f'<path d="M{x0+30:.0f} {y1+10:.0f} L{x0+80:.0f} {y1-150:.0f} H{x0+bw-80:.0f} L{x0+bw-30:.0f} {y1+10:.0f}Z" fill="#2f8f6a" {ST} stroke-width="11"/><rect x="{x0-20:.0f}" y="{y1-20:.0f}" width="{bw+40}" height="{bh+40}" rx="34" fill="#2f8f6a" {ST} stroke-width="12"/><rect x="{x0:.0f}" y="{y1:.0f}" width="{bw}" height="{bh}" rx="18" fill="#e9f2ec" stroke="{K}" stroke-width="7"/>'+''.join(f'<path d="M{x0+cw*i:.0f} {y1:.0f} v{bh}" stroke="{K}" stroke-width="6"/>' for i in range(1,cols))+''.join(f'<path d="M{x0:.0f} {y1+ch*i:.0f} h{bw}" stroke="{K}" stroke-width="6"/>' for i in range(1,round(bh/ch))),W,H)
        it=[(n,x0+cw*(i%cols+.5),y1+ch*(i//cols+.42),S_(p,f'<g transform="translate(320,320) scale({(.92 if w else .80)*{"frog":.84,"jump":.90,"plug":.86,"minnow":.84,"shad":.80}.get(n,1)})"><g transform="translate({ {"frog":44,"jump":22,"shad":18,"minnow":4,"plug":-18,"popper":24}.get(n,0)},{ {"kradi":-4,"plug":-24,"shad":2}.get(n,-8)})">{BAIT[n][0]()}</g></g>',640,640)) for i,n in enumerate(BOX)]
        lab=S_(p,''.join(f'<text x="{x:.0f}" y="{y1+ch*(i//cols+1)-18:.0f}" font-size="{42 if w else 40}" text-anchor="middle" font-family="Kanit" font-weight="700" fill="{K}">{NAME[n]}</text>' for i,(n,x,y,_) in enumerate(it)),W,H)
        def draw(F,t,talk):
            put(F,b);rn and rn.draw(F,t,0,int(y0));put(F,box);put(F,lab)
            for i,(n,x,y,s) in enumerate(it): u=min(1,max(0,(t-.12*i)/.4));put(F,s,T(320,320,x-320,y-320-18*math.sin(math.pi*u),6*math.sin(t*1.6+i),.5+.5*ease(u)),ease(u))
        return F1.withcard(draw,sc,W,H,w)
    k=(3.0 if w else 3.3)*(1.05 if bk in FLOAT else .76 if bk in('spinner','frog') else .80 if bk=='plug' else .88);sp=S_(p,f'<g transform="translate({700+{"spinner":60,"jump":50,"frog":110,"plug":-70}.get(bk,0)},{450+(50 if bk=="spinner" else 0)}) scale({k})">{BAIT[bk][0]()}</g>',1400,900);sh=S_(p,f'<ellipse cx="{cx:.0f}" cy="{y0+90:.0f}" rx="{150*k*.8:.0f}" ry="34" fill="#3a220e" opacity=".45"/>',W,H)
    st=[(cx+r2.uniform(-1,1)*W*.30,cy+r2.uniform(-1,1)*200-40,r2.random()*3) for _ in range(6)]
    def draw(F,t,talk):
        put(F,b);rn and rn.draw(F,t,0,int(y0));put(F,sh);u=ease(t/.45);put(F,sp,T(700,450,cx-700,cy-450-60*(1-u)-14*math.sin(t*1.8),(8 if bk not in FLOAT else 5)*math.sin(t*1.25),(.7+.3*u)*(1+.02*math.sin(t*2))),u)
        for x,y,q in st: v=(t*.6+q)%1;put(F,spk,T(40,40,x-40,y-40,90*v,math.sin(math.pi*v)),.9*math.sin(math.pi*v))
    return F1.withcard(draw,sc,W,H,w)

# ---------- เหวี่ยงเบ็ด มองจากข้างหลัง ----------
def back_man():
    """เจ๋งหันหลัง (0,0)=กลางหัว"""
    b=f'<path d="M-250 900 L-236 330 Q-220 236 -96 210 L96 210 Q220 236 236 330 L250 900Z" fill="#3b78c2" {ST} stroke-width="11"/><path d="M-182 900 L-178 262 Q-150 222 -92 212 L92 212 Q150 222 178 262 L182 900Z" fill="#3f5b3a" {ST} stroke-width="9"/><path d="M0 214 V900" stroke="#2c4229" stroke-width="7"/><rect x="-120" y="470" width="240" height="130" rx="14" fill="#56774d" {ST} stroke-width="8"/><path d="M-120 510 H120" stroke="#2c4229" stroke-width="7"/><path d="M-58 120 L-66 232 Q0 262 66 232 L58 120Z" fill="#d99c6c" {ST} stroke-width="9"/>'
    h=f'<path d="M-132 10 Q-140 70 -112 128 Q-60 176 0 176 Q60 176 112 128 Q140 70 132 10Z" fill="#2a2026" {ST} stroke-width="10"/><ellipse cx="-138" cy="40" rx="24" ry="36" fill="#d99c6c" {ST} stroke-width="8"/><ellipse cx="138" cy="40" rx="24" ry="36" fill="#d99c6c" {ST} stroke-width="8"/><path d="M-150 -22 Q-150 -196 0 -200 Q150 -196 150 -22Z" fill="#cdb98a" {ST} stroke-width="10"/><path d="M-152 -62 Q0 -26 152 -62 L150 -24 Q0 14 -150 -24Z" fill="#6b5a35"/><path d="M-150 -30 Q0 16 150 -30 Q236 -4 246 34 Q0 92 -246 34 Q-236 -4 -150 -30Z" fill="#dccb9f" {ST} stroke-width="10"/>'
    return b,h
def s_cast(w,sc,dur):
    W,H=D(w);p=place(sc);act=sc.get('act','cast');hy=430 if w else 760;a,b=bg(p,W,H,hy);k=.86 if w else 1.05;x,y=(W*.34,610) if w else (W*.40,1090);B,Hd=back_man()
    bd=S_(p,f'<g transform="translate({x:.0f},{y}) scale({k})">{B}</g>',W,H+300);hd=S_(p,f'<g transform="translate({x:.0f},{y}) scale({k})">{Hd}</g>',W,H+300);rn=Rain(W,H,7) if p=='rain' else None;rf=S_(p,F1.reeds(300,560,420,random.Random(2),11),600,600)
    sR,sL=(x+206*k,y+330*k),(x-206*k,y+330*k);tgt=(W*.66,hy+(120 if w else 170));bk=sc.get('bait');bk=bk if bk in BAIT else 'plug';flo=bk in FLOAT;bt=S_(p,f'<g transform="translate(100,100) scale(.5)">{BAIT[bk][0]()}</g>',200,200);bo=S_(p,f'<g transform="translate(40,80) scale(.62)">{bobber()}</g>',80,140);ring=S_(p,'<ellipse cx="200" cy="30" rx="180" ry="20" fill="none" stroke="#fff" stroke-width="6"/>',400,60)
    t1,t2,t3=dur*.24,dur*.24+.26,dur*.24+1.25;dr=F1.Drops(tgt[0],tgt[1],.42 if act=='cast' else .6,t3,5,50);LR=(560 if w else 720)*k
    def limb(F,P,c,wd):
        q=np.round(np.array(P)*16).astype(np.int32);cv2.polylines(F,[q],False,(28,19,16),int(wd+16*k),cv2.LINE_AA,4);cv2.polylines(F,[q],False,c,int(wd),cv2.LINE_AA,4)
    def draw(F,t,talk):
        put(F,a);put(F,b);rn and rn.draw(F,t);put(F,rf,T(300,560,W*.97-300,hy+(330 if w else 420)-560,0,1.2,1.2,-.03*math.sin(t*1.1+1)))
        bend=0.;lx=ly=None;fly=1.
        if act=='cast':
            if t<t1: u=ease(t/t1);an=-70+112*u;hx,hyy=x+(150+70*u)*k,y+(330-330*u)*k
            elif t<t2: u=((t-t1)/(t2-t1))**1.4;an=42-100*u;hx,hyy=x+(220-90*u)*k,y+(0+70*u)*k;bend=.30*math.sin(math.pi*u)
            else: u=ease((t-t2)/.6);an=-58+20*u;hx,hyy=x+(130+30*u)*k,y+(70+210*u)*k
        elif act=='wait': an=-40+1.2*math.sin(t*1.4);hx,hyy=x+160*k,y+290*k
        else: an=-34+7*math.sin(t*2.1);hx,hyy=x+150*k+10*math.sin(t*3),y+(210+18*math.sin(t*4))*k;bend=.55+.12*math.sin(t*7)
        # an: 0=ชี้ขึ้น บวก=เอนไปขวา/หลัง ลบ=ไปข้างหน้า (ย่อความยาวให้ดูพุ่งออกไป)
        q=math.radians(an+ (62 if act!='cast' or t>=t2 else 0)*0);sgn=1;vx,vy=math.sin(math.radians(an)),-math.cos(math.radians(an));L=LR*(1 if an>-10 else 1-.30*min(1,(-an-10)/60))
        if an<0: vx=-vx*.75
        n=math.hypot(vx,vy);vx/=n;vy/=n;tx_,ty_=(tgt[0]-hx,tgt[1]-hyy);m=math.hypot(tx_,ty_) or 1;R=[]
        for i in range(17):
            s=i/16;R.append((hx+vx*L*s+bend*(tx_/m)*L*.55*s*s,hyy+vy*L*s+bend*(.55 if act=='fight' else .1)*L*.55*s*s))
        tip=R[-1];bt_=(hx-vx*110*k,hyy-vy*110*k)
        if act=='cast':
            if t<t1+.10: lx,ly=tip[0]+14*math.sin(t*5),tip[1]+130*k
            elif t<t3: u=max(0,(t-t1-.10)/(t3-t1-.10));lx=tip[0]+(tgt[0]-tip[0])*u;ly=tip[1]+(tgt[1]-tip[1])*u-(300 if w else 460)*k*4*u*(1-u)*.55;fly=1-.62*u
            else: lx,ly=tgt;fly=0
        elif act=='wait': lx,ly=tgt[0],tgt[1]+4*math.sin(t*2);fly=0
        else: lx,ly=tgt[0]+W*.13*math.sin(t*1.5),tgt[1]+20*math.sin(t*2.2);fly=0
        slack=(0 if act=='fight' else 90 if t>t3 or act=='wait' else 40)*k;line(F,[(tip[0]+(lx-tip[0])*s,tip[1]+(ly-(50*k if flo and not fly else 0)-tip[1])*s+slack*4*s*(1-s)) for s in np.linspace(0,1,14)])
        if fly: put(F,bt,T(100,100,lx-100,ly-100,t*260 if t>t1+.1 and act=='cast' else 0,max(.25,fly)))
        elif flo and act!='fight': put(F,bo,T(40,80,lx-40,ly-92,5*math.sin(t*2)))
        if act=='fight':
            for j in(0,.33,.66): u=(t*1.6+j)%1;put(F,ring,T(200,30,lx-200,ly-30,0,.25+.75*u,.4+.8*u),.9*(1-u))
            c=(t%1.1);F1.Drops(lx,ly,.5,0,int(t/1.1)+2,40).draw(F,c)
        elif t>t3 or act=='wait':
            u=((t-t3)/1.8 if act=='cast' else t*.5)%1;put(F,ring,T(200,30,lx-200,ly-26,0,.2+.8*u,.3+.7*u),.8*(1-u))
        act=='cast' and dr.draw(F,t);sw=(3.2*math.sin(math.radians(an)*1.2) if act=='cast' else 1.5*math.sin(t*2.4)*(act=='fight'))+.4*math.sin(t*1.7);BM=T(x,y+900*k,0,0,sw)
        # คันเบ็ด รอก แขน
        c1=(60,48,38);Q=[bt_]+R
        for i in range(len(Q)-1): cv2.line(F,tuple(int(v) for v in Q[i]),tuple(int(v) for v in Q[i+1]),c1,max(5,int((17-13*i/16)*k)),cv2.LINE_AA)
        cv2.line(F,tuple(int(v) for v in bt_),tuple(int(v) for v in(hx+vx*46*k,hyy+vy*46*k)),(96,150,206),int(26*k),cv2.LINE_AA)
        put(F,bd,BM);cv2.circle(F,(int(hx+vx*84*k+20*k),int(hyy+vy*84*k+14*k)),int(27*k),(28,19,16),-1,cv2.LINE_AA);cv2.circle(F,(int(hx+vx*84*k+20*k),int(hyy+vy*84*k+14*k)),int(19*k),(214,206,196),-1,cv2.LINE_AA)
        def tr(p_): v=BM@np.array([p_[0],p_[1],1.]);return float(v[0]),float(v[1])
        for s0,dx,hh in((sL,-1,(hx-vx*70*k,hyy-vy*70*k)),(sR,1,(hx,hyy))):
            s1=tr(s0);md=((s1[0]+hh[0])/2+dx*64*k,(s1[1]+hh[1])/2+60*k);A=[(s1[0]*(1-u)**2+2*md[0]*u*(1-u)+hh[0]*u*u,s1[1]*(1-u)**2+2*md[1]*u*(1-u)+hh[1]*u*u) for u in np.linspace(0,1,12)]
            if dx<0 and act=='cast' and t<t2: continue
            limb(F,A[:8],(194,120,59),84*k);limb(F,A[7:],(108,156,217),50*k);cv2.circle(F,(int(hh[0]),int(hh[1])),int(38*k),(28,19,16),-1,cv2.LINE_AA);cv2.circle(F,(int(hh[0]),int(hh[1])),int(29*k),(108,156,217),-1,cv2.LINE_AA)
        put(F,hd,mul(BM,T(x,y+170*k,0,0,-sw*.5+.8*math.sin(t*1.3))))
    return F1.withcard(draw,sc,W,H,w)
def s_spin(w,sc,dur):
    """สปินเนอร์เบทบนโต๊ะ act: narrow=คีมบีบลวดให้แคบ  guard=ใส่ลวดกันติด แล้วก้านบัวไถผ่านเบ็ด"""
    W,H=D(w);p=place(sc);act=sc.get('act','narrow');hy=430 if w else 700;a,b=bg(p,W,H,hy);ty=640 if w else 1000;k=1.15 if w else 1.0
    tb=S_(p,f'<rect y="{ty}" width="{W}" height="{H-ty}" fill="#c98a52" stroke="{K}" stroke-width="8"/>'+''.join(f'<path d="M0 {y} Q{W*.4:.0f} {y+16} {W} {y-6}" fill="none" stroke="#a56a38" stroke-width="7" opacity=".55"/>' for y in range(ty+70,H,96)),W,H)
    X,Y=W*.5+300*k,(420 if w else 800);A1,A2=-150,-172                      # มุมลวดแขนบน กว้าง -> แคบ
    wire=lambda d:f'<path d="{d}" fill="none" stroke="{K}" stroke-width="27" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="#c9d3da" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    low=wire('M700 500 L330 590')+'<g fill="none" stroke-linecap="round"><path d="M330 596 Q190 640 60 612 Q-34 580 8 508 Q24 488 52 482" stroke="#1c1310" stroke-width="30"/><path d="M330 596 Q190 640 60 612 Q-34 580 8 508 Q24 488 52 482 l-8 30" stroke="#aeb9c2" stroke-width="16"/></g>'
    low+=''.join(f'<path d="M286 {590+i*5} Q{170-i*3} {560+i*21} {96+abs(i)*9} {596+i*27}" fill="none" stroke="{K}" stroke-width="21" stroke-linecap="round"/><path d="M286 {590+i*5} Q{170-i*3} {560+i*21} {96+abs(i)*9} {596+i*27}" fill="none" stroke="{c}" stroke-width="12" stroke-linecap="round"/>' for i,c in zip((-3,-2,-1,0,1,2,3),('#8be03a','#f4fbe8','#8be03a','#d6f55a','#8be03a','#f4fbe8','#8be03a')))
    low+=f'<path d="M392 575 Q376 516 316 530 Q262 548 262 598 Q268 650 322 646 Q376 636 392 575Z" fill="#fdfdf6" {ST} stroke-width="11"/><circle cx="336" cy="580" r="24" fill="#ffd84a" stroke="{K}" stroke-width="8"/><circle cx="340" cy="580" r="11" fill="{K}"/><path d="M290 548 q18 -10 34 -6" stroke="#fff" stroke-width="9" stroke-linecap="round" fill="none"/>'
    lo=S_(p,f'<g transform="scale({k})">{low}</g>',int(900*k),int(900*k));ring=S_(p,f'<g transform="translate(60,60)"><circle r="26" fill="none" stroke="{K}" stroke-width="27"/><circle r="26" fill="none" stroke="#c9d3da" stroke-width="15"/></g>',120,120)
    up=S_(p,f'<g transform="translate(560,120) scale({k})">{wire("M0 0 H-400")}<circle cx="-408" cy="0" r="15" fill="#c9d3da" stroke="{K}" stroke-width="7"/><circle cx="-250" cy="0" r="17" fill="#e8413a" stroke="{K}" stroke-width="7"/></g>',640,240)
    bl=S_(p,f'<g transform="translate(260,120) scale({k})"><path d="M0 0 Q-60 -66 -140 -50 Q-226 -22 -226 6 Q-216 46 -130 54 Q-54 58 0 0Z" fill="#f6c433" {ST} stroke-width="11"/><path d="M-50 -22 Q-110 -40 -170 -14" fill="none" stroke="#fff3b8" stroke-width="13" stroke-linecap="round"/></g>',300,240)
    pl=S_(p,f'<g transform="translate(120,330) scale({k})"><path d="M-14 -10 Q-90 -120 -70 -300" fill="none" stroke="{K}" stroke-width="50" stroke-linecap="round"/><path d="M-14 -10 Q-90 -120 -70 -300" fill="none" stroke="#2f6fd0" stroke-width="34" stroke-linecap="round"/><path d="M14 -10 Q90 -120 70 -300" fill="none" stroke="{K}" stroke-width="50" stroke-linecap="round"/><path d="M14 -10 Q90 -120 70 -300" fill="none" stroke="#2f6fd0" stroke-width="34" stroke-linecap="round"/><path d="M-30 -20 L-16 66 L0 74 L16 66 L30 -20Z" fill="#aeb9c2" {ST} stroke-width="10"/><path d="M0 0 V70" stroke="{K}" stroke-width="6"/><circle r="17" cy="-14" fill="#dfe7ec" stroke="{K}" stroke-width="7"/></g>',240,440)
    gd=S_(p,f'<g transform="scale({k})"><path d="M300 540 Q190 400 44 466" fill="none" stroke="{K}" stroke-width="21" stroke-linecap="round"/><path d="M300 540 Q190 400 44 466" fill="none" stroke="#ff8a2a" stroke-width="11" stroke-linecap="round"/></g>',int(900*k),int(900*k)) if act=='guard' else None
    r=random.Random(4);sm=S_(p,lotus(150,470,1.15,r,'up',560),300,1100) if act=='guard' else None
    tag=lambda t,c:(lambda z:S_(p,f'<rect x="{W/2-tw(t,z)/2-46:.0f}" y="{(70 if w else 330)}" width="{tw(t,z)+92:.0f}" height="{z*1.55:.0f}" rx="{z*.42:.0f}" fill="{c}" stroke="{K}" stroke-width="8"/><text x="{W/2}" y="{(70 if w else 330)+z*1.10:.0f}" font-size="{z:.0f}" text-anchor="middle" font-family="Kanit" font-weight="800" fill="#fff">{t}</text>',W,H))(min(78,78*(W*.8)/max(1,tw(t,78))))
    lb=tag('บีบลวดให้แคบลง','#0d5c63') if act=='narrow' else tag('ลวดกันติด บังปลายเบ็ด','#d96a10');ox,oy=X-700*k,Y-500*k
    def draw(F,t,talk):
        put(F,a);put(F,b);u=ease((t-dur*.22)/(dur*.40)) if act=='narrow' else 1.;jig=(2.2*math.sin(t*22) if act=='narrow' and 0<u<1 else 0);an=-(A1+(A2-A1)*u)-180+jig;an=-an                 # องศาแขนบนเทียบแนวนอน
        c=max(0,(t-dur*.42)/(dur*.45)) if act=='guard' else 0
        if sm is not None: xx=W*1.08-(W*1.35)*min(1.15,c);put(F,sm,T(150,470,xx-150,(260 if w else 560)-470,-10*math.sin(min(1,c)*math.pi)))
        put(F,tb)
        put(F,lo,T(0,0,ox,oy,.6*math.sin(t*1.5)))
        q=math.radians(-an);L=400*k;ex,ey=X-L*math.cos(q),Y+L*math.sin(q)
        put(F,up,T(560,120,X-560,Y-120,an));put(F,bl,T(260,120,ex-260,ey-120,-6+9*math.sin(t*3),1,.55+.45*abs(math.cos(t*(2.4 if act=='narrow' else 4)))));put(F,ring,T(60,60,X-60+18*k,Y-60))
        if gd is not None: v=ease((t-.5)/.4);v and put(F,gd,T(44*k,466*k,ox,oy,(1-v)*-26+(7*math.sin(t*18)*(.42<c<.62))),v)
        if act=='narrow': px,py=X-70*k*math.cos(q),Y+70*k*math.sin(q);v=ease(t/(dur*.2));put(F,pl,T(120,400,px-120,py-400-(1-v)*420,-14+an*.5),1. if u<1 else max(0,1-(t-dur*.62)/.4))
        v=ease((t-(dur*.5 if act=='narrow' else .8))/.3);v and put(F,lb,T(W/2,400,0,0,0,.8+.2*v),v)
    draw.push=.008;return F1.withcard(draw,sc,W,H,w)
SHOTS={'f_under':s_under,'f_bait':s_bait,'f_cast':s_cast,'f_spin':s_spin}
