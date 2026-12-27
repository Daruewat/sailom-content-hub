"""ฉากที่ระบบวาดเองตามบท (AI ในเว็บเขียนภาพเป็น SVG แยกชั้น คอมประกอบกับตัวละครชุดเดิมแล้วทำให้ขยับ)
x_art: art = {back, items:[{svg,px,py,move,over}], cast:[{who,x,y,k,face,flip}], day}
ผืนภาพจัตุรัส 1920x1920 แนวตั้งตัดช่วง x 420-1500 แนวนอนตัดช่วง y 420-1500 ของสำคัญอยู่ตรงกลางจึงใช้ได้ทั้งสองแบบ
รับเฉพาะรูปทรงกับสี (ไม่มีสคริปต์ ลิงก์ รูปภายนอก หรือสไตล์) ตรวจซ้ำที่นี่แม้เว็บตรวจแล้ว"""
import math,re
import xml.etree.ElementTree as ET
from html import escape
import motion as M
from motion import Sp,Who,put,T,ease,wob,TAU,D
Z=1920;OFF=420;MAX=60000
TAG={'g','path','rect','circle','ellipse','line','polyline','polygon','text','tspan','defs','linearGradient','radialGradient','stop'}
ATT={'d','x','y','x1','y1','x2','y2','cx','cy','r','rx','ry','fx','fy','width','height','points','transform','fill','stroke','stroke-width','stroke-linecap','stroke-linejoin','stroke-dasharray','stroke-opacity','fill-opacity','fill-rule','opacity','offset','stop-color','stop-opacity','gradientUnits','gradientTransform','spreadMethod','font-size','font-weight','text-anchor','id'}
MOVE=('none','sway','bob','spin','pulse','shake','drift','rise','fall','appear','blink')
FACE={'smile':'smile','shock':'shock','sad':'sad','tired':'tired'};MEN=('hero','boy','jae','pa','angler');GH={'ghost':'','chang':'chang','yai':'yai','takian':'takian','ngao':'ngao'}
def clean(s,pre='a'):
    """คืน SVG ที่เหลือเฉพาะของที่อนุญาต ชื่อไล่สีเติมคำนำหน้าไม่ให้ชนกับชุดเดิม"""
    s=str(s or '')[:MAX]
    if '<!' in s or '<?' in s: return ''
    try: root=ET.fromstring('<svg>'+s+'</svg>')
    except ET.ParseError: return ''
    n=[0]
    def go(e):
        t=e.tag if isinstance(e.tag,str) else '';n[0]+=1
        if t not in TAG or n[0]>900: return ''
        A=''
        for k,v in e.attrib.items():
            if k not in ATT or len(v)>12000: continue
            if k=='id': v=pre+re.sub(r'\W','',v)
            elif 'url' in v.lower() or ':' in v:
                m=re.fullmatch(r'\s*url\(\s*[\'"]?#([\w-]+)[\'"]?\s*\)\s*',v)
                if not m or k not in('fill','stroke'): continue
                v=f'url(#{pre}{re.sub(r"[^A-Za-z0-9_]","",m[1])})'
            A+=f' {k}="{escape(v,True)}"'
        return f'<{t}{A}>{escape((e.text or "")[:60]) if t in("text","tspan") else ""}{"".join(go(c) for c in e)}</{t}>'
    return ''.join(go(c) for c in root)
def num(v,a,b,d):
    try: v=float(v)
    except (TypeError,ValueError): return d
    return min(b,max(a,v)) if v==v else d
