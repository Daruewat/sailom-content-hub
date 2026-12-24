#!/usr/bin/env python3
"""สคริปต์ -> คลิป: python studio/render.py studio/projects/ghost-ep1.json [outdir]
ต่อฉาก: ภาพเคลื่อนไหว (motion.py), เสียงโคลนหรือ edge-tts, ซับตามเสียง -> mp4 แนวตั้ง 1080x1920 + แนวนอน 1920x1080 + .srt + thumbnail
FAKE_TTS=1 ใช้เสียงเงียบแทน (ไว้ทดสอบโดยไม่ต่อเน็ต)"""
import json,os,re,subprocess,sys,asyncio,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import numpy as np
import sfx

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
POLISH='highpass=f=75,equalizer=f=260:t=q:w=1.1:g=-2.5,equalizer=f=3300:t=q:w=1.0:g=2.5,highshelf=f=5200:t=s:w=0.7:g=8,aexciter=amount=2:drive=5:blend=0:freq=6200:ceil=15000,deesser=i=0.35:m=0.5:f=0.5,acompressor=threshold=0.09:ratio=2.6:attack=6:release=140:makeup=1.6:knee=4'
def polish(path,tempo=None):
    """แต่งเสียงโคลนให้ใสและดังเท่ากันทุกประโยค: ตัดเสียงอู้ เติมย่านใส ลดเสียง ส ซ ที่แหลม บีบให้เรียบ (โมเดลให้เสียงทึบเหนือ 4 kHz)"""
    t=min(1.25,max(.9,float(tempo or 1)));st=[] if abs(t-1)<.005 else [f'rubberband=tempo={t}:transients=smooth:detector=soft:window=short:formant=preserved',f'atempo={t}']
    for q in (st or ['']):
        r=subprocess.run(['ffmpeg','-v','error','-i',path,'-af',','.join(x for x in(q,POLISH) if x),'-f','f32le','-ac','1','-ar',str(sfx.SR),'-'],capture_output=True)
        if r.returncode==0 and r.stdout: break
    else: return pcm(path,tempo)
    x=np.frombuffer(r.stdout,np.float32).copy();n=len(x)//960
    if n:
        e=np.sqrt((x[:n*960].reshape(-1,960)**2).mean(1));a=np.sqrt((e[e>e.max()*.12]**2).mean()) if e.max()>0 else 0
        if a>1e-4: x*=min(3.,max(.4,.115/a))
    return x
def loud(x,want=-14.5):
    """ดังเท่ามาตรฐานของแอปวิดีโอ กันแตกด้วยลิมิตเตอร์"""
    b=x.astype('<f4').tobytes();A=['-f','f32le','-ac','1','-ar',str(sfx.SR),'-i','-']
    try:
        s=subprocess.run(['ffmpeg','-hide_banner',*A,'-af','ebur128','-f','null','-'],input=b,capture_output=True).stderr.decode('utf8','replace').split('Summary')[-1].split();g=want-float(s[s.index('I:')+1])
        if not -20<g<20: return x
        r=subprocess.run(['ffmpeg','-v','error',*A,'-af',f'volume={min(12,g):.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=disabled','-f','f32le','-ac','1','-ar',str(sfx.SR),'-'],input=b,capture_output=True);y=np.frombuffer(r.stdout,np.float32)
        return y[:len(x)].copy() if r.returncode==0 and len(y)>=len(x) else x
    except (ValueError,IndexError,OSError): return x
def pcm(path,tempo=None):
    q=['-af',f'atempo={min(1.25,max(.9,float(tempo)))}'] if tempo else []      # คลิปขายของพูดกระชับขึ้น เสียงไม่แหลม
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',path,*q,'-f','f32le','-ac','1','-ar',str(sfx.SR),'-']),np.float32).copy()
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

def srt_t(t):
    m=int(round(t*1000));return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d},{m%1000:03d}'

def main(proj,out):
    out=os.path.abspath(out);os.makedirs(out,exist_ok=True)
    P=json.load(open(proj,encoding='utf-8'));name=os.path.splitext(os.path.basename(proj))[0]
    global LINE
    lang=P.get('lang','th');LINE=22 if lang=='en' else 28
    voice=P.get('voice',VOICES.get(lang,VOICES['th']));rate=P.get('rate','+0%')
    tmp=os.path.join(out,'_tmp');shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    V=[];srt=[];t0=0.0;thumb={};voices=[];times=[]
    for i,sc in enumerate(P['scenes']):
        d=os.path.join(tmp,f's{i}');os.makedirs(d);text=sc['narration']
        mp3=os.path.join(os.environ.get('AUDIO_DIR',''),f's{i}.wav')  # เสียงที่เตรียมไว้เอง (โคลน/อัดเอง) มาก่อนเสียงสำเร็จรูป
        if not(os.environ.get('AUDIO_DIR') and os.path.exists(mp3)): mp3=os.path.join(d,'a.mp3');tts(text,voice,rate,mp3)
        v=(polish if voice=='clone' else pcm)(mp3,P.get('tempo'));lead=float(sc.get('lead',0));hold=float(sc.get('hold',PAD))
        nf=round((lead+len(v)/sfx.SR+hold)*FPS);total=nf/FPS;ns=round(total*sfx.SR)  # ลงเฟรมพอดี เสียงกับภาพไม่เหลื่อมสะสม
        buf=np.zeros(ns,np.float32);a0=int(lead*sfx.SR);v=v[:ns-a0];buf[a0:a0+len(v)]=v;voices.append(buf);times.append((t0,total,sc))
        one=groups(text,lang);ed=[0]+[lead+c for c in cuts(v,one)]+[total]
        for j,c in enumerate(one): srt.append((t0+ed[j],t0+ed[j+1],c))
        V.append((round(t0*FPS),nf,[(c,ed[j],ed[j+1]) for j,c in enumerate(one)]))
        t0+=total
    voice_all=np.concatenate(voices);mixed=sfx.mix(voice_all,times) if P.get('sfx',True) else voice_all
    if voice=='clone': mixed=loud(mixed)
    wav=os.path.join(tmp,'mix.wav')
    import wave
    with wave.open(wav,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sfx.SR);f.writeframes((np.clip(mixed,-1,1)*32000).astype('<i2').tobytes())
    vw_=os.path.join(tmp,'voice.wav')
    with wave.open(vw_,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(sfx.SR);f.writeframes((np.clip(voice_all,-1,1)*32000).astype('<i2').tobytes())
    from film import film;v_,h_=film(P,V,wav,out,name,tmp,LINE,voice=vw_);res={'v':v_,'h':h_}
    with open(os.path.join(out,name+'.srt'),'w',encoding='utf-8') as f:
        for k,(a,b,tx) in enumerate(srt,1): f.write(f'{k}\n{srt_t(a)} --> {srt_t(b)}\n{tx}\n\n')
    import cover;cover.covers(P,os.path.join(out,name))
    shutil.rmtree(tmp)
    print('done',res['v'],round(dur(res['v']),1),'s',res['h'],round(dur(res['h']),1),'s')

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'out')
