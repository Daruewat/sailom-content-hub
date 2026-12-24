"""สองงานเงียบๆ ของคอม: ย่อคลิปที่เสร็จแล้วส่งเข้าฐานข้อมูลส่วนตัว ให้เปิดดูในเว็บได้จากทุกเครื่อง และสำรองงานออกนอกโฟลเดอร์นี้
ไม่สำรองรหัสหรือสิทธิ์ใดๆ (cache/*.bin คีย์ AI) ไฟล์เสียงต้นแบบขึ้น OneDrive เฉพาะเมื่อเจ้าของเปิดในเว็บ ลบไฟล์เฉพาะงานที่เจ้าของกดลบในเว็บ"""
import glob,json,os,re,shutil,subprocess,threading,time,urllib.error
STEP=float(os.environ.get('KEEP_STEP',60));EVERY=6*3600;PART=900_000;STOP=threading.Event();WAKE=threading.Event();H=None;_b=0;CAP=3_000_000_000;FULL=90_000_000;_bad={}
def ff(n): return shutil.which(n) or n
LOW={'creationflags':0x4000} if os.name=='nt' else {}              # ให้งานทำคลิปได้ใช้เครื่องก่อน
# ---------- คลิปตัวอย่าง ----------
def shrink(v,o,tall):
    for crf in(31,36,41):
        subprocess.run([ff('ffmpeg'),'-v','error','-y','-i',v,'-vf',f'scale=-2:{640 if tall else 360}','-r','15','-c:v','libx264','-preset','slow','-crf',str(crf),'-pix_fmt','yuv420p','-threads','2','-c:a','aac','-b:a','40k','-ac','1','-movflags','+faststart',o],check=True,capture_output=True,**LOW)
        if os.path.getsize(o)<9_000_000: return