def s_art(w,sc,dur):
    W,H=D(w);A=sc.get('art') or {};ox,oy=(0,-OFF) if w else (-OFF,0);tr=lambda s:Sp(f'<g transform="translate({ox},{oy})">{s}</g>',W,H)
    back=tr('<rect width="1920" height="1920" fill="%s"/>'%('#bfe6ef' if A.get('day') else '#12222e')+clean(A.get('back'),'b'));L=[];C=[];say=(sc.get('say') or {}).get('who')
    for i,q in enumerate((A.get('items') or [])[:10]):
        s=clean(q.get('svg'),f'i{i}')
        if s: L.append((tr(s),num(q.get('px'),0,Z,960)+ox,num(q.get('py'),0,Z,960)+oy,q.get('move') if q.get('move') in MOVE else 'none',bool(q.get('over')),i))
    for i,c in enumerate((A.get('cast') or [])[:3]):
        k=num(c.get('k'),.15,1.6,.8);x,y=num(c.get('x'),0,Z,960)+ox,num(c.get('y'),0,Z,800)+oy;n=c.get('who')
        if n in MEN: C.append(('who',Who('man',x,y,k,W,H,FACE.get(c.get('face'),'tired'),True,n,seed=2+i),say in(n,'host') or n=='hero' and say=='hero'))
        elif n in GH: C.append(('who',Who('ghost',x,y,k,W,H,'soft' if c.get('face')=='ghostsoft' else 'grin',True,GH[n],seed=5+i),say=='lady'))
        else:
            import fish as F1,fish2 as F2
            f=F1.chado(0) if n=='chado' else F2.FISH[n][0](0) if n in F2.FISH else F2.BAIT[n][0]() if n in F2.BAIT else ''
            if f: C.append(('pic',Sp(f'<g transform="translate({x:.0f},{y:.0f}) scale({-k if c.get("flip") else k},{k})">{f}</g>',W,H),x,y,n in F2.FISH or n=='chado',i))
    def layer(F,q,t):
        sp,px,py,m,_,i=q;a=t*TAU;o=1.
        if m=='none': return put(F,sp)
        X=T(px,py,0,0,2.4*wob(t,i+1)) if m=='sway' else T(px,py,0,13*math.sin(a*.42+i)) if m=='bob' else T(px,py,0,0,t*70) if m=='spin' else T(px,py,0,0,0,1+.045*math.sin(a*.7+i)) if m=='pulse' else T(px,py,3.2*math.sin(a*8),2.4*math.cos(a*6.6)) if m=='shake' else T(px,py,46*math.sin(a*.07+i)) if m=='drift' else None
        if m=='rise': u=(t*.32+i*.3)%1;X=T(px,py,8*math.sin(a*.5),30-110*u);o=min(1,u*5)*min(1,(1-u)*3)
        elif m=='fall': X=T(px,py,0,-H*.5*(1-ease(t/.45))+ (10*math.exp(-(t-.45)*7)*math.sin((t-.45)*34) if t>.45 else 0))
        elif m=='appear': u=ease((t-dur*.22)/.5);X=T(px,py,0,0,0,.92+.08*u);o=u
        elif m=='blink': o=.55+.45*math.sin(a*.8)
        put(F,sp,X,o)
    def draw(F,t,talk):
        put(F,back)
        for q in L: q[4] or layer(F,q,t)
        for c in C:
            if c[0]=='who': c[1].draw(F,t,talk if c[2] else 0)
            else: _,sp,x,y,f,i=c;put(F,sp,T(x,y,(10 if f else 4)*math.sin(t*1.3+i),7*math.sin(t*2+i),(1.6 if f else 1.1)*math.sin(t*2.3+i),1,1))
        for q in L: q[4] and layer(F,q,t)
    draw.push=.045
    if A.get('day'):
        import fish as F1,fish3 as F3;g=F1.withcard(draw,sc,W,H,w) if sc.get('card') else draw;return F3.withsrc(g,sc,W,H,w) if sc.get('src') else g
    return draw
SHOTS={'x_art':s_art}
def export(path):
    """ตัวละคร ปลา เหยื่อ แบบนิ่ง ให้เว็บใช้ประกอบภาพตัวอย่างก่อนส่งให้คอม"""
    import json,people,cine,fish as F1,fish2 as F2
    r=lambda s:re.sub(r'(\d+\.\d)\d+',r'\1',s);M_={f'{n}|{m}':r(people.man(0,0,1,0,m,n,'',True)) for n in MEN for m in('smile','tired','shock','sad')}
    for n,g in GH.items(): M_[n]=r(people.ghost(0,0,1,'grin',4,True,g))
    M_['chado']=r(F1.chado(0));M_.update({k:r(v[0](0)) for k,v in F2.FISH.items() if k!='chado'});M_.update({k:r(v[0]()) for k,v in F2.BAIT.items()})
    json.dump({'defs':r(cine.DEFS+cine._old()),'art':M_},open(path,'w'),separators=(',',':'),ensure_ascii=False)
if __name__=='__main__': import sys;export(sys.argv[1])
