"""ช่องห้องเล็กเป๊ะ: ฉากจากวิดีโอหรือรูปที่ถ่ายเอง (shot='r_clip') ไม่มีภาพ AI
scene: want = before|problem|unbox|use|close|after  take = ลำดับแบบ (0,1,2..) ให้แต่ละแบบใช้ช่วงวิดีโอไม่ซ้ำกัน  card/price/cta = ป้ายบนภาพ
ไฟล์มาจาก FOOT_DIR เรียงตามชื่อ (มือถือตั้งชื่อตามเวลาถ่าย) ตรงกับลิสต์ถ่าย 6 ช็อต หรือมีคำใบ้ในชื่อไฟล์ เช่น ก่อน หลัง ใช้"""
import glob,json,os,shutil,subprocess
import numpy as np,cv2
import motion as M,fish
from motion import put,T,ease,D
ORDER=['before','problem','unbox','use','close','after']
HINT={'before':('ก่อน','before'),'problem':('ปัญหา','รก','problem'),'unbox':('แกะ','ประกอบ','unbox'),'use':('ใช้','use'),'close':('ใกล้','close'),'after':('หลัง','after')}
VID=('.mp4','.mov','.m4v','.3gp','.webm','.mkv');IMG=('.jpg','.jpeg','.png','.webp');FF=lambda n:shutil.which(n) or n
def files(d): return [f for f in sorted(glob.glob(os.path.join(glob.escape(d),'*')),key=lambda f:os.path.basename(f).lower()) if f.lower().endswith(VID+IMG)] if d and os.path.isdir(d) else []
def pick(L,want):
    """ไฟล์สำหรับช็อตที่ต้องการ: ชื่อไฟล์บอกชัดก่อน ไม่งั้นตามลำดับถ่าย ถ่ายไม่ครบ 6 ก็เทียบสัดส่วน (ช็อตแรก=ก่อน ช็อตท้าย=หลัง)"""
    if not L: raise RuntimeError('ยังไม่มีไฟล์ที่ถ่ายของสินค้านี้')
    h=[f for f in L if any(k in os.path.basename(f).lower() for k in HINT[want])]
    if h: return h[0]
    i=ORDER.index(want);return L[min(len(L)-1,i if len(L)>=6 else round(i*(len(L)-1)/5))]
def length(f):
    try: return float(subprocess.check_output([FF('ffprobe'),'-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',f]).decode().strip())
    except (subprocess.CalledProcessError,ValueError): return 0.
