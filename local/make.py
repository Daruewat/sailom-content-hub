"""โปรแกรมทำคลิปบนคอม: วางไฟล์ฉากใน jobs หรือโหลดจากเว็บไว้ใน Downloads (*.clip.json) แล้วดับเบิลคลิก 2-make-clip.bat"""
import glob,hashlib,json,os,re,shutil,subprocess,sys,time,traceback
R=os.path.dirname(os.path.abspath(__file__));ST=os.path.join(R,'studio');J=lambda *a:os.path.join(R,*a)
os.environ.update(PYTHONUTF8='1',CLIP_UI='1',HF_HOME=J('models'),HF_HUB_DISABLE_SYMLINKS_WARNING='1',HF_HUB_DISABLE_TELEMETRY='1')
for d in ('jobs','clips','cache','logs','models'): os.makedirs(J(d),exist_ok=True)
CF=J('cache','settings.json')
def cfg(): 
    try: return json.load(open(CF,encoding='utf-8'))
    except Exception: return {}
def tools():
    import static_ffmpeg;static_ffmpeg.add_paths()
def py(script,*a,ok=(0,)):
    """รันขั้นย่อย: แสดงเฉพาะบรรทัดความคืบหน้า รายละเอียดเก็บใน logs"""
    with open(J('logs','last.txt'),'a',encoding='utf-8') as f:
        f.write(f'\n== {time.ctime()} {os.path.basename(script)} {a[0] if a else ""}\n');f.flush()
        p=subprocess.Popen([sys.executable,script,*map(str,a)],stdout=subprocess.PIPE,stderr=f,text=True,encoding='utf-8',errors='replace')
        for l in p.stdout:
            f.write(l);l=l.strip()
            if l.startswith(('พากย์','กำลัง')): print('   '+l,flush=True)
            m=re.match(r'scene (\d+)/(\d+)',l)
            if m: print(f'   วาดภาพ {m[1]}/{m[2]} ฉาก',end='\n' if m[1]==m[2] else '\r',flush=True)
        c=p.wait()
    if c not in ok: raise RuntimeError(os.path.basename(script)+' '+(str(a[0]) if a and script.endswith('clone_cpu.py') else ''))
    return c
def ref():
    v=sorted(glob.glob(J('voice','*.*')))
    if not v: raise SystemExit('ไม่พบไฟล์เสียงในโฟลเดอร์ voice')
    b=open(v[0],'rb').read();h=hashlib.md5(b).hexdigest()[:10];w=J('cache',f'ref_{h}.wav');t=J('cache',f'ref_{h}.txt')
    if not os.path.exists(w): subprocess.run(['ffmpeg','-v','error','-y','-t','20','-i',v[0],'-vn','-ac','1','-ar','48000',w],check=True)
    if not os.path.exists(t) or not os.path.getsize(t): print('   กำลังฟังเสียงต้นแบบ...');py(J('studio','clone_cpu.py'),'hear',w,t)
    return w,t
def bench():
    """วัดความเร็วเครื่องนี้ครั้งเดียวไว้ประเมินเวลา (float32 เร็วกว่ามากบนซีพียูทั่วไป)"""
    c=cfg()
    if c.get('dtype'): return c
    w,t=ref();res={}
    for d in ('float32',):
        o=J('cache','bench_'+d+'.wav');print(f'   กำลังโหลดโมเดลเสียงและวัดความเร็วเครื่อง...',flush=True)
        try: py(J('studio','clone_cpu.py'),'bench',w,t,o,d);res[d]=json.load(open(o+'.json'))['rtf']
        except Exception: pass
    if not res: raise RuntimeError('โมเดลเสียงรันบนเครื่องนี้ไม่ได้')
    c.update(dtype=min(res,key=res.get),rtf=min(res.values()),all=res);json.dump(c,open(CF,'w',encoding='utf-8'));return c
