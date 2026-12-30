import sys,os,json,subprocess,wave;sys.path[:0]=['/home/claude/sailom-content-hub/studio','/tmp/g3'];os.chdir('/tmp/g3')
import numpy as np,cv2,motion as M,fish,sfx,render,mon
from cover import tw
from html import escape
W,H,F,SR=1080,1920,24,48000;SRC=sys.argv[1];OUT=sys.argv[2]
OD=json.load(open('dur.json'));D=json.load(open('dur6.json'));O=['a1','c1','q1','q2','c2','c3','n2','r1','r2','r3','n3','a2','c5','a3','n4','z1']
def cap(l,k,y=1500,z0=92):
    z=min(z0,960/tw(l,1));j=l.find(k) if k else -1;q=[(l,'#fff')] if j<0 else [(l[:j],'#fff'),(k,'#ffd94a'),(l[j+len(k):],'#fff')];b=''.join(f'<tspan fill="{a}">{escape(p)}</tspan>' for p,a in q);T=f'x="540" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z:.0f}" xml:space="preserve"'
    return fish.S_(f'<text {T} fill="#1a1010" stroke="#1a1010" stroke-width="{z*.2:.0f}" stroke-linejoin="round">{escape(l)}</text><text {T}>{b}</text>',W,H),y
C=dict(a1=[(0,.40,'ประกาศ ประกาศ!','ประกาศ!'),(.40,1.2,'วันนี้... ไม่มีอะไรจะประกาศ','ไม่มีอะไร')],c1=[(0,.42,'ป้า! เอาไข่ฟองนึง','ไข่ฟองนึง'),(.42,1.1,'เซ็นไว้ก่อน!','เซ็น')],q1=[(0,1.1,'จะเอาไปต้ม หรือไปทอดล่ะ','ต้ม')],q2=[(0,.34,'ฟักครับป้า!','ฟัก'),(.34,1.2,'โตแล้วเดี๋ยวเอาไก่มาใช้หนี้','เอาไก่มาใช้หนี้')],
 c2=[(0,.42,'เซ็นไว้เหรอ...','เซ็น'),(.42,1.1,'ได้สิจ๊ะ','ได้สิจ๊ะ')],c3=[(0,.62,'งั้นไปต่อบรรทัดสุดท้ายนู่นเลย','บรรทัดสุดท้าย'),(.62,1.15,'หน้าปากซอย!!','หน้าปากซอย!!')],n2=[(0,1.15,'ห๊ะ! ใครซอยผมนะ?','ซอยผม')],r1=[(0,.62,'ไปบรรทัดสุดท้ายไหมพี่','บรรทัดสุดท้าย'),(.62,1.1,'ยี่สิบบาท!','ยี่สิบบาท!')],r2=[(0,1.05,'เซ็นไว้ก่อนได้ไหมพี่...','เซ็น')],r3=[],
 n3=[(0,.36,'บรรทัดแรก...','บรรทัดแรก'),(.36,1.15,'หนูยังไม่เกิดเลยค่ะ','ยังไม่เกิด')],a2=[(0,.30,'ประกาศ! นายต้น','นายต้น'),(.30,.62,'ติดค่าไข่','ค่าไข่'),(.62,1.1,'มายี่สิบเก้าปีแล้ว!!','ยี่สิบเก้าปี')],c5=[(0,1.1,'ลุง! ไม่ต้องประกาศก็ได้!','ไม่ต้อง')],a3=[(0,.36,'ค่าประกาศ','ค่าประกาศ'),(.36,1.15,'ลุงเซ็นไว้ให้แล้วนะ','เซ็นไว้ให้แล้ว')],n4=[(0,.36,'ดูไอ้ด่างสิ!','ไอ้ด่าง'),(.36,1.1,'มันยังจ่ายสดเลย!!','จ่ายสด')],z1=[(0,1.1,'(กระซิบ) ด่าง... พี่ยืมห้าบาทดิ','ห้าบาท')])
FX=dict(c1=[('pop',.25)],q1=[('swish',0)],q2=[('pop',.65),('pop',1.28),('ding',1.9)],c2=[('bonk',1.45)],c3=[('whoosh',.15),('swish',.8)],n2=[('bonk',2.15)],r1=[('pop',.15)],r2=[('stinger',1.58)],r3=[('accel',0),('horn',.5)],n3=[('ding',.2)],a2=[('bell',0)],c5=[('stinger',0)],a3=[('pop',.95)],n4=[('swish',0),('ding',2.4)],z1=[('stinger',1.92),('ding',2.5)],a1=[('bell',0)])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','22','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','g.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];t0=0;I=[]
for k in O:
    n,_,p0,p1=D[k];cs=[(p0+a*(p1-p0)-(.05 if not a else 0),p0+b*(p1-p0),*cap(l,q,{'n3':1720,'z1':1720,'c2':1862,'a1':1330}.get(k,1500))) for a,b,l,q in C[k]];v=cv2.VideoCapture(f'{SRC}/{k}.mp4');last=None
    for i in range(n):
        ok,q=v.read();q=q if ok else last;last=q;g=mon.grade(cv2.resize(q,(W,H)) if q.shape[1]!=W else q);t=i/F
        if k in('c5',) and i<4: g=cv2.convertScaleAbs(g,beta=60-15*i)
        for a,b,sp,y in cs:
            if a<=t<b: u=min(1,(t-a)/.12+.15);M.put(g,sp,M.T(540,y,0,0,0,1.18-.18*M.ease(u)),M.ease(u))
        p.stdin.write(g.tobytes())
        if i in(int(n*.3),int(n*.85)): I.append(cv2.resize(g,(216,384)))
    au.append(np.load(f'v6_{k}.npy')[:n*2000]);fx+=[{'name':a,'at':t0+b*n/OD[k][0]} for a,b in FX[k]];t0+=n/F
p.stdin.close();p.wait();vo=np.concatenate(au);vo=(vo+np.convolve(np.random.default_rng(1).normal(0,1,len(vo)),np.ones(24)/24,'same')*.003).astype(np.float32)
mx=sfx.mix(vo/np.abs(vo).max()*.8,[(0,len(vo)/SR,{'shot':'r_ad','amb':'beat','sfx':fx})]);mx=render.loud(mx.astype(np.float32))
with wave.open('g.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','g.mp4','-i','g.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
while len(I)%8: I.append(np.zeros_like(I[0]))
cv2.imwrite('g.jpg',np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]));print(t0,os.path.getsize(OUT)>>20,'MB')
