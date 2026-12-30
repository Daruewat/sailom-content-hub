"""พากย์ด้วยเสียงโคลนโดยไม่ใช้การ์ดจอ แยกเป็นขั้นเพราะแรมไม่ควรถือสองโมเดลพร้อมกัน
hear  <ref.wav> <ref.txt>             ถอดคำพูดต้นแบบ
speak <proj> <ref.wav> <ref.txt> <cache> <round>   สร้างเสียงที่ยังไม่มี (ไฟล์ชื่อตามแฮชของประโยค ไฟดับแล้วทำต่อได้)
check <proj> <ref.wav> <ref.txt> <cache> <outdir> <round>   ตรวจว่าอ่านครบ เลือกรอบที่ดีที่สุด -> s{i}.wav; ออกด้วยรหัส 3 ถ้าต้องอ่านซ้ำ"""
import json,os,re,subprocess,sys,difflib,hashlib,time
TEMPO=0.92;STEPS=10;SEED=7;GOOD=.92
def jl(p,d=None):
    try: return json.load(open(p,encoding='utf-8'))
    except (FileNotFoundError,ValueError): return d
def jd(o,p): json.dump(o,open(p+'.tmp','w',encoding='utf-8'),ensure_ascii=False);os.replace(p+'.tmp',p)
def pcm16(p):
    import numpy as np
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-']),np.float32).copy()
def asr():
    from faster_whisper import WhisperModel
    m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=os.cpu_count() or 4)
    return lambda p:''.join(s.text for s in m.transcribe(pcm16(p),language='th',beam_size=1,condition_on_previous_text=False)[0]).strip()
