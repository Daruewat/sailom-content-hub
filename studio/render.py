#!/usr/bin/env python3
"""สคริปต์ -> คลิป: python studio/render.py studio/projects/ghost-ep1.json [outdir]
ต่อฉาก: วาดภาพเวกเตอร์ + เม็ดกรอบ, เสียงไทย (edge-tts), ซับตามเสียง -> mp4 แนวตั้ง 1080x1920 + แนวนอน 1920x1080 + .srt + thumbnail
FAKE_TTS=1 ใช้เสียงเงียบแทน (ไว้ทดสอบโดยไม่ต่อเน็ต)"""
import json,os,re,subprocess,sys,asyncio,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import numpy as np
import rider,wide,thai,cine,sfx,tuppa_style as ts
from html import escape

FPS=24;PAD=0.4;LINE=28
VOICES={'th':'th-TH-NiwatNeural','en':'en-US-AndrewNeural'}

def sh(*a,**k): subprocess.run(list(map(str,a)),check=True,**k)
def dur(path):
    return float(subprocess.check_output([shutil.which('ffprobe') or 'ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',path]).decode().strip())

def vw(t): return len(re.sub('[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',t))  # ความกว้างที่เห็นจริง (ไม่นับสระบน/วรรณยุกต์)
def words(text):
    try:
        r=subprocess.run(['node',os.path.join(HERE,'segment.js')],input=text.encode(),capture_output=True,check=True)
        return json.loads(r.stdout.decode())
    except Exception:
        try:
            from pythainlp.tokenize import word_tokenize;return word_tokenize(text,engine='newmm',keep_whitespace=True)
        except ImportError: return re.findall(r'\S+\s*',text)
def chunks(text,maxc=None):
    maxc=maxc or LINE;lines=[];cur=''
    for w in words(' '.join(text.split())):
        while vw(w)>maxc: 
            if cur.strip(): lines.append(cur.strip());cur=''
            w2=w[:maxc];w=w[maxc:];lines.append(w2)
        if cur and vw((cur+w).strip())>maxc: lines.append(cur.strip());cur=w.lstrip()
        else: cur+=w
    if cur.strip(): lines.append(cur.strip())
    g=[lines[i:i+2] for i in range(0,len(lines),2)] or [['']]
    if len(g)>1 and len(g[-1])==1 and vw(g[-1][0])<=14: last=g.pop();g[-1]+=last  # ไม่ให้เหลือบรรทัดท้ายสั้นๆ ตัวเดียว
    return g

def groups(text,lang):
    """แบ่งซับตามวรรคที่คนพูดเว้นจริง ไม่ตัดกลางวลี; วลียาวเกินค่อยตัดตามคำ"""
    ph=re.split(r'(?<=[,.!?;:])\s+',' '.join(text.split())) if lang=='en' else text.split()
    out=[];cur='';cap=LINE*2-8
    for q in ph:
        t=(cur+' '+q).strip()
        if vw(t)<=cap: cur=t;continue
        if cur: out.append(cur)
        cur=q
        if vw(q)>cap:
            g=[join(c,q) for c in chunks(q)];out+=g[:-1];cur=g[-1]
    if cur: out.append(cur)
    if len(out)>1 and vw(out[-1])<=8: q=out.pop();out[-1]+=' '+q
    return out or ['']
def wrap(t,cap):
    """หนึ่งบรรทัดถ้าพอ ไม่พอแบ่งสองบรรทัดโดยเลือกตัดที่วรรคก่อน"""
    if vw(t)<=cap: return [t]
    b=[i for i,c in enumerate(t) if c==' ' and max(vw(t[:i]),vw(t[i+1:]))<=cap+4]
    if b: i=min(b,key=lambda i:abs(vw(t[:i])-vw(t[i+1:])));return [t[:i],t[i+1:]]
    m=vw(t)//2+3
    while True:
        l=[x for g in chunks(t,m) for x in g]
        if len(l)<=2: return l
        m+=2
