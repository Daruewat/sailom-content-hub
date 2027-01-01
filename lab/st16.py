import sys,json,subprocess,cv2,glob,numpy as np,shutil,os
mod=os.environ.get('MOD','lr1');L=[dict(k=a.split(':')[0],n=int(float(a.split(':')[2])*12),only=[int(float(a.split(':')[1])*12)],e=[.6]*400) for a in sys.argv[1:]];shutil.rmtree('/tmp/g3/o',ignore_errors=True)
json.dump(dict(id='t',scenes=L,mod=mod,w=480,h=270,sp=5,fps=12),open('/tmp/g3/j.json','w'));r=subprocess.run(['python3','rend.py','--','/tmp/g3/j.json','/tmp/g3/o'],capture_output=True,text=True,cwd='/tmp/g3');print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'rror' in l or 'line' in l)[-1500:])
I=[]
for x in L:
    f=glob.glob(f"/tmp/g3/o/{x['k']}/*.jpg");g=cv2.imread(f[0]) if f else np.zeros((270,480,3),np.uint8);cv2.putText(g,x['k'],(8,26),0,.8,(0,255,255),2);I.append(g)
while len(I)%4: I.append(I[0]*0)
cv2.imwrite('/tmp/g3/m.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]))
