"""เครื่องมือทำการ์ตูน 3 มิติของเราเอง: ตัวละคร สีหน้า ท่าทาง ฉาก แสง"""
import bpy,math,random,os,io,hashlib,sys
if os.environ.get('T3_LIB'): sys.path.insert(0,os.environ['T3_LIB'])
try:
    if os.environ.get('T3_LIB'): raise ImportError
    import cairosvg
except Exception: cairosvg=None;import resvg_py
from mathutils import Vector,Matrix,Euler
D=os.path.abspath('tex');os.makedirs(D,exist_ok=True)
S=None;col=None;_m={}
GPU=None
def gpu():
    global GPU
    try:
        p=bpy.context.preferences.addons['cycles'].preferences
        for t in('OPTIX','CUDA'):
            try: p.compute_device_type=t;p.refresh_devices();L=[d for d in p.devices if d.type==t]
            except Exception: L=[]
            if L:
                for d in p.devices: d.use=d.type==t
                S.cycles.device='GPU';S.cycles.denoiser='OPTIX' if t=='OPTIX' else 'OPENIMAGEDENOISE'
                if GPU is None: GPU=t;print('GPU',t,[d.name for d in L],flush=True)
                return
    except Exception as e: print('gpu',e)
    S.cycles.device='CPU';GPU=GPU or 'CPU'
def start(w=540,h=960,sp=10):
    global S,col
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;col=S.collection;S.render.engine='CYCLES';gpu();S.cycles.samples=sp;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.transparent_max_bounces=6;S.cycles.caustics_reflective=S.cycles.caustics_refractive=False
    S.render.resolution_x,S.render.resolution_y=w,h;S.render.use_persistent_data=False;S.view_settings.view_transform='Standard';_m.clear();S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=95
def world(c,s): w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def hx(c):
    if isinstance(c,tuple): return c
    c=c if len(c)==7 else '#'+''.join(x*2 for x in c[1:])
    v=[int(c[i:i+2],16)/255 for i in(1,3,5)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in v)