def drop(i,a,b,k='pv'):
    for n in range(a,b):
        try: H.api('DELETE',f'/items/~{k}-{i}-{n}')
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
def previews(now=None):
    now=now or time.time()
    r=H.api('POST',':runQuery',{'structuredQuery':{**H.pick(['stage','title','clip.state','pv','postedAt','dl']),'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'clip.state'},'op':'EQUAL','value':H.enc('done')}},'limit':200}})
    for i,it in (H.doc(x['document']) for x in r if 'document' in x):
        pv=it.get('pv') or {};d=it.get('dl') or {}
        if d.get('n') and now*1000-(d.get('at') or 0)>2*864e5: drop(i,0,d['n'],'dl');H.patch(i,{'dl':{'n':0,'at':d['at']}})
        if it.get('stage')=='posted':
            if pv.get('n') and now*1000-(it.get('postedAt') or 0)>3*864e5: drop(i,0,pv['n']);H.patch(i,{'pv':{'n':0,'t':pv.get('t',0)}})
            continue
        o=H.home(i);v=o and next(iter(glob.glob(glob.escape(o)+'/* แนวตั้ง.mp4')+glob.glob(glob.escape(o)+'/* แนวนอน.mp4')),None)
        if not v: continue
        t=int(os.path.getmtime(v))
        if pv.get('t')==t or _bad.get(i)==t: continue
        T=H.J('cache','pv.mp4')
        try: shrink(v,T,' แนวตั้ง' in v)
        except (OSError,subprocess.SubprocessError) as e: _bad[i]=t;H.say('ย่อคลิปตัวอย่างไม่ได้',it.get('title'),type(e).__name__);continue
        b=open(T,'rb').read();n=-(-len(b)//PART)
        for k in range(n): H.patch(f'~pv-{i}-{k}',{'kind':'pv','b':b[k*PART:(k+1)*PART]},exists=None)
        drop(i,n,pv.get('n') or 0);H.patch(i,{'pv':{'n':n,'t':t,'kb':len(b)//1024}});os.remove(T);H.say('ส่งคลิปให้ดูในเว็บแล้ว',it.get('title'),f'{len(b)/1e6:.1f} MB');return True
# ---------- ไฟล์ตัวเต็มลงมือถือ ----------
_sent={}
def full(ask,now=None):
    """เจ้าของกดขอจากเว็บ: ส่งไฟล์จริงขึ้นเป็นชิ้น เก็บไว้ 2 วันแล้วลบเอง"""
    now=now or time.time()
    for i,t in (ask or {}).items():
        if not re.fullmatch(r'[\w-]{1,80}',str(i)) or not isinstance(t,(int,float)) or now*1000-t>864e5 or _sent.get(i,0)>=t: continue
        try: it=H.doc(H.api('GET','/items/'+i))[1]
        except urllib.error.HTTPError as e:
            if e.code==404: _sent[i]=t;continue
            raise
        d=it.get('dl') or {}
        if (d.get('at') or 0)>=t: _sent[i]=t;continue
        p=it.get('plats') or [];wide='YouTube คลิปยาว' in p and not any(x!='YouTube คลิปยาว' for x in p);o=H.home(i)
        v=o and next(iter(glob.glob(glob.escape(o)+f'/* แนว{"นอน" if wide else "ตั้ง"}.mp4')+glob.glob(glob.escape(o)+'/* แนว*.mp4')),None);err='' if v else 'ไม่พบไฟล์คลิปในคอม'
        if v and os.path.getsize(v)>FULL: err='ไฟล์ใหญ่เกินส่งผ่านเว็บ เปิดจากคอมแทน'
        if err: H.patch(i,{'dl':{'n':0,'err':err,'at':int(now*1000)}});drop(i,0,d.get('n') or 0,'dl');_sent[i]=t;continue
        b=open(v,'rb').read();n=-(-len(b)//PART)
        for k in range(n): H.patch(f'~dl-{i}-{k}',{'kind':'pv','b':b[k*PART:(k+1)*PART]},exists=None)
        drop(i,n,d.get('n') or 0,'dl');H.patch(i,{'dl':{'n':n,'kb':len(b)//1024,'at':int(now*1000)}});_sent[i]=t;H.say('ส่งไฟล์ตัวเต็มให้มือถือแล้ว',it.get('title'),f'{len(b)/1e6:.1f} MB')
# ---------- สำรอง ----------
def onedrive():
    if os.environ.get('KEEP_ONE'): return os.environ['KEEP_ONE'],'personal'
    try:
        import winreg
        for k,n in(('Personal','personal'),('Business1','work')):
            try:
                with winreg.OpenKey(winreg.HKEY_CURRENT_USER,rf'Software\Microsoft\OneDrive\Accounts\{k}') as h: d=winreg.QueryValueEx(h,'UserFolder')[0]
                if os.path.isdir(d): return d,n
            except OSError: pass
    except ImportError: pass
    return None,None
def running():
    try: return 'OneDrive.exe' in subprocess.run(['tasklist','/FI','IMAGENAME eq OneDrive.exe'],capture_output=True,text=True,errors='replace',timeout=30,**LOW).stdout
    except (OSError,subprocess.SubprocessError): return bool(os.environ.get('KEEP_ONE'))
def places():
    """ที่เก็บสำรอง: OneDrive ที่ล็อกอินอยู่ (อยู่นอกเครื่อง) และอีกไดรฟ์หรือ Documents (ในเครื่อง)"""
    d,k=onedrive();P=[]
    if d: P.append((os.path.join(d,'SailomClip สำรอง'),k))
    h=os.path.splitdrive(H.R)[0].upper();loc=None
    if os.name=='nt':
        import ctypes
        for c in 'DEFGH':
            if c+':'!=h and ctypes.windll.kernel32.GetDriveTypeW(c+':\\')==3 and shutil.disk_usage(c+':\\').free>10e9: loc=c+':\\SailomClip สำรอง';break
    P.append((loc or os.path.join(os.environ.get('KEEP_DOC') or os.path.join(os.path.expanduser('~'),'Documents'),'SailomClip สำรอง'),'drive' if loc else 'same'));return P
def cp(a,b):
    s=os.stat(a)
    if os.path.exists(b):
        q=os.stat(b)
        if q.st_size==s.st_size and abs(q.st_mtime-s.st_mtime)<3: return 0
    os.makedirs(os.path.dirname(b),exist_ok=True);shutil.copy2(a,b+'.part');os.replace(b+'.part',b);return s.st_size
def files(voice):
    J=H.J;R=H.R
    for f in glob.glob(J('*.bat'))+glob.glob(J('*.py'))+glob.glob(J('*.txt')): yield f,os.path.join('โปรแกรม',os.path.basename(f))
    for top,sub in((J('studio'),'โปรแกรม'),*(((J('voice'),'เสียงต้นแบบ'),) if voice else ())):
        for d,_,L in os.walk(top):
            if '__pycache__' in d: continue
            for f in L: yield os.path.join(d,f),os.path.join(sub,os.path.relpath(os.path.join(d,f),R if sub=='โปรแกรม' else top))
    n=0
    for t in sorted(H.tags(),key=os.path.getmtime,reverse=True):       # คลิปใหม่ก่อน เต็มโควตาแล้วหยุด
        o=os.path.dirname(t);L=glob.glob(glob.escape(o)+'/*')
        for f in L:
            if f.endswith(' แนวนอน.mp4') and any(x.endswith(' แนวตั้ง.mp4') for x in L): continue
            n+=os.path.getsize(f)
            if n<CAP: yield f,os.path.join('คลิป',os.path.relpath(f,J('clips')))
# ---------- ถังขยะ ----------
BIN='ถังขยะ';HOLD=7*86400;_r=0
def bins(now=None):
    """งานที่ลบในเว็บ: ย้ายโฟลเดอร์คลิปไปถังขยะ ครบ 7 วันจึงลบถาวร รวมสำเนาสำรองของคลิปนั้น
    ทำเฉพาะงานที่เว็บสั่งลบตรงๆ และหายไปจากเว็บจริง ไม่เดาจากการที่หาไม่เจออย่างเดียว"""
    now=now or time.time();T=H.J(BIN)
    r=H.api('POST',':runQuery',{'structuredQuery':{'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'kind'},'op':'EQUAL','value':H.enc('rm')}},'limit':50}})
    for k,v in [H.doc(x['document']) for x in r if 'document' in x]:
        i=v.get('id')
        if not i or k!='rm-'+i or now-(v.get('t') or 0)/1000<120: continue          # รอให้พ้นช่วงกดเลิกทำ
        if H.st['state']=='work' and H.st.get('id')==i: continue
        try: H.api('GET','/items/'+i);alive=True
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
            alive=False
        if not alive:
            stuck=False
            for t in H.tags():
                with open(t) as f: same=f.read()==i
                if not same: continue
                o=os.path.dirname(t);d=os.path.join(T,os.path.basename(o)+time.strftime(' %Y%m%d-%H%M%S',time.localtime(now)));os.makedirs(T,exist_ok=True)
                try: os.rename(o,d)
                except OSError: stuck=True;H.say('ย้ายไปถังขยะไม่ได้ มีโปรแกรมเปิดไฟล์อยู่ จะลองใหม่',os.path.basename(o));continue
                json.dump({'id':i,'rel':H.rel(o),'t':now},open(os.path.join(d,'.trash'),'w',encoding='utf-8'));H.say('ลบในเว็บแล้ว ย้ายไปถังขยะ',os.path.basename(o))
            if stuck: continue
            drop(i,0,min(v.get('pv') or 0,60));drop(i,0,min(v.get('dl') or 0,200),'dl')
        H.api('DELETE','/items/'+k)
    for m in glob.glob(glob.escape(T)+'/*/.trash'):
        try: j=json.load(open(m,encoding='utf-8'));old=now-j['t']>HOLD
        except (OSError,ValueError,KeyError): continue
        if not old: continue
        for d,_ in places():
            b=os.path.normpath(os.path.join(d,'คลิป',j['rel']));root=os.path.join(d,'คลิป')
            if j['rel'].count('/')==1 and b.startswith(root+os.sep) and not os.path.exists(H.J('clips',j['rel'])): shutil.rmtree(b,ignore_errors=True)
        shutil.rmtree(os.path.dirname(m),ignore_errors=True);H.say('ลบถาวรจากถังขยะ',j['rel'])
def backup(now=None):
    now=now or time.time();cfg={}
    try: cfg=H.doc(H.api('GET','/items/keep-cfg'))[1]
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
    data=json.dumps({'at':time.strftime('%F %T'),'items':H.every()},ensure_ascii=False);out=[]
    for d,k in places():
        cloud=k in('personal','work');voice=not cloud or bool(cfg.get('voice'));r={'kind':k,'dir':os.path.basename(os.path.dirname(d)) or d[:2],'ok':False,'voice':voice}
        try:
            os.makedirs(os.path.join(d,'ข้อมูลเว็บ'),exist_ok=True)
            with open(os.path.join(d,'ข้อมูลเว็บ','web-'+time.strftime('%Y-%m-%d',time.localtime(now))+'.json'),'w',encoding='utf-8') as f: f.write(data)
            for f in sorted(glob.glob(glob.escape(os.path.join(d,'ข้อมูลเว็บ'))+'/web-*.json'))[:-14]: os.remove(f)
            for a,b in files(voice): cp(a,os.path.join(d,b))
            r.update(ok=True,mb=round(sum(os.path.getsize(os.path.join(x,f)) for x,_,L in os.walk(d) for f in L)/1e6));cloud and r.update(run=running())
        except OSError as e: r['err']='พื้นที่เต็ม' if getattr(e,'errno',0)==28 else type(e).__name__;H.say('สำรองไม่ได้',k,type(e).__name__)
        out.append(r)
    H.patch('keep-status',{'kind':'stat','t':int(now*1000),'to':out},exists=None);H.say('สำรองงานแล้ว',', '.join(f"{r['kind']} {r.get('mb','-')} MB" for r in out if r['ok']) or 'ไม่สำเร็จ')
def loop():
    global _b,_r;ask=0;seen=0
    while not STOP.wait(STEP):
        try:
            if time.time()-_r>150: _r=time.time();bins()
            if WAKE.is_set() or time.time()-seen>1800:          # ดูเมื่อมีคลิปเสร็จใหม่ หรือทุกครึ่งชั่วโมง ไม่ถามฐานข้อมูลทุกนาที
                WAKE.clear()
                while previews() and not STOP.is_set(): pass
                seen=time.time()
            c={}
            try: c=H.doc(H.api('GET','/items/keep-cfg'))[1];a=c.get('t') or 0
            except urllib.error.HTTPError as e:
                if e.code!=404: raise
                a=0
            full(c.get('dl'))
            if time.time()-_b>EVERY or a!=ask: ask=a;_b=time.time();backup()
        except (OSError,ValueError,H.Unlinked) as e: H.say('ตัวสำรองรอรอบหน้า',type(e).__name__,getattr(e,'code',''))
        except Exception as e: H.say('ตัวสำรองสะดุด ทำต่อ',type(e).__name__,e)
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;threading.Thread(target=loop,daemon=True).start();H.say('สำรองงานเองทุก 6 ชม. และส่งคลิปให้ดูในเว็บ')
