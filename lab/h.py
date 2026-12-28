import bpy,numpy as np,math,sys,random,json,os
from mathutils import Vector,Matrix
R='/tmp/mhm/makehuman-master/makehuman/data/';T=R+'targets/'
# ---------- mesh
V=[];UV=[];F=[];g=''
for l in open(R+'3dobjs/base.obj'):
    p=l.split()
    if not p: continue
    if p[0]=='v': V.append([float(x) for x in p[1:4]])
    elif p[0]=='vt': UV.append([float(x) for x in p[1:3]])
    elif p[0]=='g': g=p[1]
    elif p[0]=='f': F.append((g,[int(x.split('/')[0])-1 for x in p[1:]],[int(x.split('/')[1])-1 for x in p[1:]]))
V=np.array(V);B=V.copy()
def tg(n):
    d=np.zeros_like(V)
    for l in open(T+n+'.target'):
        if l[0]=='#' or not l.strip(): continue
        a=l.split();d[int(a[0])]=[float(x) for x in a[1:4]]
    return d
def ad(n,w=1.): 
    global V;V=V+tg(n)*w
ad('macrodetails/asian-female-young');ad('macrodetails/universal-female-young-averagemuscle-averageweight',.55);ad('macrodetails/universal-female-young-minmuscle-minweight',.45)
for n,w in json.load(open('face.json')).items(): ad(n,w)
E_={k:tg('expression/units/asian/'+k) for k in('mouth-open','mouth-part-later','mouth-pursing','mouth-protusion','mouth-corner-puller','mouth-retraction','mouth-upward-retraction','mouth-eversion','eye-left-closure','eye-right-closure','eye-left-slit','eye-right-slit','eyebrows-left-up','eyebrows-right-up','eyebrows-left-inner-up','eyebrows-right-inner-up')}
def ups(a): return np.stack([a[:,0],-a[:,2],a[:,1]],1)          # y ขึ้น -> z ขึ้น หน้าไป -y
low=sum(np.linalg.norm(tg('mouth/'+n),axis=1) for n in('mouth-lowerlip-volume-incr',));upp=np.linalg.norm(tg('mouth/mouth-upperlip-volume-incr'),axis=1)
lip=np.clip(low/low.max()*1.6,0,1)+np.clip(upp/upp.max()*1.6,0,1);lip=np.clip(lip,0,1)
brow=np.linalg.norm(tg('eyebrows/eyebrows-trans-up'),axis=1)
P=ups(V)
grp={}
for g,f,u in F: grp.setdefault(g,[]).append((f,u))
def vs(g): return sorted({i for f,_ in grp[g] for i in f})
eyeL,eyeR=P[vs('helper-l-eye')],P[vs('helper-r-eye')];cL,cR=(eyeL.max(0)+eyeL.min(0))/2,(eyeR.max(0)+eyeR.min(0))/2;rE=(eyeL[:,2].max()-eyeL[:,2].min())/2
headc=(cL+cR)/2;top=P[[i for f,_ in grp['body'] for i in f]][:,2].max()
if __name__=='__main__': print('eyes',cL,cR,rE,'top',top)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;col=S.collection
def mesh(name,gs,keep=None,shape=True):
    fs=[(f,u) for g in gs for f,u in grp[g] if keep is None or keep(P[f].mean(0))];ids=sorted({i for f,_ in fs for i in f});mp={i:k for k,i in enumerate(ids)}
    m=bpy.data.meshes.new(name);m.from_pydata([tuple(P[i]) for i in ids],[],[[mp[i] for i in f] for f,_ in fs]);uvl=m.uv_layers.new(name='UV');k=0
    for f,u in fs:
        for q in u: uvl.data[k].uv=UV[q];k+=1
    for p in m.polygons: p.use_smooth=True
    o=bpy.data.objects.new(name,m);col.objects.link(o);o['ids']=ids
    if shape:
        o.shape_key_add(name='Basis')
        for n,d in E_.items():
            dd=ups(d)[ids]
            if np.abs(dd).max()>1e-5: kb=o.shape_key_add(name=n);kb.slider_max=1.5;kb.value=0;kb.data.foreach_set('co',(P[ids]+dd).ravel())
    return o,np.array(ids)
