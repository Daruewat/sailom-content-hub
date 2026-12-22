#!/usr/bin/env python3
"""สคริปต์ -> คลิป: python studio/render.py studio/projects/ghost-ep1.json [outdir]
ต่อฉาก: วาดภาพเวกเตอร์ + เม็ดกรอบ, เสียงไทย (edge-tts), ซับตามเสียง -> mp4 แนวตั้ง 1080x1920 + แนวนอน 1920x1080 + .srt + thumbnail
FAKE_TTS=1 ใช้เสียงเงียบแทน (ไว้ทดสอบโดยไม่ต่อเน็ต)"""
import json,os,re,subprocess,sys,asyncio,shutil
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import rider,tuppa_style as ts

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

def bg_svg(sc):
    b=sc.get('bg','forest_road')
    if b=='forest_road': return ts.forest_road()
    if b=='road': return rider.road(sc.get('moon',True))
    if b=='shop': return rider.shopfront(sc.get('sign','ข้าวต้มโต้รุ่ง'))
    if b=='phone': return rider.phone(sc.get('line1',''),sc.get('line2',''),sc.get('button','โทรหาลูกค้า'))
    return f'<rect width="1080" height="1920" fill="{sc.get("color","#0b0912")}"/>'

def chars_svg(sc):
    o=''
    for c in sc.get('chars',[]):
        k=c['kind'];x=c.get('x',540);y=c.get('y',1380);s=c.get('s',1.5);f=c.get('face','sleepy')
        if k=='hero': o+=ts.hero(x,y,s,f)
        elif k=='lady': o+=ts.lady(x,y,s,f,c.get('alpha',1))
        elif k=='car': o+=ts.car_s(x,y,s,c.get('beam',True))
        elif k in('rider','shop','ghost'): o+=rider.person(x,y,s,k,f)
        elif k=='bag': o+=rider.bag(x,y,s)
        elif k=='bike': o+=rider.bike(x,y,s)
    return o

def frame_png(sc,sub,path,seed):
    svg=rider.frame(bg_svg(sc)+chars_svg(sc),sub,sc.get('title'))
    base=path[:-4]
    open(base+'.svg','w',encoding='utf-8').write(svg)
    sh('rsvg-convert','-w','1080',base+'.svg','-o',base+'_raw.png')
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
    segs=[];srt=[];t0=0.0;n=1;thumb=None
    for i,sc in enumerate(P['scenes']):
        d=os.path.join(tmp,f's{i}');os.makedirs(d)
        text=sc['narration'];mp3=os.path.join(d,'a.mp3');tts(text,voice,rate,mp3);ad=dur(mp3)
        ch=chunks(text);tot=sum(vw(' '.join(c)) for c in ch) or 1;total=ad+PAD
        lst=[];acc=0.0
        for j,c in enumerate(ch):
            w=vw(' '.join(c))/tot*ad;w=max(w,0.6)
            if j==len(ch)-1: w=total-acc if total-acc>0.3 else 0.3
            png=os.path.join(d,f'f{j}.png');frame_png(sc,c,png,seed=i*37+j+1)
            if thumb is None: thumb=png
            lst+=[f"file '{png}'",f'duration {w:.3f}'];srt.append((t0+acc,t0+acc+min(w,ad+PAD-acc) ,' '.join(c)));acc+=w
        lst.append(f"file '{png}'")
        open(os.path.join(d,'l.txt'),'w').write('\n'.join(lst))
        seg=os.path.join(d,'seg.mp4')
        sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',os.path.join(d,'l.txt'),'-i',mp3,'-filter_complex',
           (f"[0:v]fps={FPS},scale=1188:2112,zoompan=z='min(1+0.00035*on,1.1)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps={FPS},format=yuv420p[v];" if P.get('zoom',True) else f"[0:v]fps={FPS},scale=1080:1920,format=yuv420p[v];")+f"[1:a]aresample=44100,apad=pad_dur={PAD}[a]",
           '-map','[v]','-map','[a]','-t',f'{total:.3f}','-c:v','libx264','-preset','veryfast','-crf','25','-c:a','aac','-ar','44100','-ac','1',seg)
        segs.append(seg);t0+=total
    os.makedirs(out,exist_ok=True)
    lt=os.path.join(tmp,'all.txt');open(lt,'w').write('\n'.join(f"file '{s}'" for s in segs))
    v=os.path.join(out,name+'_vertical.mp4');sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lt,'-c','copy',v)
    h=os.path.join(out,name+'_horizontal.mp4')
    sh('ffmpeg','-v','error','-y','-i',v,'-filter_complex',
       "[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=40:6,eq=brightness=-0.18[bg];[b]scale=-2:1080[fg];[bg][fg]overlay=(W-w)/2:0,format=yuv420p[v]",
       '-map','[v]','-map','0:a','-c:v','libx264','-preset','veryfast','-crf','23','-c:a','copy',h)
    with open(os.path.join(out,name+'.srt'),'w',encoding='utf-8') as f:
        for k,(a,b,tx) in enumerate(srt,1): f.write(f'{k}\n{srt_t(a)} --> {srt_t(b)}\n{tx}\n\n')
    sh('ffmpeg','-v','error','-y','-i',thumb,'-q:v','3',os.path.join(out,name+'_thumb.jpg'))
    shutil.rmtree(tmp)
    print('done',v,round(dur(v),1),'s',h)

if __name__=='__main__':
    main(sys.argv[1],sys.argv[2] if len(sys.argv)>2 else 'out')
