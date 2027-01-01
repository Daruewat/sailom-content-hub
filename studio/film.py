"""ถ่ายทำ: ฉาก + เวลา + เสียง -> วิดีโอแนวตั้งและแนวนอน ทำหลายฉากพร้อมกันตามจำนวนแกน CPU"""
import os,subprocess,shutil,sys
from concurrent.futures import ProcessPoolExecutor,as_completed
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
FPS=24
def pcm(path,sr=16000):
    import numpy as np
    return np.frombuffer(subprocess.check_output([shutil.which('ffmpeg') or 'ffmpeg','-v','error','-i',path,'-af','highpass=f=180,lowpass=f=3400','-f','f32le','-ac','1','-ar',str(sr),'-']),np.float32)
def mouth(a,nf,say,groups,sr=16000):
    """ระดับอ้าปากต่อเฟรม 0..1 เฉพาะช่วงที่ตัวละครพูดประโยคของตัวเอง"""
    import numpy as np
    o=np.zeros(nf)
    if not say or not len(a): return o
    from render import vw
    full=' '.join(g[0] for g in groups);i=full.find(say['text']);i=0 if i<0 else i;j=i+len(say['text'])
    def at(c):                          # ตำแหน่งตัวอักษร -> วินาที ตามจังหวะซับ
        k=0
        for tx,s,e in groups:
            if c<=k+len(tx): return s+(e-s)*vw(tx[:max(0,c-k)])/max(1,vw(tx))
            k+=len(tx)+1
        return groups[-1][2]
    t0,t1=at(i)-.06,at(j)+.1;h=sr/FPS;e=np.array([np.sqrt(np.mean(a[int(n*h):int((n+1)*h)]**2)+1e-9) if (n+1)*h<=len(a) else 0 for n in range(nf)]);on=[n for n in range(nf) if t0<=n/FPS<=t1]
    if not on: return o
    lo,hi=np.percentile(e[on],12),np.percentile(e[on],88);v=np.clip((e-lo)/max(hi-lo,1e-4),0,1)
    v=np.convolve(v,[.2,.6,.2],'same')
    for n in on: o[n]=v[n]
    for n in on[1:]:                    # ปากไม่ค้างท่าเดิมนานเกินธรรมชาติ
        if n%3==0 and o[n]>.6 and o[n-1]>.6: o[n]*=.62
    return o
def shoot(a):
    i,sc,w,nf,groups,wav,seg,title,cap,crf=a
    import numpy as np,cv2,motion as M,cine,render as R
    from html import escape
    cv2.setNumThreads(1);W,H=(1920,1080) if w else (1080,1920)
    e={**sc,**{q:escape(str(sc[q])) for q in('name','status','sign','line1','line2','button','color') if q in sc}};S=M.Scene(e,w,nf/FPS,i);au=np.load(wav) if wav else np.zeros(0,np.float32);mo=mouth(au,nf,sc.get('say'),groups)
    ad_=sc.get('shot')=='r_ad' or bool(sc.get('adsub'))
    if ad_: import ad
    subs=[(ad.sub(R.wrap(g[0],36 if w else 22),str(sc.get('key') or ''),w) if ad_ else M.Sp(body(cine.text([escape(l) for l in R.wrap(g[0],cap)],'',w)),W,H),g[1],g[2]) for g in groups];tt=M.Sp(body(cine.text([],escape(title),w)),W,H) if title else None
    p=subprocess.Popen([shutil.which('ffmpeg') or 'ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',str(crf),'-pix_fmt','yuv420p','-threads','2',seg],stdin=subprocess.PIPE)
    for n in range(nf):
        t=n/FPS;f=S.frame(t,float(mo[n]))
        if tt: M.put(f,tt,M.T(W/2,120 if w else 230,0,0,0,.9+.1*M.ease(t/.18)))
        for sp,s,q in subs:
            if s<=t<q or (sp is subs[-1][0] and t>=s): M.put(f,sp,M.T(W/2,1000 if w else 1460,0,0,0,.955+.045*M.ease((t-s)/.1)) if t-s<.1 else None);break
        p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError('ffmpeg ฉาก '+str(i+1))
    return i
def body(svg): return svg[svg.index('>')+1:-len('</svg>')]
def film(P,T,audio,out,name,tmp,cap_v=28,crf=22,voice=None):
    """T = ต่อฉาก (เฟรมเริ่ม, จำนวนเฟรม, [(ข้อความ, เริ่ม, จบ) วินาทีในฉาก]) คืน path วิดีโอ v,h"""
    import numpy as np,motion,place                       # โหลดก่อนแตกงาน ถ้าเครื่องยังไม่มี opencv จะติดตั้งครั้งเดียว
    os.makedirs(tmp,exist_ok=True);P={**P,'scenes':place.where(P['scenes'])};a=pcm(voice or audio);J=[];N=len(P['scenes']);segs={0:[],1:[]}
    for i,(sc,(f0,nf,g)) in enumerate(zip(P['scenes'],T)):
        wav=os.path.join(tmp,f'a{i}.npy');np.save(wav,a[int(f0/FPS*16000):int((f0+nf)/FPS*16000)])
        for w in(0,1): seg=os.path.join(tmp,f'{"vh"[w]}{i}.mp4');segs[w].append(seg);J.append((i,sc,bool(w),nf,g,wav,seg,sc.get('title') or '',42 if w else cap_v,crf))
    n=int(os.environ.get('FILM_JOBS',0)) or max(1,min(4,(os.cpu_count() or 2)-1 if (os.cpu_count() or 2)>2 else 2));done=0;last=0
    with ProcessPoolExecutor(n) as ex:
        for f in as_completed([ex.submit(shoot,j) for j in J]):
            f.result();done+=1
            if done//2>last: last=done//2;print(f'scene {last}/{N}',flush=True)
    res=[]
    for w,suf in((0,'_vertical'),(1,'_horizontal')):
        l=os.path.join(tmp,'vh'[w]+'.txt');open(l,'w',encoding='utf-8').write('\n'.join(f"file '{x.replace(os.sep,'/')}'" for x in segs[w]));o=os.path.join(out,name+suf+'.mp4');res.append(o)
        subprocess.run([shutil.which('ffmpeg') or 'ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',l,'-i',audio,'-map','0:v','-map','1:a','-c:v','copy',*(['-c:a','copy'] if audio.endswith('.mp4') else ['-c:a','aac','-b:a','160k']),'-movflags','+faststart','-shortest',o],check=True)
    return res