def pcm(path):
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar',str(sfx.SR),'-']),np.float32).copy()
def cuts(v,parts):
    """จุดเปลี่ยนซับ: กะตามความยาวข้อความ แล้วเลื่อนไปช่วงที่เสียงเงียบใกล้ที่สุด"""
    d=len(v)/sfx.SR;h=480;e=np.sqrt((v[:len(v)//h*h].reshape(-1,h)**2).mean(1)+1e-12);q=np.convolve(e,np.ones(9)/9,'same')
    tot=sum(map(vw,parts)) or 1;acc=0;res=[]
    for p in parts[:-1]:
        acc+=vw(p);t=acc/tot*d;lo,hi=int(max((res[-1] if res else 0)+.5,t-.8)*100),int(min(d-.3,t+.8)*100)
        res.append((lo+int(np.argmin(q[lo:hi]+.002*np.abs(np.arange(lo,hi)/100-t))))/100 if hi>lo+2 else t)
    return res

def join(c,text):
    """รวมบรรทัดซับกลับเป็นบรรทัดเดียว โดยเว้นวรรคเฉพาะที่ต้นฉบับเว้น"""
    o=c[0];t=' '.join(text.split())
    for l in c[1:]: o=o+l if o+l in t else o+' '+l
    return o

def tts(text,voice,rate,out):
    if os.environ.get('FAKE_TTS')=='1':
        sh('ffmpeg','-v','error','-y','-f','lavfi','-i','anullsrc=r=24000:cl=mono','-t',max(1.5,len(text)*0.085),'-c:a','libmp3lame',out);return
    import edge_tts
    async def go():
        for k in range(4):
            try: await edge_tts.Communicate(text,voice,rate=rate).save(out);return
            except Exception as e:
                if k==3: raise
                await asyncio.sleep(2*(k+1))
    asyncio.run(go())

def bg_svg(sc,w=False):
    b=sc.get('bg','forest_road');t=lambda k,d='':escape(str(sc.get(k,d)));m=wide if w else rider
    if b=='forest_road': return (wide if w else ts).forest_road()
    if b=='road': return m.road(sc.get('moon',True))
    if b=='shop': return m.shopfront(t('sign','ข้าวต้มโต้รุ่ง'))
    if b=='phone': return m.phone(t('line1'),t('line2'),t('button','โทรหาลูกค้า'))
    return f'<rect width="{m.W}" height="{m.H}" fill="{escape(sc.get("color","#0b0912"))}"/>'

def chars_svg(sc,w=False):
    o=''
    for c in sc.get('chars',[]):
        if w: c=wide.place(c)
        k=c['kind'];x=c.get('x',540);y=c.get('y',1380);s=c.get('s',1.5);f=c.get('face','sleepy')
        if k=='hero': o+=ts.hero(x,y,s,f)
        elif k=='lady': o+=ts.lady(x,y,s,f,c.get('alpha',1))
        elif k=='car': o+=ts.car_s(x,y,s,c.get('beam',True))
        elif k in('rider','shop','ghost'): o+=rider.person(x,y,s,k,f)
        elif k=='bag': o+=rider.bag(x,y,s)
        elif k=='bike': o+=rider.bike(x,y,s)
    return o

def raster(svg):
    """SVG -> ภาพ RGBA ด้วย resvg ตัวเดียวกันทุกเครื่อง ฟอนต์มากับโฟลเดอร์"""
    import io,resvg_py
    from PIL import Image
    return Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=svg,skip_system_fonts=True,font_dirs=[os.path.join(HERE,'fonts')],font_family='Kanit')))).convert('RGBA')
_pic={}
def picture(sc,w):
    """ภาพฉากไม่มีตัวหนังสือ วาดครั้งเดียวต่อฉาก แล้วแปะซับทับ"""
    k=(json.dumps(sc,sort_keys=True,ensure_ascii=False),w)
    if k not in _pic:
        if len(_pic)>3: _pic.clear()
        e={**sc,**{q:escape(str(sc[q])) for q in('name','status','sign','line1','line2','button','color') if q in sc}}
        _pic[k]=raster(cine.frame(cine.SHOTS[e['shot']](w,e) if e.get('shot') in cine.SHOTS else cine.scene(e,w),w))
    return _pic[k]
def frame_png(sc,sub,path,seed,w=False):
    im=picture(sc,w).copy();im.alpha_composite(raster(cine.text([escape(l) for l in sub],escape(sc.get('title') or ''),w)))
    im=im.convert('RGB');im.save(path,compress_level=1)

def zoom_f(i,X,Y):
    """กล้องเข้า-ออกช้าๆ สลับกันทีละฉาก"""
    z='min(1+0.0004*on,1.1)' if i%2==0 else 'max(1.07-0.0004*on,1)'
    return f"scale={X*11//10}:{Y*11//10},zoompan=z='{z}':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={X}x{Y}:fps={FPS},"
zoom=zoom_f
def srt_t(t):
    m=int(round(t*1000));return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'

