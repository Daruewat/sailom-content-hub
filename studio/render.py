#!/usr/bin/env python3
"""สคริปต์ -> คลิป: python studio/render.py studio/projects/ghost-ep1.json [outdir]
ต่อฉาก: วาดภาพเวกเตอร์ + เม็ดกรอบ, เสียงไทย (edge-tts), ซับตามเสียง -> mp4 แนวตั้ง 1080x1920 + แนวนอน 1920x1080 + .srt + thumbnail
FAKE_TTS=1 ใช้เสียงเงียบแทน (ไว้ทดสอบโดยไม่ต่อเน็ต)"""
import json,os,re,subprocess,sys,asyncio,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import rider,wide,tuppa_style as ts
from html import escape

FPS=24;PAD=0.4;LINE=28
VOICES={'th':'th-TH-NiwatNeural','en':'en-US-AndrewNeural'}

def sh(*a,**k): subprocess.run(list(map(str,a)),check=True,**k)
def dur(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',path]).decode().strip())

def vw(t): return len(re.sub('[\u0e31\u0e34-\u0e3a\u0e47-\u0e4e]','',t))  # ความกว้างที่เห็นจริง (ไม่นับสระบน/วรรณยุกต์)
def words(text):
    try:
        r=subprocess.run(['node',os.path.join(HERE,'segment.js')],input=text.encode(),capture_output=True,check=True)
        return json.loads(r.stdout.decode())
    except Exception:
        return re.findall(r'\S+\s*',text)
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

def join(c,text):
    """รวมบรรทัดซับกลับเป็นบรรทัดเดียว โดยเว้นวรรคเฉพาะที่ต้นฉบับเว้น"""
    o=c[0];t=' '.join(text.split())
    for l in c[1:]: o=o+l if o+l in t else o+' '+l
    return o

def wrap_wide(t):
    """ซับแนวนอน: บรรทัดเดียวถ้าพอ ไม่พอแบ่งสองบรรทัดยาวใกล้กัน"""
    if vw(t)<=42: return [t]
    m=vw(t)//2+3
    while True:
        l=[x for g in chunks(t,m) for x in g]
        if len(l)<=2: return l
        m+=2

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

def frame_png(sc,sub,path,seed,w=False):
    if w and sc.get('title') and sc.get('bg')=='shop': sc={**sc,'sign':''}  # ชื่อเรื่องอยู่บนป้ายแทน ไม่ทับกัน
    inner=bg_svg(sc,w)+chars_svg(sc,w);ttl=escape(sc.get('title') or '')
    svg=wide.frame(inner,[escape(l) for l in sub],ttl) if w else rider.frame(inner,[escape(l) for l in sub],ttl)
    base=path[:-4]
    open(base+'.svg','w',encoding='utf-8').write(svg)
    sh('rsvg-convert',base+'.svg','-o',base+'_raw.png')
    rider.post(base+'_raw.png',path,seed=seed)
    for e in('.svg','_raw.png'): os.remove(base+e)

def srt_t(t):
    h=int(t//3600);m=int(t%3600//60);s=t%60;return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s-int(s))*1000)):03d}'

def main(proj,out):
    out=os.path.abspath(out);os.makedirs(out,exist_ok=True)
    P=json.load(open(proj,encoding='utf-8'));name=os.path.splitext(os.path.basename(proj))[0]
    global LINE
    lang=P.get('lang','th');LINE=22 if lang=='en' else 28
    voice=P.get('voice',VOICES.get(lang,VOICES['th']));rate=P.get('rate','+0%')
    tmp=os.path.join(out,'_tmp');shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    segs={'v':[],'h':[]};srt=[];t0=0.0;thumb={}
    zoom=P.get('zoom',True)
    for i,sc in enumerate(P['scenes']):
        d=os.path.join(tmp,f's{i}');os.makedirs(d)
        text=sc['narration'];mp3=os.path.join(os.environ.get('AUDIO_DIR',''),f's{i}.wav')  # เสียงที่เตรียมไว้เอง (โคลน/อัดเอง) มาก่อนเสียงสำเร็จรูป
        if not(os.environ.get('AUDIO_DIR') and os.path.exists(mp3)): mp3=os.path.join(d,'a.mp3');tts(text,voice,rate,mp3)
        ad=dur(mp3)
        ch=chunks(text);one=[join(c,text) for c in ch];tot=sum(map(vw,one)) or 1;total=ad+PAD
        ws=[];acc=0.0
        for j,c in enumerate(one):
            w=max(vw(c)/tot*ad,0.6)
            if j==len(ch)-1: w=max(total-acc,0.3)
            ws.append(w);srt.append((t0+acc,min(t0+acc+w,t0+total),c));acc+=w
        for o,(X,Y) in (('v',(1080,1920)),('h',(1920,1080))):
            lst=[]
            for j,c in enumerate(ch):
                png=os.path.join(d,f'{o}{j}.png');frame_png(sc,c if o=='v' else wrap_wide(one[j]),png,i*37+j+1,o=='h')
                thumb.setdefault(o,png);lst+=[f"file '{png}'",f'duration {ws[j]:.3f}']
            lst.append(f"file '{png}'");lf=os.path.join(d,o+'.txt');open(lf,'w').write('\n'.join(lst))
            z=f"scale={X*11//10}:{Y*11//10},zoompan=z='min(1+0.00035*on,1.1)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={X}x{Y}:fps={FPS}," if zoom else ''
            seg=os.path.join(d,o+'.mp4')
            sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lf,'-i',mp3,'-filter_complex',
               f"[0:v]fps={FPS},{z}format=yuv420p[v];[1:a]aresample=44100,apad=pad_dur={PAD}[a]",
               '-map','[v]','-map','[a]','-t',f'{total:.3f}','-c:v','libx264','-preset','veryfast','-crf','25','-c:a','aac','-ar','44100','-ac','1',seg)
            segs[o].append(seg)
        t0+=total
    res={}
    for o,suf in (('v','_vertical'),('h','_horizontal')):
        lt=os.path.join(tmp,o+'.txt');open(lt,'w').write('\n'.join(f"file '{x}'" for x in segs[o]))
        res[o]=os.path.join(out,name+suf+'.mp4');sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lt,'-c','copy',res[o])
    with open(os.path.join(out,name+'.srt'),'w',encoding='utf-8') as f:
        for k,(a,b,tx) in enumerate(srt,1): f.write(f'{k}\n{srt_t(a)} --> {srt_t(b)}\n{tx}\n\n')
    for o,suf in (('v','_thumb.jpg'),('h','_thumb_wide.jpg')): sh('ffmpeg','-v','error','-y','-i',thumb[o],'-q:v','3',os.path.join(out,name+suf))
    shutil.rmtree(tmp)
    print('done',res['v'],round(dur(res['v']),1),'s',res['h'],round(dur(res['h']),1),'s')

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'out')
