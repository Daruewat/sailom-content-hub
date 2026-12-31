"""วาดการ์ตูน 3 มิติด้วยการ์ดจอ: Blender แบบพกพาแยกโฟลเดอร์ของตัวเอง ไม่ยุ่งกับระบบทำคลิปเดิม
gpu3d/job.json = {id, scenes:[ชื่อ,...], w,h,sp,fps}  ผลลัพธ์อยู่ gpu3d/out/<id>/<ฉาก>.mp4  ความคืบหน้าอยู่ gpu3d/status.json"""
import os,sys,json,time,threading,subprocess,urllib.request,hashlib,zipfile,shutil,glob
V='5.3.1';BASE='https://download.blender.org/release/Blender5.3/';ZIP=f'blender-{V}-windows-x64.zip';NT=os.name=='nt'
STOP=threading.Event();H=None;P=None
D=lambda *a:H.J('gpu3d',*a)
def stat(**k): k['at']=time.strftime('%F %T');open(D('status.json'),'w',encoding='utf-8').write(json.dumps(k,ensure_ascii=False))
def exe():
    f=glob.glob(D('blender','*',('blender.exe' if NT else 'blender')));return f[0] if f else None
def fetch():
    """โหลดจากเว็บทางการของ Blender แล้วตรวจลายเซ็นไฟล์ก่อนแตก ไม่ตรงไม่ใช้"""
    if shutil.disk_usage(D()).free<6e9: raise RuntimeError('พื้นที่ว่างไม่พอ 6 GB')
    q=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=60)
    want=[l.split()[0] for l in q(BASE+f'blender-{V}.sha256').read().decode().splitlines() if l.strip().endswith(ZIP)][0];z=D(ZIP);h=hashlib.sha256();n=0;t=0
    with q(BASE+ZIP) as r,open(z,'wb') as f:
        while True:
            b=r.read(1<<20)
            if not b: break
            f.write(b);h.update(b);n+=len(b)
            if time.time()-t>5: t=time.time();stat(state='download',mb=n>>20)
            if STOP.is_set(): return
    if h.hexdigest()!=want: os.remove(z);raise RuntimeError('ไฟล์ Blender ไม่ตรงลายเซ็น ลบทิ้งแล้ว')
    stat(state='unzip');T=D('blender.tmp');shutil.rmtree(T,ignore_errors=True)
    with zipfile.ZipFile(z) as f: f.extractall(T)
    os.replace(T,D('blender'));os.remove(z);H.say('ลง Blender เสร็จ เก็บแยกไว้ใน gpu3d')
def heat():
    try:
        import watch;g=watch.gpu();return (g or {}).get('t') if isinstance(g,dict) else (g[0] if g else None)
    except Exception: return None
def run(job):
    global P
    for w in glob.glob(D('*.whl')):
        if not os.path.isdir(D('lib','resvg_py')): zipfile.ZipFile(w).extractall(D('lib'))
    o=D('out',job['id']);os.makedirs(o,exist_ok=True);log=open(H.J('logs','gpu3d.txt'),'w',encoding='utf-8',errors='replace');env={**os.environ,'T3_LIB':D('lib'),'T3_FONTS':H.J('studio','fonts'),'PYTHONUTF8':'1'}
    P=subprocess.Popen([exe(),'-b','--factory-startup','--python-exit-code','7','--python',D('rend.py'),'--',D('job.json'),o],cwd=D(),stdout=log,stderr=subprocess.STDOUT,env=env,creationflags=(0x08000000|0x4000) if NT else 0);t0=time.time()
    while P.poll() is None:
        if STOP.wait(3) or H.BUSY.is_set():                       # คอมกำลังทำคลิป แรมไม่พอสองงาน หลบก่อนแล้วค่อยวาดต่อ
            P.terminate();P.wait();L=glob.glob(os.path.join(o,'*','*.jpg'))
            if L: os.remove(max(L,key=os.path.getmtime))          # ภาพสุดท้ายอาจเขียนไม่ครบ วาดใหม่
            stat(state='wait',id=job['id'],frames=max(0,len(L)-1));return 'wait'
        t=heat();pf=D('pause')
        if t and t>=82: open(pf,'w').write('hot')
        elif os.path.exists(pf) and (not t or t<74): os.remove(pf)
        n=len(glob.glob(os.path.join(o,'*','*.jpg')));stat(state='render',id=job['id'],frames=n,sec=round(time.time()-t0),temp=t,hold=os.path.exists(pf))
    if P.returncode: raise RuntimeError(f'Blender จบผิดปกติ {P.returncode}')
    F=shutil.which('ffmpeg') or 'ffmpeg'
    for s in job['scenes']:
        k=s['k'];d=os.path.join(o,k);n0=min(int(os.path.basename(f)[:4]) for f in glob.glob(os.path.join(d,'*.jpg')))
        subprocess.run([F,'-v','error','-y','-framerate',str(job.get('fps',24)),'-start_number',str(n0),'-i',os.path.join(d,'%04d.jpg'),'-c:v','libx264','-preset','veryfast','-crf','14','-pix_fmt','yuv420p',os.path.join(o,k+'.mp4')],check=True,creationflags=0x08000000 if NT else 0)
    stat(state='done',id=job['id'],sec=round(time.time()-t0));H.say('วาดการ์ตูน 3 มิติเสร็จ',job['id'],f'{(time.time()-t0)/60:.0f} นาที')
def tidy(now,done):
    """คืนพื้นที่: ตอนเก่าที่รวมเป็นวิดีโอรายฉากแล้ว ลบเฉพาะภาพทีละเฟรม เก็บวิดีโอไว้"""
    for i,v in done.items():
        if i==now or v!=-1: continue
        for m in glob.glob(D('out',glob.escape(i),'*.mp4')):
            if os.path.getsize(m)>10000: shutil.rmtree(m[:-4],ignore_errors=True)
def loop():
    os.makedirs(D(),exist_ok=True)
    while not STOP.wait(10):
        f=D('job.json')
        if not os.path.exists(f) or H.BUSY.is_set(): continue
        try:
            job=json.load(open(f,encoding='utf-8'));mark=D('done.json');done=json.load(open(mark)) if os.path.exists(mark) else {}
            if done.get(job['id'],0)>=3 or done.get(job['id'])==-1: continue
            try:
                if not exe(): H.say('กำลังลง Blender แยกโฟลเดอร์');fetch()
                if STOP.is_set(): return
                tidy(job['id'],done)
                H.say('เริ่มวาดการ์ตูน 3 มิติด้วยการ์ดจอ',job['id'])
                if run(job)=='wait': continue
                if STOP.is_set(): return
                done[job['id']]=-1
            except Exception as e: done[job['id']]=done.get(job['id'],0)+1;stat(state='error',id=job['id'],err=str(e)[:300]);H.say('วาด 3 มิติไม่สำเร็จ',type(e).__name__,str(e)[:160])
            json.dump(done,open(mark,'w'))
        except Exception as e: H.say('งาน 3 มิติสะดุด',type(e).__name__)
def start(h): global H;H=h;threading.Thread(target=loop,daemon=True).start()
def stop():
    STOP.set()
    if P and P.poll() is None: P.terminate()