def safe(t): return re.sub(r'[\\/:*?"<>|#%&\s]+',' ',t).strip(' .')[:60] or 'clip'
def collect():
    L=glob.glob(J('jobs','*.json'));D=os.path.join(os.path.expanduser('~'),'Downloads')
    for f in glob.glob(os.path.join(D,'*.clip*.json')):
        b=open(f,'rb').read();n=J('jobs',hashlib.md5(b).hexdigest()[:12]+'.json')
        if not os.path.exists(n): open(n,'wb').write(b);L.append(n)
    out=[]
    for f in L:
        try: P=json.load(open(f,encoding='utf-8'));assert P['scenes'] and all(s['narration'].strip() for s in P['scenes'])
        except Exception: print('ข้ามไฟล์ที่อ่านไม่ได้:',os.path.basename(f));continue
        k=hashlib.md5(json.dumps(P,sort_keys=True).encode()).hexdigest()[:12];o=J('clips',safe(P.get('title') or os.path.basename(f)[:-5]))
        try: done=open(os.path.join(o,'.done')).read()==k
        except OSError: done=False
        out.append(dict(P=P,o=o,k=k,done=done,m=os.path.getmtime(f)))
    return sorted(out,key=lambda x:(x['done'],-x['m']))
def make(x):
    t=time.time();P,o=x['P'],x['o'];title=os.path.basename(o);print(f'\n>> {title}');T=J('cache','work');shutil.rmtree(T,ignore_errors=True);os.makedirs(T);p=os.path.join(T,'clip.json');json.dump(P,open(p,'w',encoding='utf-8'),ensure_ascii=False)
    c=bench();os.environ['CLIP_DTYPE']=c['dtype'];w,tx=ref();v=os.path.join(T,'v');V=J('cache','voice');os.makedirs(V,exist_ok=True);C=J('studio','clone_cpu.py');n=sum(len(s['narration']) for s in P['scenes'])
    print(f'   คาดว่าเสียงใช้ราว {n*.075*c["rtf"]/60+1:.0f} นาที ปิดหน้าต่างหรือไฟดับ เปิดใหม่แล้วทำต่อได้')
    for k in range(3):
        py(C,'speak',p,w,tx,V,k);print('   กำลังตรวจว่าอ่านครบทุกคำ...',flush=True)
        if py(C,'check',p,w,tx,V,v,k,ok=(0,3))==0: break
        if k<2: print('   มีบางประโยคอ่านไม่ชัด กำลังอ่านใหม่')
    os.environ['AUDIO_DIR']=v;py(J('studio','render.py'),p,os.path.join(T,'o'));os.makedirs(o,exist_ok=True)
    for a,b in (('_vertical.mp4',' แนวตั้ง.mp4'),('_horizontal.mp4',' แนวนอน.mp4'),('.srt','.srt'),('_thumb.jpg',' ปกแนวตั้ง.jpg'),('_thumb_wide.jpg',' ปกแนวนอน.jpg')): shutil.copy(os.path.join(T,'o','clip'+a),os.path.join(o,title+b))
    open(os.path.join(o,'.done'),'w').write(x['k']);wk=json.load(open(os.path.join(v,'weak.json')));print(f'   เสร็จแล้ว ใช้ {(time.time()-t)/60:.0f} นาที'+(f' ช่วยฟังฉาก {", ".join(map(str,wk))} อีกที อาจอ่านเพี้ยน' if wk else ''));return o
def main():
    tools();a=sys.argv[1:]
    if a[:1]==['setup']:
        print('ดาวน์โหลดโมเดลเสียงและวัดความเร็วเครื่อง (ครั้งแรกโหลดราว 7 GB)');c=bench();print(f'\nพร้อมใช้ คลิป 2 นาทีน่าจะใช้ราว {c["rtf"]*2+4:.0f} นาที');return
    L=collect()
    if not L: print('ยังไม่มีงาน โหลดไฟล์ฉากจากเว็บก่อน');return
    for i,x in enumerate(L,1): print(f'{i:>3}. {os.path.basename(x["o"])}'+('  (ทำแล้ว)' if x['done'] else ''))
    new=[x for x in L if not x['done']]
    q=a[0] if a else input(f'\nกด Enter เพื่อทำคลิปใหม่ทั้งหมด ({len(new)}) หรือพิมพ์เลขที่ต้องการ: ').strip()
    try: pick=new if q in('','all') else [L[int(n)-1] for n in re.findall(r'\d+',q)]
    except IndexError: print('ไม่มีเลขนี้');return
    o=None
    for x in pick:
        try: o=make(x)
        except (RuntimeError,OSError,subprocess.CalledProcessError) as e:
            open(J('logs','last.txt'),'a',encoding='utf-8').write(traceback.format_exc());print(f'   ไม่สำเร็จ ({e}) ส่งไฟล์ logs\\last.txt ให้ Claude ดูได้');
            if a: sys.exit(1)
    if o and os.name=='nt' and not a: os.startfile(J('clips'))
if __name__=='__main__': main()
