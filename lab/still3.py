import sys;sys.path.insert(0,'/tmp/t3');from sc import *
import t3,time;SP=int(sys.argv.pop(1))
for n in sys.argv[1:]:
    f,t,d,k=n.split(':');start(540,960,SP);t3._m.clear();t=float(t);globals()[f](t,float(d),float(k)) if f!='s3cam' else s3cam();q=time.time()
    if f=='s3cam': t3.S.render.resolution_x=t3.S.render.resolution_y=540;t3.S.render.filepath='/tmp/t3/camview.jpg'
    else: t3.S.render.filepath=f'/tmp/t3/st_{f}.jpg'
    bpy.ops.render.render(write_still=True);print('R',n,round(time.time()-q,1),flush=True)
