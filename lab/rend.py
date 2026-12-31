import sys,os,json,time
HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(HERE);sys.path.insert(0,HERE)
from sc import *
import t3
a=sys.argv[sys.argv.index('--')+1:];J=json.load(open(a[0],encoding='utf-8'));O=a[1];
if J.get('mod'): import importlib;globals().update({k:v for k,v in vars(importlib.import_module(J['mod'])).items() if not k.startswith('__')})
if J.get('ve'): sys.modules[J['mod']].VE.update(J['ve'])
F=J.get('fps',24);t0=time.time();n=0
for s in J['scenes']:
    k=s['k'];d=os.path.join(O,k);os.makedirs(d,exist_ok=True)
    for i in (s.get('only') or range(s['n'])):
        f=os.path.join(d,f'{i:04d}.jpg')
        if os.path.exists(f) and os.path.getsize(f)>2000: continue
        while os.path.exists(os.path.join(HERE,'pause')): time.sleep(3)
        start(J['w'],J['h'],J['sp']);globals()[s.get('f',k)](i/F,s['n']/F,s['e'][i] if s.get('e') else 0);t3.S.render.filepath=f;t3.S.render.image_settings.quality=94;bpy.ops.render.render(write_still=True);n+=1;print('FR',k,i,round((time.time()-t0)/n,2),flush=True)
print('ALL DONE',flush=True)
