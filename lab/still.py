import sys,json,subprocess,cv2,glob,numpy as np,shutil,os
mod,w,h,sp,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),sys.argv[5];K=sys.argv[6:];shutil.rmtree('/tmp/g3/o',ignore_errors=True)
json.dump(dict(id='t',scenes=[dict(k=k,n=48,only=[24]) for k in K],mod=mod,w=w,h=h,sp=sp,fps=24),open('/tmp/g3/j.json','w'));r=subprocess.run(['python3','rend.py','--','/tmp/g3/j.json','/tmp/g3/o'],capture_output=True,text=True,cwd='/tmp/g3');print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'FR' in l or 'rror' in l or 'line' in l)[-1500:])
for k in K:
    f=f'/tmp/g3/o/{k}/0024.jpg'
    if os.path.exists(f): shutil.copy(f,f'{out}_{k}.jpg')
I=[cv2.resize(cv2.imread(f'{out}_{k}.jpg'),(800,450)) for k in K if os.path.exists(f'{out}_{k}.jpg')]
while len(I)%2: I.append(I[0]*0)
cv2.imwrite('/tmp/g3/m.jpg',np.vstack([np.hstack(I[i:i+2]) for i in range(0,len(I),2)]))
