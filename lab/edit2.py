import sys,os,json,subprocess,wave;sys.path.insert(0,'/home/claude/sailom-content-hub/studio');os.chdir('/tmp/t3')
import numpy as np,cv2,motion as M,fish,sfx,render
from cover import tw
from html import escape
W,H,F,SR=1080,1920,24,48000
D=json.load(open('dur.json'))
def cap(l,k,y=1430,c='#ffd94a',z0=96):
    z=min(z0,960/tw(l,1));j=l.find(k) if k else -1;q=[(l,'#fff')] if j<0 else [(l[:j],'#fff'),(k,c),(l[j+len(k):],'#fff')];b=''.join(f'<tspan fill="{a}">{escape(p)}</tspan>' for p,a in q);T=f'x="540" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z:.0f}" xml:space="preserve"'
    return fish.S_(f'<text {T} fill="#1a1010" stroke="#1a1010" stroke-width="{z*.2:.0f}" stroke-linejoin="round">{escape(l)}</text><text {T}>{b}</text>',W,H),y
C=dict(c1=[(0,.42,'ป้า! เอาไข่ฟองนึง','ไข่ฟองนึง'),(.42,1,'เซ็นไว้ก่อน!','เซ็น')],c2=[(0,.42,'เซ็นไว้เหรอ...','เซ็น'),(.42,1,'ได้สิจ๊ะ','ได้สิจ๊ะ')],c3=[(0,.60,'งั้นไปต่อบรรทัดสุดท้ายนู่นเลย','บรรทัดสุดท้าย'),(.60,1,'หน้าปากซอย!!','หน้าปากซอย!!')],c4=[(0,.33,'เดี๋ยวนะ',''),(.33,1,'ผมติดไว้ขนาดนี้เลยเหรอ!','ขนาดนี้')],
 n1=[(0,.40,'โห พี่ต้น!','พี่ต้น'),(.40,1,'บิลยาวกว่าซอยเราอีก','ยาวกว่าซอย')],n2=[(0,1,'ห๊ะ! ใครซอยผมนะ?','ซอยผม')],n3=[(0,.36,'บรรทัดแรก...','บรรทัดแรก'),(.36,1,'หนูยังไม่เกิดเลยค่ะ','ยังไม่เกิด')],n4=[(0,.36,'ดูไอ้ด่างสิ!','ไอ้ด่าง'),(.36,1,'มันยังจ่ายสดเลย!!','จ่ายสด')],s1=[(0,.36,'เธอไปได้ปีนึงแล้ว','ปีนึง'),(.36,1,'แต่ทุกเช้า ผมยังชงกาแฟสองแก้ว','สองแก้ว')],s2=[(0,.33,'แก้วนึงของผม',''),(.33,1,'อีกแก้ว... ผมก็ยังไม่กล้าเท','ไม่กล้าเท')],h1=[(0,1,'ผมอยู่ในห้องคนเดียว','คนเดียว')],h2=[(0,.48,'แต่กล้องหน้าห้อง',''),(.48,1,'เห็น "ผม" กำลังไขกุญแจเข้ามา','"ผม"')],h3=[])
