"""ทำทุกงานใน studio/jobs/*.enc ที่ยังไม่ได้ทำ (เทียบกับ manifest.json ในสาขา renders)
โปรเจกต์นี้เป็นสาธารณะ: ห้ามพิมพ์บทหรือชื่อเรื่องลง log รายละเอียดเก็บในไฟล์ log ที่เข้ารหัส"""
import glob,hashlib,json,os,shutil,subprocess,sys,tempfile,time
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
import lockbox
OUT=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else 'out');KEEP=12
FILES={'vertical':'_vertical.mp4','horizontal':'_horizontal.mp4','srt':'.srt','thumb':'_thumb.jpg','thumb_wide':'_thumb_wide.jpg'}
class Fail(Exception): pass
def run(log,*a,env=None):
    with open(log,'ab') as f:
        if subprocess.run([sys.executable,*a],stdout=f,stderr=f,env={**os.environ,**(env or {})}).returncode: raise Fail(os.path.basename(a[0])+(' '+a[1] if a[0].endswith('clone_cpu.py') else ''))
def one(jid,blob,T):
    try: P=json.loads(lockbox.unlock(blob))
    except Exception: raise Fail('key')
    proj=f'{T}/{jid}.json';json.dump(P,open(proj,'w',encoding='utf-8'),ensure_ascii=False);log=f'{T}/log.txt';env={}
    if P.get('voice')=='clone':
        try: raw=lockbox.unlock(open(HERE+'/voice/main.enc','rb').read())
        except FileNotFoundError: raise Fail('novoice')
        except Exception: raise Fail('voicekey')
        v=f'{T}/v';os.makedirs(v);open(f'{T}/src','wb').write(raw)
        if subprocess.run(['ffmpeg','-v','error','-y','-t','20','-i',f'{T}/src','-vn','-ac','1','-ar','48000',f'{T}/ref.wav']).returncode: raise Fail('badvoice')
        C=HERE+'/clone_cpu.py';run(log,C,'hear',f'{T}/ref.wav',v)
        for k in range(3):
            run(log,C,'speak',proj,f'{T}/ref.wav',v);run(log,C,'check',proj,v)
            if not json.load(open(v+'/redo.json'))['list']: break
        env={'AUDIO_DIR':v};print(jid,'voice ok',flush=True)
    run(log,HERE+'/render.py',proj,f'{T}/o',env=env);return f'{T}/o'
def publish():
    if os.environ.get('NO_PUSH'): return
    g=lambda *a:subprocess.run(['git','-C',OUT,*a],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    shutil.rmtree(OUT+'/.git',ignore_errors=True);g('init','-q','-b','renders');g('config','user.name','render-bot');g('config','user.email','render-bot@users.noreply.github.com');g('add','-A');g('commit','-qm','renders')
    g('push','-q','--force',f"https://x-access-token:{os.environ['GITHUB_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}.git",'renders')
def main():
    os.makedirs(OUT,exist_ok=True);mp=OUT+'/manifest.json'
    try: M=json.load(open(mp))
    except Exception:
        M={}
        for f in glob.glob(OUT+'/*'): os.remove(f)      # ล้างไฟล์ไม่เข้ารหัสรุ่นเก่า
    n=0
    for f in sorted(glob.glob(HERE+'/jobs/*.enc')):
        jid=os.path.basename(f)[:-4];blob=open(f,'rb').read();h=hashlib.sha256(blob).hexdigest()
        if M.get(jid,{}).get('h')==h: continue
        n+=1;t=time.time();print('job',jid,flush=True);T=tempfile.mkdtemp();rec={'h':h}
        for x in glob.glob(f'{OUT}/{jid}.*.enc'): os.remove(x)
        try:
            o=one(jid,blob,T)
            for k,s in FILES.items(): open(f'{OUT}/{jid}.{k}.enc','wb').write(lockbox.lock(open(f'{o}/{jid}{s}','rb').read()))
        except Fail as e: rec['error']=str(e);print('failed at',e,flush=True)
        except Exception as e: rec['error']=type(e).__name__;print('failed',type(e).__name__,flush=True)
        if os.path.exists(T+'/log.txt') and rec.get('error')!='key': open(f'{OUT}/{jid}.log.enc','wb').write(lockbox.lock(open(T+'/log.txt','rb').read()[-200000:]))
        rec['t']=int(time.time()*1000);rec['took']=int(time.time()-t);M[jid]=rec
        for old in sorted((j for j in M if 'error' not in M[j] and not M[j].get('gone')),key=lambda j:-M[j]['t'])[KEEP:]:
            M[old]['gone']=True
            for x in glob.glob(f'{OUT}/{old}.*.enc'): os.remove(x)
        json.dump(M,open(mp,'w'));publish();shutil.rmtree(T,ignore_errors=True)
    print('jobs done:',n)
if __name__=='__main__': main()
