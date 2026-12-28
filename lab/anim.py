import sys;A0,A1,ST,RX,RY,SP=map(int,sys.argv[1:7])
exec(open('h.py').read())
import time
D=json.load(open('drv.json'));N=len(D['open'])
pv=bpy.data.objects.new('pv',None);pv.location=PIV;col.objects.link(pv)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.type in('MESH','CURVES') and (o.name.split('.')[0] in('head','helper-upper-teeth','helper-lower-teeth','tongue','lash','hair','brows','Sphere') ): mw=o.matrix_world.copy();o.parent=pv;o.matrix_parent_inverse=pv.matrix_world.inverted();
S.render.resolution_x=RX;S.render.resolution_y=RY;S.cycles.samples=SP;S.render.use_persistent_data=True;os.makedirs('fr',exist_ok=True)
Bl=[.30,2.15,3.95]
for i in range(A0,min(A1,N),ST):
    t=i/24;op,rd,wi,g_=(D[k][i] for k in('open','round','wide','g'))
    key('mouth-open',.27*op*(1-0.35*rd));key('mouth-part-later',.25*g_*(1-rd));key('mouth-pursing',.55*rd);key('mouth-protusion',.35*rd);key('mouth-retraction',.35*wi);key('mouth-corner-puller',.16+.22*wi+(.35 if t>N/24-.6 else 0)*min(1,(t-(N/24-.6))/.3 if t>N/24-.6 else 0));key('mouth-upward-retraction',.12*op)
    bl=max(max(0,1-abs(t-b)/.10) for b in Bl);bl=min(1,bl*1.5)
    for k in('eye-left-closure','eye-right-closure'): key(k,bl)
    em=max(0,math.sin((t-.5)*2.4))*g_
    for k in('eyebrows-left-up','eyebrows-right-up'): key(k,.5*em)
    for o in bpy.data.objects:
        if o.name.startswith('brows'): o.delta_location=(0,0,.028*em)
    pv.rotation_euler=(math.radians(1.6*math.sin(t*2.3)+2.2*math.sin(t*4.7+1)*g_),math.radians(2.6*math.sin(t*1.35+.4)),math.radians(5.5*math.sin(t*1.05-.5)+1.5*math.sin(t*3.1)))
    for o in EY: o.rotation_euler=(math.radians(-1.6*math.sin(t*2.3)),0,math.radians(-5*math.sin(t*1.05-.5)+1.2*math.sin(t*7)))
    co_.location.x=.25+.05*math.sin(t*1.7);S.render.filepath=f'/tmp/h3/fr/{i:04d}.png';q=time.time();bpy.ops.render.render(write_still=True);print('FR',i,round(time.time()-q,1),flush=True)
