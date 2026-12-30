import sys,json,subprocess
L=[dict(k=a.split(':')[0],n=int(float(a.split(':')[2])*24),only=[int(float(a.split(':')[1])*24)],e=[.5]*400) for a in sys.argv[1:]]
import shutil;shutil.rmtree('/tmp/g3/o',ignore_errors=True)
json.dump(dict(id='t',scenes=L,mod=__import__('os').environ.get('MOD'),w=360,h=640,sp=4,fps=24),open('/tmp/g3/j.json','w'));r=subprocess.run(['python3','rend.py','--','/tmp/g3/j.json','/tmp/g3/o'],capture_output=True,text=True,cwd='/tmp/g3');print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if l.startswith('FR') or 'rror' in l or 'File "/tmp' in l))
import cv2,glob,numpy as np;sys.path.insert(0,'/tmp/g3');from mon import grade
I=[grade(cv2.imread(sorted(glob.glob(f"/tmp/g3/o/{x['k']}/*.jpg"))[0])) for x in L if glob.glob(f"/tmp/g3/o/{x['k']}/*.jpg")];n=5
while len(I)%n: I.append(np.zeros_like(I[0]))
cv2.imwrite('/tmp/g3/m.jpg',np.vstack([np.hstack(I[i:i+n]) for i in range(0,len(I),n)]))
