import cv2,numpy as np,sys
def grade(g,k='c'):
    f=g.astype(np.float32)/255;b=cv2.resize(f,(135,240),interpolation=cv2.INTER_AREA);b=np.clip(b-.72,0,1)*2.2;b=cv2.resize(cv2.GaussianBlur(b,(0,0),7),(g.shape[1],g.shape[0]));f=f+b*(.30 if k=='c' else .45);f=np.clip(f,0,1);s=f*f*(3-2*f);f=f*(.62)+s*.38
    h,w=g.shape[:2];y,x=np.ogrid[-1:1:h*1j,-1:1:w*1j];v=1-.17*np.clip((x*x*.7+y*y*.8)-.35,0,1);f*=v[...,None].astype(np.float32);l=f.mean(2,keepdims=True);f=l+(f-l)*1.08
    if k=='c': f*=np.array([.96,1.0,1.03],np.float32)
    return (np.clip(f,0,1)*255).astype(np.uint8)
if __name__=='__main__': cv2.imwrite('/tmp/t3/m1.jpg',np.hstack([cv2.resize(grade(cv2.imread(f'/tmp/t3/st_{k}.jpg'),k[0] if k[0] in 'sh' else 'c'),(400,711),interpolation=cv2.INTER_AREA) for k in sys.argv[1:]]))
