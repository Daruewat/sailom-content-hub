import sys,os,json,subprocess,wave;sys.path[:0]=['/home/claude/sailom-content-hub/studio','/tmp/g3'];os.chdir('/tmp/g3')
import numpy as np,cv2,motion as M,fish,sfx,render,mon
from cover import tw
from html import escape
W,H,F,SR=1080,1920,24,48000;SRC=sys.argv[1];OUT=sys.argv[2];T=sys.argv[3];CF=json.load(open(f'{T}.json'))
D=json.load(open(f'{T}_dur.json'));O=CF['order'];C=CF['cap'];FX=CF['fx'];YP=CF.get('y',{})
def cap(l,k,y=1500,z0=92):
    z=min(z0,960/tw(l,1));j=l.find(k) if k else -1;q=[(l,'#fff')] if j<0 else [(l[:j],'#fff'),(k,'#ffd94a'),(l[j+len(k):],'#fff')];b=''.join(f'<tspan fill="{a}">{escape(p)}</tspan>' for p,a in q);T=f'x="540" y="{y}" text-anchor="middle" font-family="Kanit" font-weight="800" font-size="{z:.0f}" xml:space="preserve"'
    return fish.S_(f'<text {T} fill="#1a1010" stroke="#1a1010" stroke-width="{z*.2:.0f}" stroke-linejoin="round">{escape(l)}</text><text {T}>{b}</text>',W,H),y
sfx.AMBIENCE.update(crickets=[(sfx.crickets,.2),(sfx.wind,.07)],room=[(sfx.roomtone,.12),(sfx.wind,.03)])
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-an','-c:v','libx264','-preset','medium','-crf',CF.get('crf','22'),'-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p','g.mp4'],stdin=subprocess.PIPE)
au=[];fx=[];t0=0;I=[];SG=[]
for k in O:
    n,_,p0,p1=D[k];cs=[(p0+a*(p1-p0)-(.05 if not a else 0),p0+b*(p1-p0),*cap(l,q,YP.get(k,1500))) for a,b,l,q in C.get(k,[])];v=cv2.VideoCapture(f'{SRC}/{k}.mp4');last=None
    for i in range(n):
        ok,q=v.read();q=q if ok else last;last=q;g=mon.grade(cv2.resize(q,(W,H)) if q.shape[1]!=W else q);t=i/F
        if k in CF.get('lift',{}): g=cv2.LUT(g,((np.arange(256)/255)**(1/CF['lift'][k])*255).astype(np.uint8))
        if k in CF.get('flash',[]) and i<4: g=cv2.convertScaleAbs(g,beta=60-15*i)
        for a,b,sp,y in cs:
            if a<=t<b: u=min(1,(t-a)/.12+.15);M.put(g,sp,M.T(540,y,0,0,0,1.18-.18*M.ease(u)),M.ease(u))
        p.stdin.write(g.tobytes())
        if i in(int(n*.3),int(n*.85)): I.append(cv2.resize(g,(216,384)))
    au.append(np.load(f'{T}_{k}.npy')[:n*2000]);fx+=[{'name':a,'at':t0+(b if b>=0 else n/F+b)} for a,b in FX.get(k,[])];SG.append((t0,n/F,CF.get('amb',{}).get(k,'beat')));t0+=n/F
p.stdin.close();p.wait();vo=np.concatenate(au);vo=(vo+np.convolve(np.random.default_rng(1).normal(0,1,len(vo)),np.ones(24)/24,'same')*.003).astype(np.float32)
SEG=[]
for a,d,m in SG:
    if SEG and SEG[-1][2]['amb']==m: SEG[-1][1]+=d
    else: SEG.append([a,d,{'shot':'r_ad','amb':m}])
SEG.append([0,.001,{'shot':'r_ad','amb':'none','sfx':fx}]);mx=sfx.mix(vo/np.abs(vo).max()*.8,SEG);mx=render.loud(mx.astype(np.float32))
with wave.open('g.wav','wb') as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(mx,-1,1)*32000).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-v','error','-y','-i','g.mp4','-i','g.wav','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
while len(I)%8: I.append(np.zeros_like(I[0]))
cv2.imwrite('g.jpg',np.vstack([np.hstack(I[i:i+8]) for i in range(0,len(I),8)]));print(t0,os.path.getsize(OUT)>>20,'MB')
