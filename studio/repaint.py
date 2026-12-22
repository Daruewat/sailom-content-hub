"""วาดภาพใหม่ทั้งคลิปโดยใช้เสียงและจังหวะเดิม: python studio/repaint.py project.json <clip.srt> <คลิปเดิม.mp4> <outdir> [ชื่อ]
ใช้ตอนเปลี่ยนสไตล์ภาพ ไม่ต้องพากย์ใหม่"""
import json,os,re,shutil,sys
from concurrent.futures import ThreadPoolExecutor
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import render as R
def draw(a):
    sc,ls,ps,seeds,w=a
    for l,p,s in zip(ls,ps,seeds): R.frame_png(sc,l,p,s,w)
def main(proj,srt,old,out,name=None):
    P=json.load(open(proj,encoding='utf-8'));name=name or os.path.splitext(os.path.basename(proj))[0];os.makedirs(out,exist_ok=True)
    f=lambda x:int(x[0])*3600+int(x[1])*60+int(x[2])+int(x[3])/1000
    T=[(f(m[:4]),f(m[4:8]),m[8].strip()) for m in re.findall(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\r?\n(.*)',open(srt,encoding='utf-8').read())]
    lang=P.get('lang','th');R.LINE=22 if lang=='en' else 28;k=0;tmp=os.path.join(out,'_tmp');shutil.rmtree(tmp,ignore_errors=True);segs={'v':[],'h':[]};N=len(P['scenes'])
    for i,sc in enumerate(P['scenes']):
        n=len(R.groups(sc['narration'],lang));part=T[k:k+n];k+=n
        if len(part)!=n or [p[2] for p in part]!=R.groups(sc['narration'],lang): raise SystemExit(f'ซับไม่ตรงกับบทที่ฉาก {i+1}')
        d=os.path.join(tmp,f's{i}');os.makedirs(d);a0=round(part[0][0]*R.FPS);nf=round(part[-1][1]*R.FPS)-a0
        for o,(X,Y) in (('v',(1080,1920)),('h',(1920,1080))):
            ps=[os.path.join(d,f'{o}{j}.png') for j in range(n)];draw((sc,[R.wrap(p[2],R.LINE if o=='v' else 42) for p in part],ps,[1]*n,o=='h'))
            lf=os.path.join(d,o+'.txt');open(lf,'w',encoding='utf-8').write('\n'.join(f"file '{q}'\nduration {p[1]-p[0]:.3f}" for q,p in zip(ps,part))+f"\nfile '{ps[-1]}'")
            z=R.zoom(i,X,Y) if P.get('zoom',True) else '';seg=os.path.join(d,o+'.mp4')
            R.sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lf,'-vf',f"fps={R.FPS},{z}tpad=stop_mode=clone:stop_duration=2,format=yuv420p",'-frames:v',nf,'-c:v','libx264','-preset','veryfast','-crf','23',seg);segs[o].append(seg)
        print(f'scene {i+1}/{N}',flush=True)
    if k!=len(T): raise SystemExit('ซับเหลือเกินบท')
    for o,suf in (('v','_vertical'),('h','_horizontal')):
        lt=os.path.join(tmp,o+'.txt');open(lt,'w',encoding='utf-8').write('\n'.join(f"file '{x}'" for x in segs[o]))
        R.sh('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lt,'-i',old,'-map','0:v','-map','1:a','-c','copy','-movflags','+faststart','-shortest',os.path.join(out,name+suf+'.mp4'))
    shutil.copy(srt,os.path.join(out,name+'.srt'));import cover;cover.covers(P,os.path.join(out,name));shutil.rmtree(tmp)
if __name__=='__main__': main(*sys.argv[1:])
