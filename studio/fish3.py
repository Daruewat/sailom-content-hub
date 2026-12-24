"""กระดานความรู้ช่อง ปลากินยัง   f_info: head=หัวข้อ list=ไม่เกิน 3 ข้อ (ข้อละไม่เกิน 30 ตัวอักษร) fish หรือ bait=ภาพประกอบ src=ที่มา
และป้าย "ที่มา" เล็กๆ บนฉากอื่นที่พูดข้อเท็จจริง (ใส่ src ในฉาก)"""
import math
from html import escape
import fish as F1,fish2 as F2
from motion import put,T,ease,D
from cover import tw
K=F1.K
def fit(t,z,mx): return z*min(1,mx/max(1,tw(t,z)))
def txt(t,x,y,z,c=K,a='start',w=800): return f'<text x="{x:.0f}" y="{y:.0f}" font-size="{z:.0f}" text-anchor="{a}" font-family="Kanit" font-weight="{w}" fill="{c}">{escape(t)}</text>'
def s_info(w,sc,dur):
    W,H=D(w);bg=F1.lakebg(W,H,560 if w else 900,F1.PL(sc));L=[str(x)[:40] for x in sc.get('list') or []][:3];hd=str(sc.get('head') or '')[:34];src=str(sc.get('src') or '')[:46]
    bx,by,bw,bh=(230,70,1460,760) if w else (70,300,940,930);art=None;fi,bt=sc.get('fish'),sc.get('bait')
    if fi=='chado': art=F1.chado(0);al=800
    elif fi in F2.FISH: art=F2.FISH[fi][0](0);al=760
    elif bt in F2.BAIT: art=F2.BAIT[bt][0]();al=330
    ax,ay,aw=(bx+bw*.25,by+430,bw*.37) if w else (W/2,by+320,bw*.62);k=aw/al if art else 1
    hz=fit(hd,76,bw-120);o=f'<rect x="{bx+14}" y="{by+18}" width="{bw}" height="{bh}" rx="38" fill="#0b1720" opacity=".32"/><rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="38" fill="#a8703d" stroke="{K}" stroke-width="10"/><rect x="{bx+24}" y="{by+24}" width="{bw-48}" height="{bh-48}" rx="22" fill="#fffaf0" stroke="{K}" stroke-width="6"/>'
    o+=f'<path d="M{bx+24} {by+150} V{by+46} Q{bx+24} {by+24} {bx+46} {by+24} H{bx+bw-46} Q{bx+bw-24} {by+24} {bx+bw-24} {by+46} V{by+150}Z" fill="#0d5c63" stroke="{K}" stroke-width="6"/>'+txt(hd,W/2,by+87+hz*.36,hz,'#fff','middle',900)
    if src: o+=txt('ที่มา: '+src,W/2,by+bh-48,fit('ที่มา: '+src,36,bw-120),'#5a4a36','middle',600)
    board=F1.S_(o,W,H);sp=None
    if art:
        sp=F1.S_(f'<g transform="translate({ax+(20*k if al>700 else 0):.0f},{ay:.0f}) scale({k:.3f})">{art}</g>',W,H)
    tx=(bx+bw*.49 if art else bx+90) if w else bx+70;mw=bx+bw-60-tx-96;n=len(L);y0=(by+430-(n-1)*70) if w else (by+(560 if art else 400));gap=140 if w else 118 if art else 160;R=[]
    for i,x in enumerate(L):
        y=y0+i*gap;z=fit(x,62 if w else 58,mw);c=('#ff7a1a','#12a07f','#2f6fd0')[i]
        R.append((F1.S_(f'<circle cx="{tx+36:.0f}" cy="{y:.0f}" r="36" fill="{c}" stroke="{K}" stroke-width="6"/>'+txt(str(i+1),tx+36,y+17,46,'#fff','middle',900)+txt(x,tx+96,y+z*.34,z),W,H),tx+W*.15,y,.35+i*min(1.6,max(.35,(dur-1.2)/max(1,n)))))
    def draw(F,t,talk):
        bg(F,t);u=min(1,t/.35);put(F,board,T(W/2,H/2,0,(1-ease(u))*H*.5));
        if u<1: return
        if sp: put(F,sp,T(ax,ay,0,8*math.sin(t*2),2*math.sin(t*1.6)),ease((t-.35)/.25))
        for q,x,y,a in R:
            v=min(1,max(0,(t-a)/.3))
            if v: put(F,q,T(x,y,(1-ease(v))*50,0,0,.85+.15*ease(v)+.05*math.sin(math.pi*v)),ease(v*1.6))
    draw.push=.006;return draw
def withsrc(fn,sc,W,H,w):
    """ป้ายที่มาด้านบน ไม่ทับปลาและซับ"""
    t='ที่มา: '+str(sc['src'])[:46];z=fit(t,34,W*.7);b=tw(t,z)+54;y=52 if w else 196;sp=F1.S_(f'<rect x="{W/2-b/2:.0f}" y="{y-32}" width="{b:.0f}" height="64" rx="32" fill="#0b2a33" opacity=".86"/>'+txt(t,W/2,y+z*.35,z,'#fff','middle',600),W,H)
    def g(F,t_,talk): fn(F,t_,talk);put(F,sp,T(0,0,0,0),ease((t_-.4)/.3))
    g.__dict__.update(getattr(fn,'__dict__',{}));return g
SHOTS={'f_info':s_info}
