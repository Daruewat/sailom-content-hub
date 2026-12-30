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
 s1=[(0,.36,'เธอไปได้ปีนึงแล้ว','ปีนึง'),(.36,1,'แต่ทุกเช้า ผมยังชงกาแฟสองแก้ว','สองแก้ว')],s2=[(0,.33,'แก้วนึงของผม',''),(.33,1,'อีกแก้ว... ผมก็ยังไม่กล้าเท','ไม่กล้าเท')],h1=[(0,1,'ผมอยู่ในห้องคนเดียว','คนเดียว')],h2=[(0,.48,'แต่กล้องหน้าห้อง',''),(.48,1,'เห็น "ผม" กำลังไขกุญแจเข้ามา','"ผม"')],h3=[])
def ttl(a,b,c): return fish.S_(f'<rect width="1080" height="1920" fill="{c}"/>'+f'<text x="540" y="900" text-anchor="middle" font-family="Kanit" font-weight="900" font-size="150" fill="#fff">{a}</text><text x="540" y="1040" text-anchor="middle" font-family="Kanit" font-weight="500" font-size="62" fill="#fff" opacity=".85">{b}</text>',W,H)
TT=dict(c1=ttl('เรื่องที่ 1','ช่องตลก','#e0503a'),s1=ttl('เรื่องที่ 2','ช่องอกหัก','#2f4a78'),h1=ttl('เรื่องที่ 3','ช่องสยอง ให้คนดูเลือก','#101418'))
def row(y,n,t,c): return f'<rect x="90" y="{y}" width="900" height="200" rx="34" fill="#0c0f14" opacity=".92"/><path d="M124,{y} h130 v200 h-130 q-34,0 -34,-34 v-132 q0,-34 34,-34 Z" fill="{c}"/><text x="172" y="{y+140}" text-anchor="middle" font-family="Kanit" font-weight="900" font-size="120" fill="#10131a">{n}</text><text x="300" y="{y+126}" font-family="Kanit" font-weight="800" font-size="76" fill="#fff">{t}</text>'
CD=[fish.S_('<rect width="1080" height="1920" fill="#000" opacity=".55"/><text x="540" y="560" text-anchor="middle" font-family="Kanit" font-weight="900" font-size="112" fill="#fff">ถ้าเป็นคุณ...</text><text x="540" y="672" text-anchor="middle" font-family="Kanit" font-weight="600" font-size="66" fill="#ffd94a">จะเลือกทางไหน</text>',W,H),fish.S_(row(770,1,'เปิดประตูไปดู','#ffc83d'),W,H),fish.S_(row(1010,2,'ล็อก แล้วเงียบไว้','#6ff0b0'),W,H)]
O=['c1','c2','c3','c4','s1','s2','h1','h2','h3'];CDN=5.0
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','e.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];t0=0;am=[];I=[];wr=lambda g:p.stdin.write(cv2.cvtColor(g,cv2.COLOR_BGR2RGB).tobytes())
def seg(n,k): am.append((t0,t0+n/F,k))
for k in O:
    if k in TT:
        n=int(1.1*F);g=np.zeros((H,W,3),np.uint8);M.put(g,TT[k]);[wr(g) for _ in range(n)];au.append(np.zeros(n*2000));am.append((t0,t0+n/F,k[0]));fx.append({'name':'swish','at':t0});t0+=n/F
    n=D[k][0];cs=[(a,b,*cap(l,q,1430 if k[0]!='h' else 470,'#ffd94a' if k[0]!='s' else '#ffe3b0',96 if k[0]!='s' else 84)) for a,b,l,q in C[k]];ex=int(CDN*F)-n*2 if k=='h3' else 0;last=None
    for i in range(n*2+max(0,ex)):
        j=min(n-1,i//2)
        if last is None or last[0]!=j: q=cv2.imread(f'fr/{k}_{j:03d}.jpg');q=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC);last=(j,q)
        g=last[1].copy();h=i/(n*2)
        if k=='c4' and i<4: g=cv2.convertScaleAbs(g,beta=70-18*i)
        for a,b,sp,y in cs:
            if a<=h<b: d=n/12;v=min(1,(h-a)*d/.12);z=1.18-.18*M.ease(v) if k[0]=='c' else 1;M.put(g,sp,M.T(540,y,0,0,0,z),M.ease(v))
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
    if k=='h2': fx+=[{'name':'phone_buzz','at':t0},{'name':'stinger','at':t0+n/12*.52}]
    if k=='h3': fx+=[{'name':'knock','at':t0+.05},{'name':'creak','at':t0+.9},{'name':'heartbeat','at':t0+1.6}]
    seg(m//2000,k[0]);t0+=m/SR
p.stdin.close();p.wait();vo=np.concatenate(au).astype(np.float32);T=len(vo)/SR
def piano(d):
    y=np.zeros(int(d*SR)+SR*3);b=.62;k=0
    for ch in([57,64,69,72],[53,60,65,69],[48,55,64,67],[55,62,67,71])*4:
        for o in(0,1,2,3,2,1):
            a=int(k*b/1.5*SR);k+=1
            if a>=d*SR: break
            f=440*2**((ch[o]-69)/12);t=np.arange(int(2.6*SR))/SR;s=sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(1.5+.8*h))/h**1.7 for h in(1,2,3,4));s*=np.minimum(1,t/.006);y[a:a+len(s)]+=s[:len(y)-a]
    e=int(.13*SR);y[e:]+=.3*y[:-e];return y[:int(d*SR)]
sa=min(a for a,b,k in am if k=='s');sb=max(b for a,b,k in am if k=='s');pi=piano(sb-sa);pi=pi/np.abs(pi).max();fd=int(.6*SR);pi[-fd:]*=np.linspace(1,0,fd);mu=np.zeros(len(vo));mu[int(sa*SR):int(sa*SR)+len(pi)]=pi[:len(mu)-int(sa*SR)]
NA={'c':'beat','s':'silent','h':'room'};G=[]
for a,b,k in am:
    if G and G[-1][2]==k: G[-1][1]=b
    else: G.append([a,b,k])
def loc(a,b): return [dict(f,at=f['at']-a) for f in fx if a<=f['at']<b]
mx=sfx.mix(vo/np.abs(vo).max()*.8,[(a,b,{'shot':'r_ad','amb':NA[k],'sfx':loc(a,b)}) for a,b,k in G]);mx=np.asarray(mx,float);mx=mx[:len(mu)]+mu[:len(mx)]*.13*np.abs(mx).max();ha=int([g for g in G if g[2]=='h'][0][0]*SR);dr=np.asarray(sfx.drone(T-ha/SR),float);dr=dr[:len(mx)-ha];mx[ha:ha+len(dr)]+=dr/np.abs(dr).max()*.16*np.abs(mx).max()
mx=render.loud(mx.astype(np.float32))
with wave.open('e.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
o='/mnt/user-data/outputs/ตัวอย่าง 3 ช่องใหม่.mp4';subprocess.run(['ffmpeg','-v','error','-y','-i','e.mp4','-i','e.wav','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart',o],check=True);n=(len(I)+1)//2;I+=[np.zeros_like(I[0])]*(2*n-len(I));cv2.imwrite('e.jpg',np.vstack([np.hstack(I[:n]),np.hstack(I[n:])]));print(T,os.path.getsize(o))