def main(proj,out):
    out=os.path.abspath(out);os.makedirs(out,exist_ok=True)
    P=json.load(open(proj,encoding='utf-8'));name=os.path.splitext(os.path.basename(proj))[0]
    global LINE
    lang=P.get('lang','th');LINE=22 if lang=='en' else 28
    voice=P.get('voice',VOICES.get(lang,VOICES['th']));rate=P.get('rate','+0%')
    tmp=os.path.join(out,'_tmp');shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    segs={'v':[],'h':[]};srt=[];t0=0.0;thumb={};voices=[];times=[]
    zoom=P.get('zoom',True);n_sc=len(P['scenes']);ti=P.get('thumb',0)
    for i,sc in enumerate(P['scenes']):
        d=os.path.join(tmp,f's{i}');os.makedirs(d);text=sc['narration']
        mp3=os.path.join(os.environ.get('AUDIO_DIR',''),f's{i}.wav')  # เสียงที่เตรียมไว้เอง (โคลน/อัดเอง) มาก่อนเสียงสำเร็จรูป
        if not(os.environ.get('AUDIO_DIR') and os.path.exists(mp3)): mp3=os.path.join(d,'a.mp3');tts(text,voice,rate,mp3)
        v=pcm(mp3);lead=float(sc.get('lead',0));hold=float(sc.get('hold',PAD))
        nf=round((lead+len(v)/sfx.SR+hold)*FPS);total=nf/FPS;ns=round(total*sfx.SR)  # ลงเฟรมพอดี เสียงกับภาพไม่เหลื่อมสะสม
        buf=np.zeros(ns,np.float32);a0=int(lead*sfx.SR);v=v[:ns-a0];buf[a0:a0+len(v)]=v;voices.append(buf);times.append((t0,total,sc))
        one=groups(text,lang);ed=[0]+[lead+c for c in cuts(v,one)]+[total]
        ws=[ed[j+1]-ed[j] for j in range(len(one))]
        for j,c in enumerate(one): srt.append((t0+ed[j],t0+ed[j+1],c))
        for o,(X,Y) in (('v',(1080,1920)),('h',(1920,1080))):
            lst=[]
            for j,c in enumerate(one):
                png=os.path.join(d,f'{o}{j}.png');frame_png(sc,wrap(c,LINE if o=='v' else 42),png,i*37+j+1,o=='h')
                if o not in thumb or (i==ti and j==0): thumb[o]=png
                lst+=[f"file '{png}'",f'duration {ws[j]:.3f}']
            lst.append(f"file '{png}'");lf=os.path.join(d,o+'.txt');open(lf,'w',encoding='utf-8').write('\n'.join(lst))
            z=zoom_f(i,X,Y) if zoom else ''
            seg=os.path.join(d,o+'.mp4')
            sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lf,'-vf',f"fps={FPS},{z}tpad=stop_mode=clone:stop_duration=2,format=yuv420p",
               '-frames:v',nf,'-c:v','libx264','-preset','veryfast','-crf','25',seg)
            segs[o].append(seg)
        t0+=total;print(f'scene {i+1}/{n_sc}',flush=True)
    voice_all=np.concatenate(voices);mixed=sfx.mix(voice_all,times) if P.get('sfx',True) else voice_all
    wav=os.path.join(tmp,'mix.wav')
    import wave
    with wave.open(wav,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sfx.SR);f.writeframes((np.clip(mixed,-1,1)*32000).astype('<i2').tobytes())
    res={}
    for o,suf in (('v','_vertical'),('h','_horizontal')):
        lt=os.path.join(tmp,o+'.txt');open(lt,'w',encoding='utf-8').write('\n'.join(f"file '{x}'" for x in segs[o]))
        res[o]=os.path.join(out,name+suf+'.mp4');sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lt,'-i',wav,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','-shortest',res[o])
    with open(os.path.join(out,name+'.srt'),'w',encoding='utf-8') as f:
        for k,(a,b,tx) in enumerate(srt,1): f.write(f'{k}\n{srt_t(a)} --> {srt_t(b)}\n{tx}\n\n')
    try: import cover;cover.covers(P,os.path.join(out,name))   # ภาพปกวาดแยก ถ้าวาดไม่ได้ใช้ภาพจากฉากแทน
    except Exception as e:
        print('cover:',e)
        for o,suf in (('v','_thumb.jpg'),('h','_thumb_wide.jpg')): sh('ffmpeg','-v','error','-y','-i',thumb[o],'-q:v','3',os.path.join(out,name+suf))
    shutil.rmtree(tmp)
    print('done',res['v'],round(dur(res['v']),1),'s',res['h'],round(dur(res['h']),1),'s')

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'out')
