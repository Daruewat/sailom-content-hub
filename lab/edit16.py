"""ตัดต่อแนวนอน 1920x1080 (ช่องกฎข้อสุดท้าย): edit16.py <โฟลเดอร์ mp4> <ออก.mp4> <ชุด>  ภาพ 12 เฟรมต่อวินาที ซ้ำเป็น 24"""
import sys,os,json,subprocess,wave;sys.path[:0]=['/home/claude/sailom-content-hub/studio','/tmp/g3'];os.chdir('/tmp/g3')
import numpy as np,cv2,motion as M,fish,sfx,render,mon
from cover import tw
from html import escape
W,H,F,SR=1920,1080,24,48000;SRC,OUT,T=sys.argv[1:4];CF=json.load(open(f'{T}.json'));D=json.load(open(f'{T}_dur.json'));O=CF['order']
def cap(l,y=985,z0=60):
    z=min(z0,1560/tw(l,1));A=f'x="960" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="700" font-size="{z:.0f}" xml:space="preserve"';return fish.S_(f'<text {A} fill="#0a0f14" stroke="#0a0f14" stroke-width="{z*.17:.0f}" stroke-linejoin="round" opacity=".92">{escape(l)}</text><text {A} fill="#fff6e0">{escape(l)}</text>',W,H)
def big(a,b): return fish.S_(f'<text x="960" y="530" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="120" fill="#ffcf6b" stroke="#07121a" stroke-width="18" paint-order="stroke" stroke-linejoin="round">{escape(a)}</text><text x="960" y="630" text-anchor="middle" font-family="Kanit" font-weight="700" font-size="52" fill="#f4ead0" stroke="#07121a" stroke-width="9" paint-order="stroke">{escape(b)}</text>',W,H)
R0=np.random.default_rng(5)
def note(f,g,d=3.2): t=np.arange(int(d*SR))/SR;return g*(np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t/.5)+.15*np.sin(6.01*np.pi*f*t)*np.exp(-t/.25))*np.exp(-t/1.1)*np.minimum(1,t/.006)
def music(n,mood):
    """ดนตรีแต่งเอง: tense เสียงต่ำกับโน้ตห่างๆ / tender เปียโนช้าๆ"""
    y=np.zeros(n+SR*6);t=np.arange(n)/SR;ch=[(110,130.8,164.8),(98,123.5,146.8),(87.3,110,130.8),(82.4,103.8,123.5)] if mood=='tense' else [(130.8,164.8,196),(98,146.8,196),(110,164.8,220),(87.3,130.8,174.6)]
    for k in range(int(n/SR/8)+1):
        a=k*8;u=np.clip((t[int(a*SR):int((a+9)*SR)]-a)/2.5,0,1)*np.clip((a+9-t[int(a*SR):int((a+9)*SR)])/2.5,0,1)
        for f in ch[k%4]: x=t[int(a*SR):int((a+9)*SR)];y[int(a*SR):int(a*SR)+len(x)]+=(.020 if mood=='tense' else .013)*u*(np.sin(2*np.pi*f/2*x)+.5*np.sin(2*np.pi*f*1.003*x)+.25*np.sin(2*np.pi*f*.997*x))
        for j in range(3 if mood=='tense' else 7):
            b=a+(j*2.7+.4 if mood=='tense' else j*1.1+.1);f=ch[k%4][int(R0.integers(3))]*(4 if mood=='tense' else 2 if j%2 else 4);i=int(b*SR)
            if i<n: q=note(f,.022 if mood=='tense' else .034);y[i:i+len(q)]+=q[:len(y)-i]
    return y[:n]
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','medium','-crf',CF.get('crf','20'),'-maxrate','6M','-bufsize','12M','-pix_fmt','yuv420p',f'{T}_v.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];t0=0;I=[];SG=[];MU=[];TI=CF.get('title',{})
for k in O:
    n,_,p0,p1=D[k];cs=[(p0+a*(p1-p0)-.05,min(n/F,p0+b*(p1-p0)+.1),cap(l)) for a,b,l in CF['cap'].get(k,[])];cs=[(x,min(y,cs[j+1][0]) if j+1<len(cs) else y,z) for j,(x,y,z) in enumerate(cs)];v=cv2.VideoCapture(f'{SRC}/{k}.mp4');g=None;ti=big(*TI[k]) if k in TI else None;fo=CF.get('fade',{}).get(k)
    for i in range(n):
        if i%2==0 or g is None:
            ok,q=v.read()
            if ok:
                g=mon.grade(cv2.resize(q,(W,H),interpolation=cv2.INTER_LANCZOS4))
                if k in CF.get('lift',{}): g=cv2.LUT(g,((np.arange(256)/255)**(1/CF['lift'][k])*255).astype(np.uint8))
        o=g;t=i/F;on=[(a,b,sp) for a,b,sp in cs if a<=t<b]
        if on or ti is not None or fo: o=g.copy()
        if fo and t>n/F-fo: o=cv2.convertScaleAbs(o,alpha=max(0,(n/F-t)/fo))
        for a,b,sp in on: M.put(o,sp,M.T(0,0,0,0),M.ease(min(1,(t-a)/.15+.2)))
        if ti is not None: M.put(o,ti,M.T(0,0,0,0),M.ease(min(1,max(0,(t-.3)/.8)))*(M.ease(min(1,(n/F-t)/.5)) if not fo else 1))
        enc.stdin.write(o.tobytes())
        if i==int(n*.6): I.append(cv2.resize(o,(384,216)))
    au.append(np.load(f'{T}_{k}.npy')[:n*2000]);fx+=[{'name':a,'at':t0+(b if b>=0 else n/F+b)} for a,b in CF['fx'].get(k,[])];SG.append([t0,n/F,CF['amb'].get(k,'river')]);MU.append([t0,n/F,CF['music'].get(k,'')]);t0+=n/F
enc.stdin.close();enc.wait();vo=np.concatenate(au).astype(np.float32)
sfx.AMBIENCE.update(river=[(sfx.crickets,.07),(sfx.lapping,.15),(sfx.wind,.04)],dawn=[(sfx.birds,.09),(sfx.lapping,.10)],storm=[(sfx.wind,.30),(sfx.lapping,.30)],hush=[(sfx.wind,.05),(sfx.lapping,.05)])
def merge(L):
    o=[]
    for a,d,m in L:
        if o and o[-1][2]==m: o[-1][1]+=d
        else: o.append([a,d,m])
    return o
mu=np.zeros(len(vo)+SR*8)
for a,d,m in merge(MU):
    if m: x=music(int((d+1.5)*SR),m);e=np.ones(len(x));z=min(len(x)//3,int(1.8*SR));e[:z]=np.linspace(0,1,z);e[-z:]=np.linspace(1,0,z);i=int(a*SR);mu[i:i+len(x)]+=(x*e)[:len(mu)-i]
SEG=[(a,d,{'shot':'r_ad','amb':m}) for a,d,m in merge(SG)]+[(0,.001,{'shot':'r_ad','amb':'none','sfx':fx})]
vo=vo/np.abs(vo).max()*.8;mx=sfx.mix(vo+mu[:len(vo)].astype(np.float32)*1.0,SEG);mx=render.loud(mx.astype(np.float32))
with wave.open(f'{T}_a.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{T}_v.mp4','-i',f'{T}_a.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
while len(I)%8: I.append(np.zeros_like(I[0]))
cv2.imwrite('g.jpg',np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]));print(round(t0,1),'วินาที',os.path.getsize(OUT)>>20,'MB')