def attr(o,name,v): a=o.data.attributes.new(name,'FLOAT','POINT');a.data.foreach_set('value',np.asarray(v,np.float32))
zc=headc[2]-3.6
head,hi=mesh('head',['body'],lambda c:c[2]>headc[2]-1.95 and abs(c[0])<(1.15 if c[2]>headc[2]-1.15 else .62))
attr(head,'lip',lip[hi])
q=P[hi];fr=np.clip((-(q[:,1]-headc[1]))*3,0,1)
def gs(x,y,z,s): return np.exp(-(((q[:,0]-x)/s)**2+((q[:,2]-z)/s)**2))*fr
ed=cL[0]
mouthz=q[lip[hi]>.5][:,2].mean();print('mouthz',mouthz,'eye z',cL[2],'x',ed)
attr(head,'blush',np.clip(gs(ed*1.35,0,(cL[2]*.42+mouthz*.58)+.02,.17)+gs(-ed*1.35,0,(cL[2]*.42+mouthz*.58)+.02,.17)+.5*gs(0,0,cL[2]*.4+mouthz*.6,.12),0,1))
attr(head,'lid',np.clip(sum(np.exp(-(((q[:,0]-c[0])/.17)**2+((q[:,2]-c[2]-.045)/.085)**2)) for c in(cL,cR))*fr,0,1))
dq=q-np.array([0,headc[1]+.92,headc[2]+.30]);dq/=np.linalg.norm(dq,axis=1)[:,None];azq=np.abs(np.arctan2(dq[:,0],-dq[:,1]));elq=np.arcsin(dq[:,2]);HQ=json.load(open('hair.json'));lm_=np.where(azq<.75,HQ['hairline'],HQ['hairline']-(azq-.75)*HQ['side'])
attr(head,'scalp',np.clip((elq-lm_+.05)/.10,0,1))
sub=head.modifiers.new('s','SUBSURF');sub.levels=2;sub.render_levels=2
# ---------- materials
def mat(name): m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes.get('Principled BSDF');return m,n,b
m,n,b=mat('skin');N=n.nodes;L=n.links
def nd(t,**k):
    x=N.new(t)
    for a,v in k.items(): setattr(x,a,v)
    return x