class Foot:
    """อ่านวิดีโอเป็นเฟรม 24 fps เต็มจอ ถ่ายแนวตรงกับคลิปก็เต็มจอพอดี แนวไม่ตรงใส่พื้นหลังเบลอ หมุนภาพตามที่มือถือบันทึกให้เอง"""
    def __init__(s,f,W,H,dur,take):
        s.W,s.H=W,H;s.n=-1;s.im=None;s.p=None
        if f.lower().endswith(IMG):
            from PIL import Image,ImageOps
            s.im=s.fit(np.asarray(ImageOps.exif_transpose(Image.open(f)).convert('RGB'))[...,::-1].copy());return
        L=length(f);room=max(0.,L-dur-.3);off=min(.25,L*.05) if room<=.3 else .15+(room-.15)*((take*.382)%1.);slow=max(1.,min(1.6,(dur+.1)/max(.5,L-off)))   # สั้นไปให้ช้าลงนิด ไม่วนซ้ำ
        w,h=s.size(f);pre=(f'setpts={slow:.3f}*PTS,' if slow>1.01 else '')+f'fps={M.FPS},'
        if w and abs((w/h)/(W/H)-1)<.22: o=['-vf',pre+f'scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}']
        else: o=['-filter_complex',pre+f'split[a][b];[a]scale={W//4}:{H//4}:force_original_aspect_ratio=increase,crop={W//4}:{H//4},boxblur=12:2,eq=brightness=-0.12,scale={W}:{H}[bg];[b]scale={W}:{H}:force_original_aspect_ratio=decrease:force_divisible_by=2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2']
        s.p=subprocess.Popen([FF('ffmpeg'),'-v','error','-ss',f'{off:.2f}','-i',f,'-an','-sn',*o,'-t',f'{dur+.5:.2f}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    @staticmethod
    def size(f):
        try:
            x=json.loads(subprocess.check_output([FF('ffprobe'),'-v','error','-select_streams','v:0','-show_entries','stream=width,height:stream_side_data=rotation:stream_tags=rotate','-of','json',f]))['streams'][0]
            r=abs(int(float(next((q['rotation'] for q in x.get('side_data_list',[]) if 'rotation' in q),x.get('tags',{}).get('rotate',0)))))%180
            return (x['height'],x['width']) if r==90 else (x['width'],x['height'])
        except Exception: return 0,0
    def fit(s,a):
        W,H=s.W,s.H;h,w=a.shape[:2];cover=abs((w/h)/(W/H)-1)<.22;k=max(W/w,H/h) if cover else min(W/w,H/h)
        b=cv2.resize(a,(max(1,round(w*k)),max(1,round(h*k))),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
        if cover: y,x=(b.shape[0]-H)//2,(b.shape[1]-W)//2;return b[y:y+H,x:x+W].copy()
        q=max(W/w,H/h)/4;g=cv2.resize(a,(max(W//4,round(w*q)),max(H//4,round(h*q))));gy,gx=(g.shape[0]-H//4)//2,(g.shape[1]-W//4)//2
        o=cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(g[gy:gy+H//4,gx:gx+W//4],(0,0),12),(W,H)),alpha=.7);y,x=(H-b.shape[0])//2,(W-b.shape[1])//2;o[y:y+b.shape[0],x:x+b.shape[1]]=b;return o
    def at(s,n):
        if s.p is None: return s.im
        while s.n<n:
            b=s.p.stdout.read(s.W*s.H*3)
            if len(b)<s.W*s.H*3:
                if s.im is None: raise RuntimeError('เปิดวิดีโอที่ถ่ายไม่ได้')
                s.n=n;break
            s.im=np.frombuffer(b,np.uint8).reshape(s.H,s.W,3);s.n+=1
        return s.im
    def __del__(s):
        if s.p: s.p.kill();s.p.stdout.close();s.p.wait()
def pill(t,W,H,cx,y,z,bg,fg):
    from html import escape
    from cover import tw
    t=escape(str(t));z=min(z,(W*.86-60)/max(.1,tw(t,1)));b=tw(t,z)+z*1.1
    return fish.S_(f'<rect x="{cx-b/2:.0f}" y="{y-z*1.02:.0f}" width="{b:.0f}" height="{z*1.6:.0f}" rx="{z*.42:.0f}" fill="{bg}" stroke="#fff" stroke-width="7"/><text x="{cx:.0f}" y="{y+z*.17:.0f}" font-size="{z:.0f}" text-anchor="middle" font-family="Kanit" font-weight="900" fill="{fg}">{t}</text>',W,H)
def s_clip(w,sc,dur):
    W,H=D(w);f=Foot(pick(files(os.environ.get('FOOT_DIR','')),sc.get('want','use')),W,H,dur,int(sc.get('take',0)));O=[]
    def add(k,x,y,z,bg,fg,at,bob=0):
        if sc.get(k): O.append((pill(sc[k],W,H,x,y,z,bg,fg),x,y,at,bob))
    add('card',W/2,150 if w else 330,62 if w else 66,'#0d4a43','#ffffff',.05)
    add('price',W*(.82 if w else .5),330 if w else 560,104 if w else 124,'#ff5a2c','#ffffff',.35)
    add('cta',W*(.5 if w else .42),860 if w else 1290,54 if w else 58,'#ffe11a','#10131c',.5,7)
    def draw(F,t,talk):
        F[:]=f.at(int(round(t*M.FPS)))
        for sp,x,y,a,bob in O:
            u=min(1,max(0,(t-a)/.28))
            if u: put(F,sp,T(x,y,0,bob*float(np.sin(t*6)),0,.7+.3*ease(u)+.1*float(np.sin(np.pi*u))),ease(u*1.5))
    draw.push=.03;return draw
import pics,toon,ad
SHOTS={'r_clip':s_clip,**pics.SHOTS,**toon.SHOTS,**ad.SHOTS}