def mat(c,r=.75,grain=.10,em=0,sss=0,img=None,alpha=1,sp=.25,k_=None):
    k=(str(c),r,grain,em,img,alpha,k_,sss)
    if k in _m:
        try: _m[k].name;return _m[k]
        except ReferenceError: pass
    m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=r;b.inputs['Specular IOR Level'].default_value=sp
    src=None
    if img: t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img,check_existing=True);t.extension='REPEAT';src=t.outputs[0]
    if grain:                                                  # เนื้อกระดาษ/สีน้ำบางๆ
        tc=n.nodes.new('ShaderNodeTexCoord');N=n.nodes.new('ShaderNodeTexNoise');N.inputs['Scale'].default_value=5.5;N.inputs['Detail'].default_value=9;N.inputs['Roughness'].default_value=.72;n.links.new(tc.outputs['Object'],N.inputs['Vector'])
        R=n.nodes.new('ShaderNodeMapRange');R.inputs[1].default_value=.3;R.inputs[2].default_value=.7;R.inputs[3].default_value=1-grain;R.inputs[4].default_value=1+grain;n.links.new(N.outputs[0],R.inputs[0]);X=n.nodes.new('ShaderNodeVectorMath');X.operation='SCALE'
        if src: n.links.new(src,X.inputs[0])
        else: X.inputs[0].default_value=hx(c)
        n.links.new(R.outputs[0],X.inputs['Scale']);n.links.new(X.outputs[0],b.inputs['Base Color'])
    elif src: n.links.new(src,b.inputs['Base Color'])
    else: b.inputs['Base Color'].default_value=(*hx(c),1)
    if em:
        if src and c=='#000': b.inputs['Base Color'].links and n.links.remove(b.inputs['Base Color'].links[0]);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Specular IOR Level'].default_value=0
        b.inputs['Emission Strength'].default_value=em
        if src: n.links.new(src,b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value=(*hx(c),1)
    if sss: b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.05
    if k_:                                                     # นูนต่ำของผิว: ไม้ ผ้า ดิน สังกะสี
        tc=n.nodes.new('ShaderNodeTexCoord');mp=n.nodes.new('ShaderNodeMapping');n.links.new(tc.outputs['Object'],mp.inputs[0]);bp=n.nodes.new('ShaderNodeBump')
        if k_=='wood': mp.inputs['Scale'].default_value=(9,9,.9);T=n.nodes.new('ShaderNodeTexNoise');T.inputs['Scale'].default_value=2.2;T.inputs['Detail'].default_value=8;T.inputs['Distortion'].default_value=1.2;st,di=.55,.05
        elif k_=='woodx': mp.inputs['Scale'].default_value=(.9,9,9);T=n.nodes.new('ShaderNodeTexNoise');T.inputs['Scale'].default_value=2.2;T.inputs['Detail'].default_value=8;T.inputs['Distortion'].default_value=1.2;st,di=.55,.05
        elif k_=='cloth': T=n.nodes.new('ShaderNodeTexNoise');T.inputs['Scale'].default_value=5;T.inputs['Detail'].default_value=3;st,di=.35,.10
        elif k_=='dirt': T=n.nodes.new('ShaderNodeTexVoronoi');T.inputs['Scale'].default_value=5.5;st,di=.45,.08
        elif k_=='tin': mp.inputs['Scale'].default_value=(1,1,1);T=n.nodes.new('ShaderNodeTexWave');T.inputs['Scale'].default_value=3.2;st,di=.9,.10
        else: T=n.nodes.new('ShaderNodeTexNoise');T.inputs['Scale'].default_value=30;st,di=.12,.02
        n.links.new(mp.outputs[0],T.inputs['Vector']);bp.inputs['Strength'].default_value=st;bp.inputs['Distance'].default_value=di;n.links.new(T.outputs[0],bp.inputs['Height']);n.links.new(bp.outputs[0],b.inputs['Normal'])
        if k_ in('wood','woodx'):
            X=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
            if X: mr=n.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.65;mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.15;n.links.new(T.outputs[0],mr.inputs[0]);v=n.nodes.new('ShaderNodeVectorMath');v.operation='SCALE';n.links.new(X,v.inputs[0]);n.links.new(mr.outputs[0],v.inputs['Scale']);n.links.new(v.outputs[0],b.inputs['Base Color'])
    if alpha<1: b.inputs['Alpha'].default_value=alpha
    _m[k]=m;return m
_ol=None
def ink():
    global _ol
    try: _ol.name;return _ol
    except Exception: pass
    m=bpy.data.materials.new('ink');m.use_nodes=True;n=m.node_tree;n.nodes.clear();o=n.nodes.new('ShaderNodeOutputMaterial');e=n.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(.030,.016,.014,1);t=n.nodes.new('ShaderNodeBsdfTransparent');g=n.nodes.new('ShaderNodeNewGeometry');x=n.nodes.new('ShaderNodeMixShader');lp=n.nodes.new('ShaderNodeLightPath');a=n.nodes.new('ShaderNodeMath');a.operation='SUBTRACT';a.inputs[0].default_value=1;n.links.new(lp.outputs['Is Camera Ray'],a.inputs[1]);b=n.nodes.new('ShaderNodeMath');b.operation='MAXIMUM';n.links.new(g.outputs['Backfacing'],b.inputs[0]);n.links.new(a.outputs[0],b.inputs[1]);n.links.new(b.outputs[0],x.inputs[0]);n.links.new(e.outputs[0],x.inputs[1]);n.links.new(t.outputs[0],x.inputs[2]);n.links.new(x.outputs[0],o.inputs[0]);_ol=m;return m
def fin(o,m,par=None,line=.012,smooth=True,bev=0):
    o.data.materials.clear();o.data.materials.append(m)
    if smooth and hasattr(o.data,'polygons'):
        for p in o.data.polygons: p.use_smooth=True
    if bev: x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=3;x.limit_method='ANGLE'
    if line: o.data.materials.append(ink());x=o.modifiers.new('o','SOLIDIFY');x.thickness=line;x.offset=1;x.use_flip_normals=True;x.material_offset=1;x.use_rim=False
    if par: o.parent=par
    return o
def new(name,v,f,uv=None):
    m=bpy.data.meshes.new(name);m.from_pydata(v,[],f)
    if uv: l=m.uv_layers.new();[setattr(l.data[i],'uv',uv[m.loops[i].vertex_index]) for i in range(len(m.loops))]
    m.update();o=bpy.data.objects.new(name,m);col.objects.link(o);return o
def ball(p,r,m,par=None,line=.012,seg=32,shape=None):
    """ก้อนกลม r=(x,y,z) shape(ux,uy,uz)->(x,y,z) ปรับทรง"""
    r=r if isinstance(r,tuple) else (r,)*3;V=[];F=[];n=seg=int(seg*(2. if seg<30 and max(r)>.05 else 1.5 if seg<50 else 1));n+=n%2;k=n//2
    for i in range(k+1):
        a=math.pi*i/k
        for j in range(n): b=2*math.pi*j/n;u=(math.sin(a)*math.sin(b),-math.sin(a)*math.cos(b),math.cos(a));u=shape(*u) if shape else u;V.append((u[0]*r[0],u[1]*r[1],u[2]*r[2]))
    F=[(i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n) for i in range(k) for j in range(n)]
    o=new('ball',V,F);o.location=p;return fin(o,m,par,line)
def box(p,s,m,par=None,line=.012,bev=.03,rot=(0,0,0)):
    x,y,z=[a/2 for a in s];V=[(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)];uv=[((a/x+1)/2 if x else 0,(c/z+1)/2) for a,b,c in V];o=new('box',V,F,uv);o.location=p;o.rotation_euler=rot;return fin(o,m,par,line,bev>0,min(bev,min(s)*.45) if bev else 0)
def tube(P,R,m,par=None,line=.010,seg=14,cap=True):
    """ท่อเรียบผ่านจุด P รัศมี R (เลขเดียวหรือรายจุด)"""
    P=[Vector(p) for p in P];n=len(P);R=R if isinstance(R,(list,tuple)) else [R]*n;seg=seg*2 if max(R)>.03 else seg;V=[];F=[];up=None
    for i,p in enumerate(P):
        t=(P[min(n-1,i+1)]-P[max(0,i-1)]).normalized();a=(up or (Vector((1,0,0)) if abs(t.x)<.8 else Vector((0,1,0))));a=(a-t*a.dot(t)).normalized();up=a;b=t.cross(a)
        for j in range(seg): q=2*math.pi*j/seg;V.append(tuple(p+(a*math.cos(q)+b*math.sin(q))*R[i]))
    F=[(i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j) for i in range(n-1) for j in range(seg)]
    if cap: F+=[tuple(range(seg-1,-1,-1)),tuple((n-1)*seg+j for j in range(seg))]
    return fin(new('tube',V,F),m,par,line)
def bez(a,b,c,n=9): a,b,c=map(Vector,(a,b,c));return [a*(1-t)**2+b*2*t*(1-t)+c*t*t for t in(i/(n-1) for i in range(n))]
def loft(sec,m,par=None,line=.012,seg=56,uvs=1.):
    """ทรงซ้อนวงรี sec=[(z,rx,ry,cy)...]"""
    V=[];F=[];uv=[]
    for z,rx,ry,cy in sec:
        for j in range(seg+1): q=2*math.pi*j/seg;V.append((-math.sin(q)*rx,math.cos(q)*ry+cy,z));uv.append((j/seg*3*uvs,z*1.3*uvs))
    w=seg+1;F=[(i*w+j,(i+1)*w+j,(i+1)*w+j+1,i*w+j+1) for i in range(len(sec)-1) for j in range(seg)]
    return fin(new('loft',V,F,uv),m,par,line)
def empty(p=(0,0,0),par=None): o=bpy.data.objects.new('e',None);o.location=p;col.objects.link(o);o.parent=par;return o
def svg(body,w,h,name=None,vb=None):
    k=hashlib.md5((body+str((w,h,vb))).encode()).hexdigest()[:14];f=f'{D}/{name or k}.png'
    if not os.path.exists(f) or name:
      q=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}">{body}</svg>'
      if cairosvg: cairosvg.svg2png(bytestring=q.encode(),write_to=f)
      else: open(f,'wb').write(bytes(resvg_py.svg_to_bytes(svg_string=q,skip_system_fonts=True,font_dirs=[os.environ['T3_FONTS']],font_family='Kanit')))
    return f
