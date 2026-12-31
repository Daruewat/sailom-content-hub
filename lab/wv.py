"""ฟังก์ชันเสียงพื้นฐานที่ au7.py ใช้"""
import numpy as np,subprocess
SR=48000
def rd(p): return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar',str(SR),'-']),np.float32).astype(float)
def env(x,h=480): n=len(x)//h;return np.sqrt((x[:n*h].reshape(-1,h)**2).mean(1)+1e-12)
def trim(x,th=.03,pad=.02):
    e=env(x);k=np.where(e>e.max()*th)[0];return x[max(0,int(k[0]*480-pad*SR)):int((k[-1]+1)*480+pad*SR)]