def at(name): x=nd('ShaderNodeAttribute');x.attribute_name=name;return x.outputs['Fac']
co=nd('ShaderNodeTexCoord').outputs['Object']
def noise(sc,det=4,ro=.6): x=nd('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;x.inputs['Roughness'].default_value=ro;L.new(co,x.inputs['Vector']);return x.outputs[0]
def mix(f,a,c,amt=1.):
    x=nd('ShaderNodeMix',data_type='RGBA');mm=nd('ShaderNodeMath',operation='MULTIPLY');mm.inputs[1].default_value=amt
    if isinstance(f,(int,float)): mm.inputs[0].default_value=f
    else: L.new(f,mm.inputs[0])
    L.new(mm.outputs[0],x.inputs[0])
    for v,i in((a,6),(c,7)):
        if isinstance(v,tuple): x.inputs[i].default_value=(*v,1)
        else: L.new(v,x.inputs[i])
    return x.outputs[2]
def ramp(f,a,c): x=nd('ShaderNodeMapRange');x.inputs['From Min'].default_value=a;x.inputs['From Max'].default_value=c;L.new(f,x.inputs[0]);return x.outputs[0]
base=mix(ramp(noise(3.5),.35,.7),(.56,.31,.195),(.66,.395,.265));base=mix(ramp(noise(26,5),.5,.78),base,(.55,.27,.18),.30);base=mix(ramp(noise(75,2),.66,.74),base,(.36,.17,.10),.22)
base=mix(at('blush'),base,(.74,.24,.19),.55);base=mix(at('lid'),base,(.33,.14,.10),.5);base=mix(at('lip'),base,(.46,.095,.095),.8);base=mix(at('scalp'),base,(.035,.020,.014),.9);L.new(base,b.inputs['Base Color'])
b.inputs['Subsurface Weight'].default_value=.16;b.inputs['Subsurface Radius'].default_value=(1,.32,.16);b.inputs['Subsurface Scale'].default_value=.035
rg=nd('ShaderNodeMix',data_type='FLOAT');L.new(at('lip'),rg.inputs[0]);rg.inputs[2].default_value=.40;rg.inputs[3].default_value=.27;L.new(rg.outputs[0],b.inputs['Roughness']);b.inputs['Specular IOR Level'].default_value=.42
vo=nd('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=62;L.new(co,vo.inputs['Vector']);b1=nd('ShaderNodeBump');b1.inputs['Strength'].default_value=.28;b1.inputs['Distance'].default_value=.006;L.new(vo.outputs[0],b1.inputs['Height'])
b2=nd('ShaderNodeBump');b2.inputs['Strength'].default_value=.2;b2.inputs['Distance'].default_value=.01;L.new(noise(38,6),b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal']);head.data.materials.append(m)
def simple(name,c,r,**k):
    m,n,b=mat(name);b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
for g,c in(('helper-upper-teeth',(.80,.76,.68)),('helper-lower-teeth',(.76,.71,.62))): o,_=mesh(g,[g]);o.data.materials.append(simple(g,c,.18,Subsurface_Weight=.15,Subsurface_Scale=.02));o.modifiers.new('s','SUBSURF').render_levels=1
o,_=mesh('tongue',['helper-tongue']);o.data.materials.append(simple('tongue',(.45,.13,.12),.3,Subsurface_Weight=.2,Subsurface_Scale=.04));o.modifiers.new('s','SUBSURF').render_levels=1
# ---------- eyes
m,n,b=mat('eye');N=n.nodes;L=n.links;co=nd('ShaderNodeTexCoord').outputs['Object'];sp=nd('ShaderNodeSeparateXYZ');L.new(co,sp.inputs[0])
cx=nd('ShaderNodeCombineXYZ');L.new(sp.outputs[0],cx.inputs[0]);L.new(sp.outputs[2],cx.inputs[1]);ln=nd('ShaderNodeVectorMath',operation='LENGTH');L.new(cx.outputs[0],ln.inputs[0]);rad=ln.outputs['Value']
an=nd('ShaderNodeMath',operation='ARCTAN2');L.new(sp.outputs[2],an.inputs[0]);L.new(sp.outputs[0],an.inputs[1]);cm=nd('ShaderNodeCombineXYZ');L.new(an.outputs[0],cm.inputs[0]);L.new(rad,cm.inputs[1])
fi=nd('ShaderNodeTexNoise');fi.inputs['Scale'].default_value=9;fi.inputs['Detail'].default_value=5;L.new(cm.outputs[0],fi.inputs['Vector'])
iris=mix(ramp(fi.outputs[0],.35,.68),(.040,.015,.006),(.23,.095,.032));iris=mix(ramp(rad,.36,.50),iris,(.008,.004,.003),.9);iris=mix(ramp(rad,.215,.185),iris,(.001,.001,.001))
scl=mix(ramp(noise(5,6),.52,.72),(.90,.88,.86),(.74,.52,.47),.35);c=mix(ramp(rad,.475,.535),iris,scl);L.new(c,b.inputs['Base Color']);b.inputs['Roughness'].default_value=.32;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.02;b.inputs['Subsurface Weight'].default_value=.08;b.inputs['Subsurface Scale'].default_value=.03
EY=[]
for c_ in(cL,cR):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=tuple(c_));o=bpy.context.object;bpy.ops.object.shade_smooth();o.scale=(rE*.985,)*3;o.data.materials.append(m);EY.append(o)
# ---------- hair (เส้นจริง)
rnd=random.Random(3);npr=np.random.default_rng(3)
from mathutils.bvhtree import BVHTree
hb=BVHTree.FromPolygons([tuple(p) for p in P[hi]],[tuple(p.vertices) for p in head.data.polygons])
hc=np.array([0,headc[1]+.92,headc[2]+.30])          # กลางกะโหลก
def curves(name,paths,r0,r1,mt):
    cu=bpy.data.hair_curves.new(name);cu.add_curves([len(p) for p in paths]);pts=np.concatenate(paths);cu.points.foreach_set('position',pts.astype(np.float32).ravel())
    ra=np.concatenate([np.linspace(r0,r1,len(p)) for p in paths]);a=cu.attributes.get('radius') or cu.attributes.new('radius','FLOAT','POINT');a.data.foreach_set('value',ra.astype(np.float32));o=bpy.data.objects.new(name,cu);cu.materials.append(mt);col.objects.link(o);return o
hm=bpy.data.materials.new('hair');hm.use_nodes=True;nt=hm.node_tree;nt.nodes.clear();out=nt.nodes.new('ShaderNodeOutputMaterial');hs=nt.nodes.new('ShaderNodeBsdfHairPrincipled');hs.parametrization='MELANIN';hs.inputs['Melanin'].default_value=.93;hs.inputs['Melanin Redness'].default_value=.45;hs.inputs['Roughness'].default_value=.28;hs.inputs['Radial Roughness'].default_value=.38;hs.inputs['Random Roughness'].default_value=.25
if 'Random Color' in hs.inputs: hs.inputs['Random Color'].default_value=.18
nt.links.new(hs.outputs[0],out.inputs[0])
HP=json.load(open('hair.json'));paths=[]
def surf(d):
    loc,no,_,_=hb.ray_cast(Vector(hc)+Vector(d)*6,-Vector(d));return np.array(loc) if loc else None
endz=mouthz-HP['len'];NH=int(HP['n'])
while len(paths)<NH:
    # จุดราก สุ่มบนหนังศีรษะ
    v=npr.normal(size=3);v/=np.linalg.norm(v)
    az=math.atan2(v[0],-v[1]);el=math.asin(v[2]);front=abs(az)
    lim=HP['hairline'] if front<.75 else HP['hairline']-(front-.75)*HP['side'] if front<1.55 else -.35
    if el<lim+.05*npr.normal(): continue
    p=surf(v)
    if p is None: continue
    s=1 if p[0]>HP['part']+.02*npr.normal() else -1
    lay=npr.random();off=.03+.16*lay*HP['vol'];x=[p.copy()];cur=p.copy();rr=npr.normal(size=3)*.05;clump=math.sin(az*23+el*9)*.03
    side=np.array([s*1.,.10+.35*max(0,v[1]),-.25]);
    for k in range(60):
        r=cur-hc;rn=r/np.linalg.norm(r)
        dirv=np.array([s*1.0*max(0,rn[2]-.05),.16*(1 if cur[1]>headc[1]+.2 else -.02),-1.0*(1.15-max(0,rn[2]))])+rr
        dirv-=rn*max(-9,np.dot(dirv,rn)) if np.dot(dirv,rn)<0 else 0
        dirv/=np.linalg.norm(dirv);cur=cur+dirv*.075
        # ไม่ให้ทะลุหัว ดันออกตามผิว
        loc,no,_,dist=hb.find_nearest(Vector(cur))
        if loc is not None:
            dd=np.array(Vector(cur)-loc);sd=np.dot(dd,np.array(no));want=off*min(1,(k+1)/9)
            if sd<want: cur=np.array(loc)+np.array(no)*want
            elif cur[2]>mouthz-.1: cur=cur-np.array(no)*(sd-want)*.35
        if cur[2]<endz+.42 : t=(endz+.42-cur[2])/.42;cur[0]-=s*.030*t*HP['curl'];cur[1]-=.004*t
        x.append(cur.copy())
        if cur[2]<endz+.05*npr.normal()+.10*(cur[1]<headc[1]+.2)*0: break
    x=np.array(x)
    for _ in range(5): x[2:-1]=(x[1:-2]+2*x[2:-1]+x[3:])/4
    bad=(x[:,1]<headc[1]+.75)&(x[:,2]<cL[2]+.47)&(np.abs(x[:,0])<np.interp(x[:,2],[mouthz-.6,mouthz,cL[2],cL[2]+.47],[.50,.53,.57,.44]))
    if bad.any(): continue
    x[:,0]+=clump*np.linspace(0,1,len(x));idx=np.linspace(0,len(x)-1,16);paths.append(np.stack([np.interp(idx,np.arange(len(x)),x[:,j]) for j in range(3)],1))
for _ in range(HP['bang']):           # หน้าม้าบางๆ
    x0=npr.uniform(-.60,.60);x1=x0*1.02+npr.normal()*.02;ze=cL[2]+.235+.05*npr.random()-.10*(abs(x0)/.5)**3;zt=headc[2]+.92-.25*abs(x0);pt=[]
    for k in range(16):
        t=k/15;xx=x0*.55*(1-t)+(x1)*t;zz=zt*(1-t)+ze*t;loc,no,_,_=hb.ray_cast(Vector((xx,headc[1]-3,zz)),Vector((0,1,0)))
        if not loc: pt=None;break
        pt.append(np.array(loc)+np.array(no)*(.02+.055*math.sin(math.pi*min(1,t*1.1)*.75)))
    if pt: paths.append(np.array(pt))
hair=curves('hair',paths,.0034,.0018,hm)
# คิ้ว ขนตา
bm=bpy.data.materials.new('brow');bm.use_nodes=True;bb=bm.node_tree.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(.055,.030,.020,1);bb.inputs['Roughness'].default_value=.5
bp=[]
for s,c_ in((1,cL),(-1,cR)):
    for _ in range(230):
        t=npr.random();xx=abs(c_[0])-.155+t*.40;zz=c_[2]+HP['browz']+.040*math.sin(min(1,t/.68)*math.pi/2)-(.075*max(0,(t-.68)/.32)**1.4)+(npr.normal()*.012*(1-.6*t))
        loc,no,_,_=hb.ray_cast(Vector((s*xx,headc[1]-3,zz)),Vector((0,1,0)))
        if not loc: continue
        d=Vector((s*(.35+.9*t),0,.85-1.15*t)).normalized();ln_=.050*(1-.35*t);nn=Vector(no);bp.append(np.array([tuple(loc-nn*.002),tuple(loc+d*ln_*.5+nn*.007),tuple(loc+d*ln_+nn*.004)]))
brows=curves('brows',bp,.0017,.0005,bm)
for o_ in(brows,): pass
lm=simple('lash',(.006,.004,.004),.5)
def lash(g,cc,nn,wd,ext):
    prs=set()
    ids=vs(g);d={i:np.linalg.norm(P[i]-cc) for i in ids}
    for f,_ in grp[g]:
        k=len(f)
        for j in range(k):
            u,v=f[j],f[(j+1)%k]
            if abs(d[u]-d[v])>.022: prs.add((u,v) if d[u]<d[v] else (v,u))
    prs=sorted(prs,key=lambda t:P[t[0]][0]);n=len(prs)
    if n<3: return
    vv=[];dl={k:[] for k in E_};ff=[];U={k:ups(e) for k,e in E_.items()}
    for m_ in range(nn):
        t=npr.random()*(n-1.001);i=int(t);w=t-i;(b0,t0),(b1,t1)=prs[i],prs[i+1];jx=npr.normal()*.004;L_=ext*(.75+.4*npr.random())
        f=lambda A:(A[b0]*(1-w)+A[b1]*w,A[t0]*(1-w)+A[t1]*w)
        b_,t_=f(P);t_=b_+(t_-b_)*L_;t_=t_+np.array([jx*3,0,0]);k0=len(vv);mid=(b_+t_)/2+np.array([0,-.004,-.006]);sx=np.array([wd,0,0]);vv+=[b_-sx,b_+sx,mid+sx*.7,mid-sx*.7,t_]
        ff+=[(k0,k0+1,k0+2,k0+3),(k0+3,k0+2,k0+4)]
        for k,A in U.items(): x,y=f(A);dl[k]+=[x,x,(x+y)/2,(x+y)/2,y]
    m=bpy.data.meshes.new('lash');m.from_pydata([tuple(x) for x in vv],[],ff);o=bpy.data.objects.new('lash',m);col.objects.link(o);m.materials.append(lm);o.shape_key_add(name='Basis');vv=np.array(vv)
    for k,x in dl.items():
        x=np.array(x)
        if np.abs(x).max()>1e-5: kb=o.shape_key_add(name=k);kb.value=0;kb.slider_max=1.5;kb.data.foreach_set('co',(vv+x).astype(np.float32).ravel())
for g,cc in(('helper-l-eyelashes-1',cL),('helper-r-eyelashes-1',cR)): lash(g,cc,130,.0030,1.15)
for g,cc in(('helper-l-eyelashes-2',cL),('helper-r-eyelashes-2',cR)): lash(g,cc,45,.0014,.55)
# ---------- เสื้อนอน
gv=[];gf=[];nr,ns=46,96;nz=headc[2]-1.33
for i in range(nr):
    t=i/(nr-1);z=nz-.02-3.6*t**1.35;h=nz-z
    wx=.50+1.42*(1-math.exp(-h/.34));dy=.44+.42*(1-math.exp(-h/.55))
    for j in range(ns):
        a_=2*math.pi*j/ns;cx_,sx_=math.cos(a_),math.sin(a_);pw=.86
        X=wx*math.copysign(abs(cx_)**pw,cx_);Y=headc[1]+.98+dy*math.copysign(abs(sx_)**pw,sx_)*(1.0 if sx_<0 else .9)
        drop=.34*math.exp(-(X/.42)**2)*max(0,-sx_)*math.exp(-h/.5)+.42*(abs(X)/1.9)**1.6*math.exp(-h/1.2)*.6
        fold=.018*math.sin(X*9+z*3.1)+.012*math.sin(X*17-z*5)
        gv.append((X*(1+fold*.4),Y+fold,z-drop))
for i in range(nr-1):
    for j in range(ns): k=(j+1)%ns;gf.append((i*ns+j,i*ns+k,(i+1)*ns+k,(i+1)*ns+j))
m_=bpy.data.meshes.new('cloth');m_.from_pydata(gv,[],gf);cl=bpy.data.objects.new('cloth',m_);col.objects.link(cl)
for p in m_.polygons: p.use_smooth=True
x=cl.modifiers.new('s','SUBSURF');x.levels=x.render_levels=1;x=cl.modifiers.new('t','SOLIDIFY');x.thickness=.045;x.offset=1
# ปก
COL=[]
for s_ in(1,-1):
    vv=[];ff=[];M_=26
    for i in range(M_):
        t=i/(M_-1);a_=math.pi*(-.5+(.03+.92*t)*s_*1.0);X=.56*math.cos(a_);Y=headc[1]+.98+.50*math.sin(a_);z0=nz+.07-.40*math.exp(-(X/.34)**2)*max(0,-math.sin(a_))
        wd_=.34*(1-.45*t);o_=np.array([math.cos(a_)*.85,math.sin(a_)*.62,0]);
        for w,dz in((0,.03),(.35,.07),(.7,-.05),(1,-.20)): q_=np.array([X,Y,z0+dz])+o_*wd_*w;vv.append(tuple(q_))
    for i in range(M_-1):
        for j in range(3): k=i*4+j;ff.append((k,k+1,k+5,k+4))
    m_=bpy.data.meshes.new('col');m_.from_pydata(vv,[],ff);o=bpy.data.objects.new('col',m_);col.objects.link(o)
    for p in m_.polygons: p.use_smooth=True
    x=o.modifiers.new('s','SUBSURF');x.render_levels=2;x=o.modifiers.new('t','SOLIDIFY');x.thickness=.035;COL.append(o)
import cairosvg
bear='<g fill="#a9764f"><circle cx="-17" cy="-24" r="9"/><circle cx="17" cy="-24" r="9"/><circle cx="0" cy="-12" r="21"/><ellipse cx="0" cy="24" rx="19" ry="22"/><circle cx="-20" cy="16" r="8"/><circle cx="20" cy="16" r="8"/><circle cx="-12" cy="44" r="9"/><circle cx="12" cy="44" r="9"/></g><ellipse cx="0" cy="-5" rx="9" ry="7" fill="#dcb890"/><circle cx="-8" cy="-15" r="2.6" fill="#3a241a"/><circle cx="8" cy="-15" r="2.6" fill="#3a241a"/><circle cx="0" cy="-8" r="3" fill="#3a241a"/>'
rr=random.Random(5);cairosvg.svg2png(bytestring=('<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024"><rect width="1024" height="1024" fill="#efe4cf"/>'+''.join(f'<g transform="translate({(i%4)*256+128+(64 if (i//4)%2 else -64)},{(i//4)*256+128}) rotate({rr.randint(-28,28)}) scale(1.05)">{bear}</g>' for i in range(16))+'</svg>').encode(),write_to='bear.png')
m,n,b=mat('cloth');N=n.nodes;L=n.links;co=nd('ShaderNodeTexCoord').outputs['Object'];mp=nd('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.62,.62,.62);mp.inputs['Rotation'].default_value=(math.pi/2,0,0);L.new(co,mp.inputs[0]);im=nd('ShaderNodeTexImage');im.image=bpy.data.images.load(os.path.abspath('bear.png'));L.new(mp.outputs[0],im.inputs[0]);L.new(im.outputs[0],b.inputs['Base Color']);b.inputs['Roughness'].default_value=.88
b1=nd('ShaderNodeBump');b1.inputs['Strength'].default_value=.5;b1.inputs['Distance'].default_value=.05;L.new(noise(2.6,3),b1.inputs['Height']);b2=nd('ShaderNodeBump');b2.inputs['Strength'].default_value=.12;b2.inputs['Distance'].default_value=.01;L.new(noise(90,2),b2.inputs['Height']);L.new(b1.outputs[0],b2.inputs['Normal']);L.new(b2.outputs[0],b.inputs['Normal']);cl.data.materials.append(m);[o.data.materials.append(m) for o in COL]
# ---------- ห้อง แสง กล้อง
def box(x,y,z,sx,sy,sz,mt): bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(sx,sy,sz);o.data.materials.append(mt);return o
hz=headc[2];wall=simple('wall',(.62,.56,.47),.9);wood=simple('wood',(.36,.20,.10),.6);green=simple('green',(.05,.13,.04),.6);white=simple('white',(.75,.72,.66),.8);dark=simple('dark',(.02,.02,.025),.3)
box(0,19,hz,60,.3,40,wall);box(-13,6,hz,.3,40,40,wall);box(-7.2,17.6,hz-6.2,5.2,1.6,6.8,wood);box(-7.2,16.9,hz-2.6,2,.8,.9,white);box(7,17.5,hz-4.6,6.5,.4,4.2,dark)
for i in range(16): a=rnd.random()*6.28;o=box(-8.6+math.cos(a)*rnd.random()*1.1,16.7,hz-1.2+rnd.random()*2.0,.42,.1,1.1,green);o.rotation_euler=(.3,rnd.uniform(-1,1),a)
em=bpy.data.materials.new('win');em.use_nodes=True;eb=em.node_tree.nodes['Principled BSDF'];eb.inputs['Emission Color'].default_value=(.93,.97,1,1);eb.inputs['Emission Strength'].default_value=3.2;box(3.6,18.7,hz+1.6,4.6,.1,7,em);box(3.6,18.6,hz+1.6,.16,.1,7,white);cur=simple('cur',(.66,.60,.50),.95);box(.9,18.4,hz+.8,1.3,.4,10,cur);box(6.6,18.4,hz+.8,1.5,.4,10,cur)
def area(x,y,z,sz,pw,c,to):
    l=bpy.data.lights.new('a','AREA');l.size=sz;l.energy=pw;l.color=c;o=bpy.data.objects.new('a',l);o.location=(x,y,z);col.objects.link(o);o.rotation_euler=(Vector(to)-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
fc=tuple(headc)
area(5.5,-7.5,hz+2.6,3.4,900,(1,.93,.84),fc);area(-7,-6,hz+.5,7,210,(.90,.95,1),fc);area(3.5,6,hz+4,2.5,420,(1,.95,.88),fc)
wd=bpy.data.worlds.new('w');S.world=wd;wd.use_nodes=True;wd.node_tree.nodes['Background'].inputs[0].default_value=(.9,.87,.82,1);wd.node_tree.nodes['Background'].inputs[1].default_value=.32
cam=bpy.data.cameras.new('c');cam.lens=88;cam.sensor_width=24;cam.sensor_fit='VERTICAL';cam.sensor_height=36;co_=bpy.data.objects.new('c',cam);col.objects.link(co_);S.camera=co_;CT=Vector((0,headc[1],headc[2]-.62));co_.location=(.25,headc[1]-11.6,headc[2]-.35);co_.rotation_euler=(CT-co_.location).to_track_quat('-Z','Y').to_euler();cam.dof.use_dof=True;cam.dof.focus_distance=(co_.location-Vector(tuple(cL))).length-.1;cam.dof.aperture_fstop=1.05
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6;S.cycles.transparent_max_bounces=8;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast' if 'AgX - High Contrast' in [x.name for x in S.view_settings.bl_rna.properties['look'].enum_items] else 'None';S.view_settings.exposure=.1
S.render.image_settings.file_format='PNG'
PIV=Vector((0,headc[1]+.75,headc[2]-1.2))
def key(k,v):
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.shape_keys and k in o.data.shape_keys.key_blocks: o.data.shape_keys.key_blocks[k].value=v
MOV=[o for o in bpy.data.objects if o.name.startswith(('hair','brows'))]