def txt(s,x,y,z,c='#fff',st=None,sw=0,a='middle',wt=800): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Kanit" font-weight="{wt}" font-size="{z}" fill="{c}"'+(f' stroke="{st}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round"' if st else '')+f'>{s}</text>'
def sign(p,s,body,w,h,rot=(0,0,0),em=0,par=None,line=.012,back='#efe6d2'):
    """ป้าย/จอ มีรูปด้านหน้า (-y)"""
    f=svg(body,w,h);o=box(p,s,mat(back),par,line,.02,rot);x,z=s[0]/2,s[2]/2;y=-s[1]/2-.004;q=new('sign',[(-x*.97,y,-z*.97),(x*.97,y,-z*.97),(x*.97,y,z*.97),(-x*.97,y,z*.97)],[(0,1,2,3)],[(0,0),(1,0),(1,1),(0,1)]);fin(q,mat('#fff',.8,.05 if not em else 0,em,img=f),o,0);return o
def sun(rot,e,c=(1,.95,.86),ang=.03): l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=c;l.angle=ang;o=bpy.data.objects.new('s',l);o.rotation_euler=[math.radians(a) for a in rot];col.objects.link(o);return o
def lamp(p,e,c=(1,.8,.5),r=.15): l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=p;col.objects.link(o);return o
def area(p,to,e,c,z): l=bpy.data.lights.new('a','AREA');l.energy=e;l.color=c;l.size=z;o=bpy.data.objects.new('a',l);o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();col.objects.link(o);return o
def cam(p,to,lens=40,dof=None,roll=0,fs=2.0):
    o=S.camera
    if not o: c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.sensor_height=36;o=bpy.data.objects.new('c',c);col.objects.link(o);S.camera=o
    o.location=p;o.rotation_euler=(Vector(to)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.rotation_euler.rotate_axis('Z',roll);o.data.lens=lens;o.data.dof.use_dof=dof is not None
    if dof is not None: o.data.dof.focus_distance=dof;o.data.dof.aperture_fstop=fs
# ---------------- ใบหน้า: วาดใหม่ทุกเฟรม แล้วห่อบนหัว
MO={'neutral':dict(),'smile':dict(c=.8,cheek=1),'shock':dict(eye=1.32,pu=.62,br=-26,open=.75,rd=.6),'angry':dict(br=14,ba=22,eye=.92,vein=1,open=.6,teeth=1,c=-.4,lid=.18),'sly':dict(lid=.42,c=.7,ba=8,cheek=1,look=(.35,0)),'sad':dict(ba=-20,br=-6,c=-.7,lid=.20,wet=1,look=(0,.35)),'cry':dict(ba=-26,br=-8,c=-.9,lid=.34,wet=1,tear=1,open=.12,wav=1),'fear':dict(eye=1.22,pu=.5,ba=-18,br=-16,open=.22,c=-.6,sweat=1,wav=1),'tired':dict(lid=.5,ba=-6,c=-.15,bag=1),'happy':dict(shut=1,c=1,open=.5,cheek=1)}
def face(mood='neutral',talk=0,blink=0,look=None,skin='#e9b184',iris='#3a2418',brow='#1d1513',lip='#a5493c',fem=False,old=False,stache=None,bw=13,t=0,sz=1.):
    q=dict(eye=1,pu=1,br=0,ba=0,open=0,rd=0,c=.25,lid=0);q.update(MO[mood]);lx,ly=look if look else q.get('look',(0,0));o=[];E=66*sz*q['eye'];ex=104
    if q.get('cheek') or fem: o+= [f'<ellipse cx="{256+s*158}" cy="318" rx="38" ry="22" fill="#e8705f" opacity="{.42 if q.get("cheek") else .28}"/>' for s in(-1,1)]
    if q.get('bag') or old: o+=[f'<path d="M{256+s*ex-44},{318} q44,26 88,0" fill="none" stroke="#8a5236" stroke-width="6" opacity=".55" stroke-linecap="round"/>' for s in(-1,1)]
    for s in(-1,1):
        X,Y=256+s*ex,250;sh=q.get('shut') or blink>.6
        if sh: o.append(f'<path d="M{X-52},{Y+8} q52,{-44 if q.get("shut") else 30} 104,0" fill="none" stroke="#1b1210" stroke-width="13" stroke-linecap="round"/>');continue
        rx,ry=E*.86,E;px,py=X+lx*26,Y+ly*24;R=36*q['pu']*sz;cid=f'c{s+1}'
        o.append(f'<clipPath id="{cid}"><ellipse cx="{X}" cy="{Y}" rx="{rx}" ry="{ry}"/></clipPath><ellipse cx="{X}" cy="{Y}" rx="{rx}" ry="{ry}" fill="#fffdf6" stroke="#2a1a14" stroke-width="6"/><g clip-path="url(#{cid})"><circle cx="{px}" cy="{py}" r="{R}" fill="{iris}"/><circle cx="{px}" cy="{py}" r="{R*.58}" fill="#0d0807"/><circle cx="{px-R*.36}" cy="{py-R*.42}" r="{R*.32}" fill="#fff"/><circle cx="{px+R*.34}" cy="{py+R*.36}" r="{R*.16}" fill="#fff" opacity=".8"/>')
        l=max(q['lid'],blink);
        if l>0: yy=Y-ry+2*ry*l;o.append(f'<path d="M{X-rx-9},{Y-ry-12} H{X+rx+9} V{yy} Q{X},{yy+16} {X-rx-9},{yy} Z" fill="{skin}" stroke="#2a1a14" stroke-width="7"/>')
        if q.get('wet'): o.append(f'<ellipse cx="{X}" cy="{Y+ry-7}" rx="{rx*.7}" ry="9" fill="#bfe6ff" opacity=".9"/>')
        o.append('</g>')
        if fem: o.append(''.join(f'<path d="M{X+s*(rx*.72+k*9)},{Y-ry*.62+k*17} l{s*22},{-15+k*7}" stroke="#1b1210" stroke-width="8" stroke-linecap="round"/>' for k in range(3)))
        if q.get('tear'): ty=(t*150+(s+1)*40)%150;o.append(f'<path d="M{X-13},{Y+ry-4} q13,20 26,0 V{Y+ry+70+ty*.4} q-13,24 -26,0 Z" fill="#9fd8ff" opacity=".85"/>')
    for s in(-1,1):
        X=256+s*ex;Y=158+q['br'];o.append(f'<path d="M{X-54},{Y+6} Q{X},{Y-20} {X+54},{Y+6}" transform="rotate({-s*q["ba"]} {X} {Y})" fill="none" stroke="{brow}" stroke-width="{bw}" stroke-linecap="round"/>')
    if q.get('vein'): o.append('<g stroke="#d3261d" stroke-width="8" fill="none" stroke-linecap="round" transform="translate(372 78)"><path d="M0,0 q16,4 16,20 M32,0 q-4,16 10,20 M0,36 q14,-4 16,12 M34,46 q-6,-12 10,-14"/></g>')
    if q.get('sweat'): o.append(''.join(f'<path d="M{a},{b} q-13,24 0,30 q13,-6 0,-30" fill="#a9dcff" stroke="#5aa6d8" stroke-width="3"/>' for a,b in((70,150),(440,190),(92,330))))
    if old: o.append('<g fill="none" stroke="#8a5236" stroke-width="5" opacity=".6" stroke-linecap="round"><path d="M190,96 q66,-14 132,0 M206,120 q50,-10 100,0 M176,350 q-14,30 2,54 M336,350 q14,30 -2,54"/></g>')
    op=max(q['open'],talk);mw=70*(1-.45*q['rd'])*(1-.18*talk);mh=8+74*op;my=396;c=q['c']
    if op<.08:
        k=c*30;o.append(f'<path d="M{256-mw},{my-k*.3} '+(f'q{mw/2},-16 {mw*.66},0 t{mw*.66},0 t{mw*.66},0' if q.get('wav') else f'Q256,{my+k} {256+mw},{my-k*.3}')+'" fill="none" stroke="#5a2018" stroke-width="12" stroke-linecap="round"/>')
    else:
        u=-c*20;o.append(f'<clipPath id="mm"><path d="M{256-mw},{my+u} Q256,{my-mh*.35+c*8} {256+mw},{my+u} Q{256+mw*.8},{my+mh} 256,{my+mh} Q{256-mw*.8},{my+mh} {256-mw},{my+u} Z"/></clipPath><path d="M{256-mw},{my+u} Q256,{my-mh*.35+c*8} {256+mw},{my+u} Q{256+mw*.8},{my+mh} 256,{my+mh} Q{256-mw*.8},{my+mh} {256-mw},{my+u} Z" fill="#4a0f10" stroke="{lip}" stroke-width="{12 if fem else 9}"/><g clip-path="url(#mm)"><rect x="{256-mw}" y="{my-40}" width="{2*mw}" height="{40+15+ (8 if q.get("teeth") else 0)}" fill="#fffaf0"/><ellipse cx="256" cy="{my+mh}" rx="{mw*.62}" ry="{mh*.42}" fill="#e0605a"/>'+(f'<rect x="{256-mw}" y="{my+mh-15}" width="{2*mw}" height="22" fill="#fffaf0"/>' if q.get('teeth') else '')+'</g>')
    if stache: o.append(f'<path d="M256,352 q-46,-20 -84,16 q46,12 84,-4 q38,16 84,4 q-38,-36 -84,-16 Z" fill="{stache}"/>')
    return ''.join(o)
_fn=0
class Head:
    """หัวกลมรี ลายหน้าอยู่บนผิวจริง"""
    def __init__(s,par,skin,r=(.40,.38,.46),jaw=.16,**k):
        s.k=dict(k,skin=skin);s.skin=skin;s.e=empty((0,0,0),par);sh=lambda x,y,z:(x*(1-jaw*max(0,-z)**1.5+.05*max(0,z)),y*(1-.1*max(0,-z)),z);s.sh,s.r=sh,r;s.o=ball((0,0,0),r,mat(skin,.55,.07,sss=.10),s.e,.012,48,sh)
        # แผ่นหน้า แนบผิวหัวด้านหน้า
        V=[];uv=[];n=36
        for i in range(n+1):
            for j in range(n+1):
                a=(j/n-.5)*2*1.12;b=(i/n-.5)*2*1.02;u=(math.sin(a)*math.cos(b),-math.cos(a)*math.cos(b),math.sin(b));q=sh(*u);V.append((q[0]*r[0]*1.012,q[1]*r[1]*1.012,q[2]*r[2]*1.008));uv.append((j/n,i/n))
        F=[(i*(n+1)+j,i*(n+1)+j+1,(i+1)*(n+1)+j+1,(i+1)*(n+1)+j) for i in range(n) for j in range(n)];o=new('face',V,F,uv);m=bpy.data.materials.new('face');m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.5;b.inputs['Specular IOR Level'].default_value=.25;b.inputs['Subsurface Weight'].default_value=.10;b.inputs['Subsurface Radius'].default_value=(1,.35,.2);b.inputs['Subsurface Scale'].default_value=.05;s.t=N.nodes.new('ShaderNodeTexImage');s.t.extension='CLIP';N.links.new(s.t.outputs[0],b.inputs['Base Color']);N.links.new(s.t.outputs[1],b.inputs['Alpha']);s.f=fin(o,m,s.e,0);s.m=m
        ball((0,-r[1]*1.02,-.035),(.052,.055,.045),mat(skin,.5,.05,sss=.10),s.e,.007,20)
        for x in(-1,1): ball((x*r[0]*.99,.02,-.03),(.055,.075,.10),mat(skin,.55,.07,sss=.10),s.e,.010,20)
    def set(s,mood='neutral',**k):
        f=svg('<g transform="translate(0 40)">'+face(mood,**{**s.k,**k})+'</g>',512,512)
        s.t.image=bpy.data.images.load(f,check_existing=True)
def hand(par,p,rot,skin,pose='open',s=1.,side=1):
    e=empty(p,par);e.rotation_euler=rot;e.scale=(s,)*3;m=mat(skin,.55,.07,sss=.10);ball((0,0,-.055),(.058,.036,.068),m,e,.008,18)
    for i in range(4):
        x=(-.040+i*.027);c={'open':.0,'fist':1.,'hold':.65,'point':0 if i==(0 if side<0 else 3) else 1.}[pose];L=.085-.012*abs(i-1.4);a=Vector((x*1.25,0,-.105));b_=a+Vector((x*.25*(1-c),-.028*c,-L*.5*(1-.55*c)));c_=b_+Vector((x*.2*(1-c),-.045*c,-L*.5*(1-1.75*c)));tube([a,b_,c_],[.0165,.0165,.0135],m,e,.006,10);ball(tuple(c_),.0140,m,e,.006,10)
    th=side*.055;tube([(th*.8,0,-.04),(th*1.35,-.018,-.075),(th*1.25,-.03,-.105)],[.020,.018,.015],m,e,.006,10);ball((th*1.25,-.03,-.105),.0155,m,e,.006,10);return e
def limb(a,b,c,r0,r1,m,par,line=.010): return tube(bez(a,b,c,10),[r0+(r1-r0)*i/9 for i in range(10)],m,par,line)
