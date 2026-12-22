"""ถ่ายใหม่เฉพาะบางฉากแล้วเสียบคืนคลิปเดิม: python studio/patch_scene.py project.json clip.srt <โฟลเดอร์คลิป> <ชื่อ> 12,14 (เลขฉากเริ่มที่ 1)"""
import json,os,re,shutil,subprocess,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import numpy as np
import render as R,film
def main(proj,srt,d,name,which):
    P=json.load(open(proj,encoding='utf-8'));f=lambda x:int(x[0])*3600+int(x[1])*60+int(x[2])+int(x[3])/1000
    T=[(f(m[:4]),f(m[4:8]),m[8].strip()) for m in re.findall(r'(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)\r?\n(.*)',open(srt,encoding='utf-8').read())];k=0;V=[]
    for sc in P['scenes']: n=len(R.groups(sc['narration'],P.get('lang','th')));g=T[k:k+n];k+=n;a=round(g[0][0]*24);V.append((a,round(g[-1][1]*24)-a,[(p[2],p[0]-a/24,p[1]-a/24) for p in g]))
    tmp=os.path.join(d,'_patch');shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp);S=sorted(int(x)-1 for x in which.split(','));C=24
    for w,suf in((False,'_vertical'),(True,'_horizontal')):
        src=os.path.join(d,name+suf+'.mp4');a=film.pcm(src);L=[];pos=0;W,H=(1920,1080) if w else (1080,1920);out=os.path.join(tmp,suf+'.mp4')
        new={}
        for i in S: a0,nf,g=V[i];wav=os.path.join(tmp,'a.npy');np.save(wav,a[int(a0/C*16000):int((a0+nf)/C*16000)]);seg=os.path.join(tmp,f'{suf}{i}.mp4');film.shoot((i,P['scenes'][i],w,nf,g,wav,seg,P['scenes'][i].get('title') or '',42 if w else 28,18));new[i]=seg
        # แทนเฟรมเฉพาะช่วงด้วยฟิลเตอร์ overlay ตามเวลา แล้วเข้ารหัสใหม่ครั้งเดียวคุณภาพสูง
        cmd=['ffmpeg','-v','error','-y','-i',src];fl='';last='0:v'
        for j,i in enumerate(S,1): cmd+=['-i',new[i]];a0,nf,_=V[i];fl+=f'[{j}:v]setpts=PTS-STARTPTS+{a0}/24/TB[p{j}];[{last}][p{j}]overlay=eof_action=pass:enable=\'between(n,{a0},{a0+nf-1})\'[o{j}];';last=f'o{j}'
        subprocess.run(cmd+['-filter_complex',fl.rstrip(';'),'-map',f'[{last}]','-map','0:a','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',out],check=True);shutil.move(out,src)
    shutil.rmtree(tmp)
if __name__=='__main__': main(*sys.argv[1:])
