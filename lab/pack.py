"""เตรียมคลิปเข้าเว็บ: pack.py <ชุด> <mp4> <id> <ชื่อเรื่อง> <ปกนำหน้า> <แคปชั่น>"""
import sys,json,shutil,os,re
T,mp4,i,ti,cv,cap=sys.argv[1:7];WD=T.startswith('lr');CK,CNM,OR=('lr','กฎข้อสุดท้าย','แนวนอน') if WD else ('pj','ร้านป้าแจ๋ว','แนวตั้ง');os.chdir('/tmp/g3')
if T=='ep1':
    s=open('edit4.py').read();a=s.index('C=dict(a1=');C=eval(s[a+2:s.index('\nFX=')]);D=json.load(open('dur6.json'));O=['a1','c1','q1','q2','c2','c3','n2','r1','r2','r3','n3','a2','c5','a3','n4','z1']
else: c=json.load(open(T+'.json'));C,O=c['cap'],c['order'];D=json.load(open(T+'_dur.json'))
f=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t//60%60,t%60,t%1*1000);t0=0;L=[]
for k in O:
    n,_,p0,p1=D[k]
    for a,b,l,*_k in C.get(k,[]): L.append((t0+p0+a*(p1-p0),t0+min(n/24,p0+b*(p1-p0)),l))
    t0+=n/24
P='/mnt/user-data/outputs/pcs/pack/';os.makedirs(P,exist_ok=True);nm=re.sub(r'[\\/:*?"<>|!]','',ti)
import hashlib,gzip
b=open(mp4,'rb').read();N=22<<20;PT=[]
if len(b)<24e6: shutil.copy(mp4,P+i+'.mp4')
else:   # ส่งได้ไม่เกิน 25 MB ต่อไฟล์ เลยตัดเป็นท่อนให้คอมต่อ
    for x in range(0,len(b),N): open(P+f'{i}.{x//N}','wb').write(gzip.compress(b[x:x+N],1));PT.append(f'{i}.{x//N}')
shutil.copy(cv+' ปกแนวตั้ง.jpg',P+i+'v.jpg');shutil.copy(cv+' ปกแนวนอน.jpg',P+i+'h.jpg')
open(P+i+'.srt','w',encoding='utf-8').write('\n'.join(f'{x+1}\n{f(a)} --> {f(b)}\n{l}\n' for x,(a,b,l) in enumerate(L)));open(P+i+'.item','w').write(i)
import time;pl=['YouTube คลิปยาว' if WD else 'YouTube Shorts','Facebook Reels']
json.dump({'ops':([{'op':'join','id':i,'to':f'{CNM}/{nm}/{nm} {OR}.mp4','n':len(PT),'sha':hashlib.sha256(b).hexdigest()}] if PT else [])+[{'op':'add','id':i,'fields':{'ch':CK,'plat':pl[0],'plats':pl,'title':ti,'note':'\n'.join(x[2] for x in L),'cap':cap,'link':'','stage':'review','ready':True,'at':'','scenes':[],'style':'','clip':{'state':'done','pct':100,'msg':'','weak':[],'folder':CNM+'/'+nm,'t':int(time.time()*1000),'doneAt':int(time.time()*1000),'took':8400}}}]},open(P+i+'.json','w'),ensure_ascii=False)
B='C:\\Users\\darue\\Downloads\\SailomClip\\';d=B+'clips\\'+CNM+'\\'+nm+'\\'
print(json.dumps([dict(stagedPath=P+i+a,devicePath=d+b) for a,b in((() if PT else (('.mp4',nm+' '+OR+'.mp4'),))+(('.srt',nm+'.srt'),('v.jpg',nm+' ปกแนวตั้ง.jpg'),('h.jpg',nm+' ปกแนวนอน.jpg'),('.item','.item')))]+[dict(stagedPath=P+x,devicePath=B+'inbox\\parts\\'+x) for x in PT]+[dict(stagedPath=P+i+'.json',devicePath=B+'inbox\\v2\\'+i+'.json')],ensure_ascii=False))
