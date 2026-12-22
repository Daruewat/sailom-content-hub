"""วาดภาพใหม่ทั้งคลิปโดยใช้เสียงและจังหวะเดิม: python studio/repaint.py project.json <clip.srt> <คลิปเดิม.mp4> <outdir> [ชื่อ]
ใช้ตอนเปลี่ยนสไตล์ภาพ ไม่ต้องพากย์ใหม่"""
import json,os,re,shutil,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import render as R
def main(proj,srt,old,out,name=None):
    P=json.load(open(proj,encoding='utf-8'));name=name or os.path.splitext(os.path.basename(proj))[0];os.makedirs(out,exist_ok=True)
    f=lambda x:int(x[0])*3600+int(x[1])*60+int(x[2])+int(x[3])/1000
    T=[(f(m[:4]),f(m[4:8]),m[8].strip()) for m in re.findall(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\r?\n(.*)',open(srt,encoding='utf-8').read())]
    lang=P.get('lang','th');R.LINE=22 if lang=='en' else 28;k=0;tmp=os.path.join(out,'_tmp');shutil.rmtree(tmp,ignore_errors=True);V=[]
    for i,sc in enumerate(P['scenes']):
        n=len(R.groups(sc['narration'],lang));part=T[k:k+n];k+=n
        if len(part)!=n or [p[2] for p in part]!=R.groups(sc['narration'],lang): raise SystemExit(f'ซับไม่ตรงกับบทที่ฉาก {i+1}')
        a0=round(part[0][0]*R.FPS);V.append((a0,round(part[-1][1]*R.FPS)-a0,[(p[2],p[0]-a0/R.FPS,p[1]-a0/R.FPS) for p in part]))
    if k!=len(T): raise SystemExit('ซับเหลือเกินบท')
    d=round(R.dur(old)*R.FPS);a0,nf,g=V[-1];V[-1]=(a0,max(nf,min(nf+12,d-a0)),g)
    from film import film;film(P,V,old,out,name,tmp,R.LINE)
    shutil.copy(srt,os.path.join(out,name+'.srt'));import cover;cover.covers(P,os.path.join(out,name));shutil.rmtree(tmp)
if __name__=='__main__': main(*sys.argv[1:])
