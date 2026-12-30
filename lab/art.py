import sys;sys.path.insert(0,'/tmp/g3')
from sc import *
import t3
def go(w,h,s,f,fn): start(w,h,s);fn();t3.S.render.filepath=f;bpy.ops.render.render(write_still=True)
def arms(o,md,lk=(0,0)): o.hd.set(md,look=lk);o.legs();[o.arm(z,(z*.54,.0,.3),(z*.45,-.1,.0),'open') for z in(-1,1)]
def av():
    street();shop();p=pa((0,-.6,0),0);p.hd.set('happy',talk=.7);[p.arm(z,(z*.6,-.2,.3),(z*.46,-.45,.15),'fist',(math.pi*.5,0,0)) for z in(-1,1)];cam((0,-3.7,1.28),(0,-.6,1.16),44,None)
def bn():
    street();shop();flags(-.95,2.62)
    L=[(lung,-2.0,'smile',.12),(yai,-1.35,'neutral',.08),(ton,-.62,'happy',.05),(win,.78,'smile',-.08),(kid,1.42,'happy',-.1)]
    for f,x,m,r in L: arms(f((x,-1.05,-.47 if f is kid else -.05),r),m)
    p=pa((.08,.7,.10),0);p.hd.set('happy',talk=.6);[p.arm(z,(z*.6,-.2,.3),(z*.46,-.45,.15),'fist',(math.pi*.5,0,0)) for z in(-1,1)]
    house(-6.2,5,'#cfe3c4','#8a4b3a');house(5.6,5.5,'#f3c6b0','#4a7a8c');house(-9.5,9,'#f0d9a8','#c2553f');house(9.4,8.5,'#d8d0ea','#8a4b3a');[palm(*q) for q in((-4.2,3.6,1.1),(4.0,4.2,1.15),(-7.6,7,1.2),(7.3,6.6,1.2))];bush(-3.4,1.6,-1,.7);bush(3.3,1.4,-1,.7);bush(-5.4,2.4,-1,.9);bush(5.6,2.6,-1,.9)
    for o in list(bpy.data.objects):
        if o.type=='MESH' and max(o.dimensions)>18: o.scale.x*=2.4
    Dog((2.0,-1.3,-1.05),-.4,0,k=1.1);cam((-1.08,-9.2,1.15),(-1.08,-.4,.98),44,None)
a=sys.argv[1]
if a=='av': go(int(sys.argv[2]),int(sys.argv[2]),int(sys.argv[3]),'/tmp/g3/av.jpg',av)
else: go(int(sys.argv[2]),int(sys.argv[2])*9//16,int(sys.argv[3]),'/tmp/g3/bn.jpg',bn)