def ttl(a,b,c): return fish.S_(f'<rect width="1080" height="1920" fill="{c}"/>'+f'<text x="540" y="900" text-anchor="middle" font-family="Kanit" font-weight="900" font-size="150" fill="#fff">{a}</text><text x="540" y="1040" text-anchor="middle" font-family="Kanit" font-weight="500" font-size="62" fill="#fff" opacity=".85">{b}</text>',W,H)
TT={};import mon
O=['c1','c2','c3','n1','n2','n3','c4','n4'];CDN=0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','g.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];t0=0;am=[];I=[];wr=lambda g:p.stdin.write(cv2.cvtColor(g,cv2.COLOR_BGR2RGB).tobytes())
def seg(n,k): am.append((t0,t0+n/F,k))
for k in O:
    if k in TT:
        n=int(1.1*F);g=np.zeros((H,W,3),np.uint8);M.put(g,TT[k]);[wr(g) for _ in range(n)];au.append(np.zeros(n*2000));am.append((t0,t0+n/F,k[0]));fx.append({'name':'swish','at':t0});t0+=n/F
    n=D[k][0];cs=[(a,b,*cap(l,q,1700 if k=='n3' else 1430,'#ffd94a' if k[0]!='s' else '#ffe3b0',96 if k[0]!='s' else 84)) for a,b,l,q in C[k]];ex=int(.9*F) if k=='n4' else 0;last=None
    for i in range(n*2+max(0,ex)):
        j=min(n-1,i//2)
        if last is None or last[0]!=j: q=cv2.imread(f'fr/{k}_{j:03d}.jpg');q=mon.grade(cv2.resize(q,(W,H),interpolation=cv2.INTER_LANCZOS4));b_=cv2.GaussianBlur(q,(0,0),1.6);q=cv2.addWeighted(q,1.45,b_,-.45,0);last=(j,q)
        g=last[1].copy();h=i/(n*2)
        if k=='c4' and i<4: g=cv2.convertScaleAbs(g,beta=70-18*i)
        for a,b,sp,y in cs:
            if a<=h<b: d=n/12;v=min(1,(h-a)*d/.12);z=1.18-.18*M.ease(v);M.put(g,sp,M.T(540,y,0,0,0,z),M.ease(v))
        if k=='h3':
            s=i/F-1.7
            for u,(sp,y) in enumerate(((CD[0],600),(CD[1],870),(CD[2],1110))):
                v=min(1,max(0,(s-u*.28)/.22))
                if v>0: M.put(g,sp,M.T(540,y,0,(1-M.ease(v))*70 if u else 0,0,1),M.ease(v))
        wr(g)
        if i in(n//2,int(n*1.6)): I.append(cv2.resize(g,(216,384)))
    x=np.load(f'v_{k}.npy') if k!='h3' else np.zeros(0);m=(n*2+max(0,ex))*2000;x=np.pad(x,(0,max(0,m-len(x))))[:m]
    if k[0]=='h': d_=int(.09*SR);x[d_:]+=.18*x[:-d_] if len(x)>d_ else 0
    au.append(x)
    if k=='c1': fx.append({'name':'pop','at':t0+.35})
    if k=='c2': fx+=[{'name':'bonk','at':t0+n/12*.45}]
    if k=='c3': fx+=[{'name':'whoosh','at':t0+.15},{'name':'swish','at':t0+.8}]
    if k=='c4': fx.append({'name':'stinger','at':t0})
    if k=='n1': fx.append({'name':'pop','at':t0+.05})
    if k=='n2': fx.append({'name':'bonk','at':t0+n/12*.86})
    if k=='n3': fx.append({'name':'ding','at':t0+.25})
    if k=='n4': fx+=[{'name':'swish','at':t0},{'name':'ding','at':t0+n/12*.80}]
    if k=='h2': fx+=[{'name':'phone_buzz','at':t0},{'name':'stinger','at':t0+n/12*.52}]
    if k=='h3': fx+=[{'name':'knock','at':t0+.05},{'name':'creak','at':t0+.9},{'name':'heartbeat','at':t0+1.6}]
    seg(m//2000,'c');t0+=m/SR
p.stdin.close();p.wait();vo=np.concatenate(au).astype(np.float32);T=len(vo)/SR
NA={'c':'beat','s':'silent','h':'room'};G=[]
for a,b,k in am:
    if G and G[-1][2]==k: G[-1][1]=b
    else: G.append([a,b,k])
def loc(a,b): return [dict(f,at=f['at']-a) for f in fx if a<=f['at']<b]
mx=sfx.mix(vo/np.abs(vo).max()*.8,[(a,b,{'shot':'r_ad','amb':NA[k],'sfx':loc(a,b)}) for a,b,k in G]);mx=render.loud(mx.astype(np.float32))
with wave.open('g.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
o='/mnt/user-data/outputs/ร้านป้าแจ๋ว ตอนเซ็นไข่.mp4';subprocess.run(['ffmpeg','-v','error','-y','-i','g.mp4','-i','g.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',o],check=True);n=(len(I)+1)//2;I+=[np.zeros_like(I[0])]*(2*n-len(I));cv2.imwrite('g.jpg',np.vstack([np.hstack(I[:n]),np.hstack(I[n:])]));print(T,os.path.getsize(o))
