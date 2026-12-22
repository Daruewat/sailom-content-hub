"""พากย์ด้วยเสียงโคลนบนเครื่องไม่มีการ์ดจอ แยกเป็นขั้นเพราะแรมไม่พอถือสองโมเดลพร้อมกัน
hear <ref.wav> <dir>            ถอดคำพูดต้นแบบ -> ref.txt
speak <proj> <ref.wav> <dir>    สร้าง s{i}.wav เฉพาะที่ยังไม่มี/ถูกสั่งอ่านใหม่
check <proj> <dir>              ตรวจว่าอ่านครบไหม -> redo.json"""
import json,os,re,subprocess,sys,difflib
TEMPO=0.92;STEPS=10;SEED=7
def cj(p,d=None):
    try: return json.load(open(p,encoding='utf-8'))
    except FileNotFoundError: return d
def pcm16(p):
    import numpy as np
    return np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',p,'-f','f32le','-ac','1','-ar','16000','-']),np.float32).copy()
def asr():
    from faster_whisper import WhisperModel
    m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=os.cpu_count())
    return lambda p:''.join(s.text for s in m.transcribe(pcm16(p),language='th',beam_size=1,condition_on_previous_text=False)[0]).strip()
def norm(t): return re.sub(r'[^\u0e01-\u0e4e]','',t)
def main(a):
    if a[0]=='hear': open(a[2]+'/ref.txt','w',encoding='utf-8').write(asr()(a[1]))
    elif a[0]=='speak':
        import torch,soundfile as sf
        from voxcpm import VoxCPM
        S=cj(a[1])['scenes'];d=a[3];redo=cj(d+'/redo.json');todo=range(len(S)) if redo is None else redo['list']
        torch.set_num_threads(os.cpu_count())
        m=VoxCPM.from_pretrained('openbmb/VoxCPM2',load_denoiser=False,optimize=False,device='cpu');rt=open(d+'/ref.txt',encoding='utf-8').read()
        for i in todo:
            k=0 if redo is None else redo['round'];torch.manual_seed(SEED+S[i].get('take',0)*10+k)
            w=m.generate(text=S[i]['narration'],reference_wav_path=a[2],prompt_wav_path=a[2],prompt_text=rt,cfg_value=2.0,inference_timesteps=STEPS)
            sf.write(f'{d}/raw.wav',w,m.tts_model.sample_rate)
            subprocess.run(['ffmpeg','-v','error','-y','-i',f'{d}/raw.wav','-af',f'atempo={TEMPO}',f'{d}/s{i}.r{k}.wav'],check=True);print('spoken',i+1,flush=True)
    elif a[0]=='check':
        S=cj(a[1])['scenes'];d=a[2];best=cj(d+'/best.json',{});h=asr();redo=cj(d+'/redo.json');k=0 if redo is None else redo['round']
        for i in (range(len(S)) if redo is None else redo['list']):
            p=f's{i}.r{k}.wav';ok=difflib.SequenceMatcher(None,norm(h(d+'/'+p)),norm(S[i]['narration'])).ratio()
            if str(i) not in best or ok>best[str(i)][0]: best[str(i)]=[ok,p]
        json.dump(best,open(d+'/best.json','w'));json.dump({'round':k+1,'list':[int(i) for i,v in best.items() if v[0]<.92]},open(d+'/redo.json','w'))
        for i,v in best.items(): subprocess.run(['cp',f'{d}/{v[1]}',f'{d}/s{i}.wav'],check=True)
if __name__=='__main__': main(sys.argv[1:])
