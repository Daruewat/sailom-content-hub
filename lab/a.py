import sys;sys.path.insert(0,'/tmp/t3');from cast3 import *
import t3,time
start(540,960,10);world((.75,.85,1),.75);sun((48,8,-32),3.2)
box((0,2.4,1),(12,.1,6),mat('#9fd3e8',.9,.05),None,0,0);box((0,0,-1.1),(12,9,.1),mat('#c9b48c'),None,0,0)
a=ton((-.95,0,0),.12);a.hd.set('smile',talk=.6);a.arm(-1,(-.50,-.1,.30),(-.36,-.38,.62),'hold',(math.pi*.95,0,0));a.arm(1,(.46,0,.32),(.42,-.12,.02),'open',(0,0,0));a.legs()
b=pa((.95,0,0),-.12);b.hd.set('sly',talk=0);b.arm(1,(.58,-.12,.30),(.36,-.40,.42),'fist',(math.pi*.7,0,0));b.arm(-1,(-.55,-.05,.32),(-.40,-.20,.05),'fist',(0,0,0));b.legs()
c=nat((0,1.2,.15),0);c.hd.set('cry')
cam((0,-6.2,1.0),(0,0,.55),52);t=time.time();t3.S.render.filepath='/tmp/t3/a.jpg';bpy.ops.render.render(write_still=True);print('R',time.time()-t)