def num(n):
    """ตัวเลข -> คำไทย (0 ถึงหลายล้าน)"""
    D='ศูนย์ หนึ่ง สอง สาม สี่ ห้า หก เจ็ด แปด เก้า'.split();U=['','สิบ','ร้อย','พัน','หมื่น','แสน'];n=int(n)
    if n>=1000000: return num(n//1000000)+'ล้าน'+(num(n%1000000) if n%1000000 else '')
    if n==0: return D[0]
    o='';q=str(n)
    for i,c in enumerate(q):
        p=len(q)-1-i;c=int(c)
        if c: o+=('สิบ' if p==1 and c==1 else 'ยี่สิบ' if p==1 and c==2 else 'เอ็ด' if p==0 and c==1 and len(q)>1 else D[c]+U[p])
    return o
def thnum(t):
    """อ่านตัวเลขในประโยคเป็นคำไทย รองรับ 1,290 และ 12.5"""
    def f(m):
        a,_,b=m[0].replace(',','').partition('.');return num(a)+('จุด'+''.join(num(x) for x in b) if b else '')
    return re.sub(r'\d[\d,]*(?:\.\d+)?',f,t).replace('%','เปอร์เซ็นต์')
def RD(s): return s.get('read') or (thnum(s['narration']) if re.search(r'\d',s['narration']) else s['narration'])   # คำที่ให้เสียงอ่าน ซับยังเป็นตัวเลข
def norm(t): return re.sub(r'[^\u0e01-\u0e4e]','',t)
def ST(s): return re.sub(r'[^A-Za-z ,-]','',str(s.get('style') or ''))[:80].strip()   # น้ำเสียงที่อยากได้ เป็นภาษาอังกฤษ เช่น cheerful, playful
CAST='สวัสดีครับทุกคน วันนี้อากาศดีจังเลยนะ เดี๋ยวแวะไปซื้อของที่ร้านหน้าปากซอยก่อน แล้วค่อยกลับมากินข้าวด้วยกัน'
def CS(s):
    """นักพากย์ประจำตัวละคร: cast=ชื่อ desc=ลักษณะเสียง (อังกฤษ) สร้างเสียงคนใหม่ครั้งเดียวแล้วใช้คนเดิมทุกตอน ไม่ต้องดัดเสียงใคร  fine=จำนวนขั้น ละเอียดขึ้น ไม่ยืดเสียงซ้ำ"""
    c=str(s.get('cast') or '');c=c if re.fullmatch(r'[a-z]{2,20}',c) else '';d=re.sub(r'[^A-Za-z0-9 ,-]','',str(s.get('desc') or ''))[:160].strip();f=s.get('fine');f=max(10,min(40,f)) if type(f) is int else 0
    return [c if d else '',d if c else '',f] if (c and d) or f else []
def castref(m,c,d,f,cache):
    p=os.path.join(cache,'cast_'+c+'_'+hashlib.md5(d.encode()).hexdigest()[:8]+'.wav')
    if not os.path.exists(p):
        import torch,soundfile as sf
        torch.manual_seed(SEED);t=CAST if 'female' not in d else CAST.replace('ครับ','ค่ะ');w=m.generate(text=f'({d}){t}',cfg_value=2.0,inference_timesteps=f or STEPS);sf.write(p+'.part.wav',w,m.tts_model.sample_rate);os.replace(p+'.part.wav',p)
    return p
def ids(S,ref):
    r=hashlib.md5(open(ref,'rb').read()).hexdigest()
    return [hashlib.md5(json.dumps([r,TEMPO,STEPS,RD(s),s.get('take',0)]+([ST(s)] if ST(s) else [])+CS(s)).encode()).hexdigest()[:16] for s in S]
def load(dt):
    import torch
    if os.environ.get('CLIP_THREADS'): torch.set_num_threads(int(os.environ['CLIP_THREADS']))
    import voxcpm.model.voxcpm2 as V
    if dt: V.pick_runtime_dtype=lambda d,c:dt
    from voxcpm import VoxCPM
    return VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu')
def gen(m,text,ref,rt,seed,out,style='',fine=0,cast=False):
    import torch,soundfile as sf
    torch.manual_seed(seed);# มีน้ำเสียงกำกับ: ใช้ต้นแบบเฉพาะเนื้อเสียง ไม่พูดต่อจากต้นแบบ จะได้ไม่ติดจังหวะเดิมมาด้วย
    q={'text':f'({style}){text}','reference_wav_path':ref} if style else {'text':text,'reference_wav_path':ref} if cast else {'text':text,'reference_wav_path':ref,'prompt_wav_path':ref,'prompt_text':rt}
    w=m.generate(**q,cfg_value=2.0,inference_timesteps=fine or STEPS)
    sf.write(out+'.raw.wav',w,m.tts_model.sample_rate)
    if fine: os.replace(out+'.raw.wav',out);return len(w)/m.tts_model.sample_rate
    subprocess.run(['ffmpeg','-v','error','-y','-i',out+'.raw.wav','-af',f'atempo={TEMPO}',out+'.part.wav'],check=True);os.remove(out+'.raw.wav');os.replace(out+'.part.wav',out);return len(w)/m.tts_model.sample_rate
def pending(I,best,k): return [i for i,h in enumerate(I) if best.get(h,[0,0])[0]<GOOD and best.get(h,[0,-1])[1]<k]
def who(proj,ref,txt):
    """คลิปที่เลือกเสียงคนอื่น (P['who']) ใช้ไฟล์ใน voice/<ชื่อ>/ แทนเสียงหลัก ถอดคำพูดต้นแบบครั้งเดียวแล้วจำไว้"""
    global TEMPO,STEPS,GOOD
    w=(jl(proj) or {}).get('who');R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    if not w and os.path.isdir(os.path.join(R,'voice','jeng')): w='jeng'          # เสียงเจ๋งชุดใหม่ ถ้ามีใช้แทนไฟล์แรกเริ่ม
    if not w: return ref,txt
    if not re.fullmatch(r'[a-z]{2,20}',str(w)): raise SystemExit('ชื่อเสียงไม่ถูกต้อง')
    import glob
    L=sorted(f for f in glob.glob(os.path.join(R,'voice',w,'*.*')) if not f.endswith(('.txt','.json')))
    if not L: raise SystemExit(f'ไม่พบไฟล์เสียงของ {w}')
    h=hashlib.md5(open(L[0],'rb').read()).hexdigest()[:10];o=os.path.join(R,'cache',f'ref_{h}.wav');t=o[:-4]+'.txt';c=jl(os.path.join(R,'voice',w,'voice.json'),{});TEMPO=float(c.get('tempo',TEMPO));STEPS=int(c.get('steps',STEPS));GOOD=float(c.get('good',GOOD));own=os.path.splitext(L[0])[0]+'.txt'
    if not os.path.exists(o): subprocess.run(['ffmpeg','-v','error','-y','-t','30','-i',L[0],'-vn','-ac','1','-ar','48000',o+'.part.wav'],check=True);os.replace(o+'.part.wav',o)
    if os.path.exists(own) and os.path.getsize(own): return o,own      # มีบทที่อ่านจริง แม่นกว่าให้เครื่องฟังเอง
    if not os.path.exists(t) or not os.path.getsize(t): subprocess.run([sys.executable,os.path.abspath(__file__),'hear',o,t],check=True)
    return o,t
def main(a):
    if a[0] in('speak','check'): a=list(a);a[2],a[3]=who(a[1],a[2],a[3])
    if a[0]=='hear': open(a[2],'w',encoding='utf-8').write(asr()(a[1]))
    elif a[0]=='bench':
        rt=open(a[2],encoding='utf-8').read();m=load(a[4]);gen(m,'แต่คืนนั้น ผมลืมบีบครับ',a[1],rt,7,a[3]);t=time.time();n=gen(m,'ขับไปซักพัก ผมก็เห็นผู้หญิงใส่ชุดขาว ยืนอยู่ข้างทาง',a[1],rt,7,a[3]);jd({'rtf':(time.time()-t)/n},a[3]+'.json')
    elif a[0]=='speak':
        S=jl(a[1])['scenes'];c=a[4];k=int(a[5]);I=ids(S,a[2]);best=jl(c+'/best.json',{});todo=[i for i in pending(I,best,k) if not os.path.exists(f'{c}/{I[i]}.r{k}.wav')]
        if not todo: return
        rt=open(a[3],encoding='utf-8').read();print('กำลังโหลดโมเดลเสียง...' if os.environ.get('CLIP_UI') else 'load',flush=True);m=load(os.environ.get('CLIP_DTYPE'));t0=time.time();tot=sum(len(S[i]['narration']) for i in todo);done=0
        for n,i in enumerate(todo,1):
            q=CS(S[i]);cr=castref(m,q[0],q[1],q[2],c) if q and q[0] else None
            gen(m,RD(S[i]),cr or a[2],rt,SEED+S[i].get('take',0)*10+k,f'{c}/{I[i]}.r{k}.wav',ST(S[i]),q[2] if q else 0,bool(cr));done+=len(S[i]['narration']);left=(time.time()-t0)/done*(tot-done)/60
            print(f'พากย์แล้ว {n}/{len(todo)} ประโยค เหลืออีกราว {left:.0f} นาที' if os.environ.get('CLIP_UI') else f'spoken {n}/{len(todo)}',flush=True)
    elif a[0]=='check':
        S=jl(a[1])['scenes'];c,o,k=a[4],a[5],int(a[6]);I=ids(S,a[2]);best=jl(c+'/best.json',{});L=pending(I,best,k);h=asr() if L else None
        for i in L:
            hd=h(f'{c}/{I[i]}.r{k}.wav');q=difflib.SequenceMatcher(None,norm(thnum(hd)),norm(RD(S[i]))).ratio();print('heard',i+1,k,round(q,2),hd,flush=True);b=best.get(I[i],[-1,k,k])
            best[I[i]]=[q,k,k] if q>b[0] else [b[0],k,b[2]]
        jd(best,c+'/best.json');import shutil;os.makedirs(o,exist_ok=True)
        for i,x in enumerate(I): shutil.copy(f'{c}/{x}.r{best[x][2]}.wav',f'{o}/s{i}.wav')
        weak=[i+1 for i,x in enumerate(I) if best[x][0]<GOOD];jd(weak,o+'/weak.json');sys.exit(3 if weak else 0)
if __name__=='__main__': main(sys.argv[1:])
