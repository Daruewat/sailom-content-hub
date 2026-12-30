import sys;sys.path.insert(0,'/tmp/t3');from sc import *
import t3,time,json
D=json.load(open('dur.json'));os.makedirs('fr',exist_ok=True)
for f in sys.argv[1:]:
    n,E_=D[f]
    for i in range(n):
        o=f'/tmp/t3/fr/{f}_{i:03d}.jpg'
        if os.path.exists(o): continue
        start(540,960,3);t3._m.clear();globals()[f](i/12,n/12,E_[i]);t3.S.render.filepath=o;bpy.ops.render.render(write_still=True);print('FR',f,i,n,flush=True)
        if i%12==11: bpy.data.orphans_purge(do_recursive=True)
