import sys;sys.path.insert(0,'/tmp/fm');sys.argv=['x']
import rw,numpy as np,subprocess,cv2,json
w=rw.w;SR=w.SR
def ln(i,mx,sp):
    x=w.squeeze(w.trim(w.pol(i)),mx);return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-af',f'rubberband=tempo={sp}:formant=preserved','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True).stdout,np.float32).astype(float)
z=lambda s:np.zeros(int(s*SR))
J={'p':(np.concatenate([z(.06),ln(0,.12,1.08),z(.16),ln(1,.12,1.05),z(.08)]),52),'q':(np.concatenate([z(.10),ln(2,.12,1.05),z(.08)]),264),'r':(np.concatenate([z(.06),ln(4,.12,1.08),z(.06)]),386)}
out={}
for k,(x,b) in J.items():
    n=int(len(x)/SR*24);o,sel,ae,op=rw.render(x,np.arange(b,b+n));[cv2.imwrite(f'/tmp/fm/{k}_{i:04d}.png',f) for i,f in enumerate(o)];out[k]=x;print(k,b,n,'corr',round(np.corrcoef(op,ae)[0,1],2),flush=True)
np.savez('/tmp/fm/aud2.npz',**out)
