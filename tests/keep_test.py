"""สำรองและคลิปตัวอย่าง: ของจำลอง ไม่ต่อเน็ต ไม่แตะโฟลเดอร์จริง"""
import glob,json,os,subprocess,sys,tempfile,time,types,urllib.error,io
T=tempfile.mkdtemp();os.environ.update(KEEP_ONE=T+'/one',KEEP_DOC=T+'/doc');os.makedirs(T+'/one')
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','studio'));import keep
BAD=[];DB={};R=T+'/app'
def ok(c,m): print('PASS' if c else 'FAIL',m);c or BAD.append(m)
def api(m,p,b=None):
    if m=='POST' and '"kind"' in json.dumps(b): return [{'document':(k,v)} for k,v in list(DB.items()) if v.get('kind')=='rm']
    if m=='POST': return [{'document':(k,v)} for k,v in DB.items() if (v.get('clip') or {}).get('state')=='done']
    i=p.split('/items/')[1]
    if m=='DELETE': DB.pop(i,None);return {}
    if i not in DB: raise urllib.error.HTTPError('u',404,'x',{},io.BytesIO(b''))
    return i,DB[i]
for d in('studio/__pycache__','voice','cache','clips/ก/เรื่อง'): os.makedirs(R+'/'+d)
for f in('make.py','studio/a.py','studio/__pycache__/x.pyc','voice/me.wav','cache/yt.bin','clips/ก/เรื่อง/เรื่อง.srt'): open(R+'/'+f,'w').write('x')
V=R+'/clips/ก/เรื่อง/เรื่อง แนวตั้ง.mp4';mk=lambda:subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','testsrc2=s=540x960:d=8:r=24','-f','lavfi','-i','sine=d=8','-shortest',V],check=True)
mk();open(R+'/clips/ก/เรื่อง/เรื่อง แนวนอน.mp4','w').write('y');open(R+'/clips/ก/เรื่อง/.item','w').write('i1')
keep.H=types.SimpleNamespace(pick=lambda f:{},R=R,J=lambda *a:os.path.join(R,*a),api=api,doc=lambda d:d,enc=lambda v:v,patch=lambda i,f,exists=True:DB.setdefault(i,{}).update(f),say=lambda *a:None,home=lambda i:R+'/clips/ก/เรื่อง' if i=='i1' else None,tags=lambda:glob.glob(R+'/clips/*/*/.item'),every=lambda:{k:'v' for k in DB if k<'~'},Unlinked=KeyError)
keep.PART=60000;DB['i1']={'title':'เรื่อง','stage':'review','clip':{'state':'done'}}
ok(keep.previews() is True and DB['i1']['pv']['n']>=2,'preview sent in parts '+str(DB['i1'].get('pv')));b=b''.join(DB[f'~pv-i1-{n}']['b'] for n in range(DB['i1']['pv']['n']));open(T+'/p.mp4','wb').write(b)
w=subprocess.run(['ffprobe','-v','error','-show_entries','stream=height,codec_name','-of','csv=p=0',T+'/p.mp4'],capture_output=True,text=True).stdout;ok('h264,640' in w and 'aac' in w,'parts join into a playable file')
ok(not keep.previews(),'not sent twice');DB['i1']['pv']['n']=9;DB['~pv-i1-8']={'b':b''};os.utime(V,(1e9,1e9));ok(keep.previews() and '~pv-i1-8' not in DB,'new version replaces the old one');DB['i1'].update(stage='posted',postedAt=1);keep.previews();ok(not [k for k in DB if k[0]=='~'] and DB['i1']['pv']['n']==0,'cleared after posting')
DB['i1'].update(stage='sched',postedAt=0);now=time.time();keep.full({'i1':now*1000,'../x':now*1000});q=DB['i1']['dl'];ok(q['n']>=2 and b''.join(DB[f'~dl-i1-{n}']['b'] for n in range(q['n']))==open(V,'rb').read(),'full file sent, byte for byte');keep.full({'i1':now*1000});keep.previews(now+3*86400);ok(not [k for k in DB if k.startswith('~dl')] and DB['i1']['dl']['n']==0,'full file removed after two days')
keep.backup();S=DB['keep-status']['to'];o=T+'/one/SailomClip สำรอง';L=[os.path.relpath(os.path.join(d,f),o) for d,_,F in os.walk(o) for f in F];ok([x['kind'] for x in S]==['personal','same'] and all(x['ok'] for x in S),'two places')
ok('โปรแกรม/studio/a.py' in L and 'คลิป/ก/เรื่อง/เรื่อง แนวตั้ง.mp4' in L and not any('.bin' in x or 'pyc' in x or 'แนวนอน' in x for x in L),'work kept, no secrets, no duplicates');ok(not any('me.wav' in x for x in L) and os.path.exists(T+'/doc/SailomClip สำรอง/เสียงต้นแบบ/me.wav'),'voice stays on this PC unless allowed')
DB['keep-cfg']={'voice':True};keep.backup();ok(os.path.exists(o+'/เสียงต้นแบบ/me.wav'),'voice goes up after the owner allows it')
H=keep.H;H.st={'state':'idle'};H.rel=lambda x:os.path.relpath(x,R+'/clips');C=R+'/clips/ก/เรื่อง';n=time.time();B=lambda:glob.glob(R+'/ถังขยะ/*');I=DB['i1']
os.makedirs(R+'/clips/ก/อื่น');open(R+'/clips/ก/อื่น/.item','w').write('i2')
DB['rm-i1']={'kind':'rm','id':'i1','t':n*1000-9e5,'pv':3};keep.bins(n);ok(os.path.exists(C) and 'rm-i1' not in DB,'undone delete touches nothing')
DB.pop('i1');keep.bins(n);ok(os.path.exists(C),'missing item alone never deletes a file')
DB['rm-i1']={'kind':'rm','id':'i1','t':n*1000,'pv':3};DB['~pv-i1-2']={};keep.bins(n);ok(os.path.exists(C),'waits for undo')
H.st={'state':'work','id':'i1'};keep.bins(n+200);ok(os.path.exists(C),'waits while that clip is being made');H.st={'state':'idle'}
keep.bins(n+200);ok(not os.path.exists(C) and len(B())==1 and glob.glob(B()[0]+'/*แนวตั้ง.mp4') and 'rm-i1' not in DB and '~pv-i1-2' not in DB and os.path.exists(R+'/clips/ก/อื่น/.item'),'clip moved to trash, others untouched')
keep.bins(n+5*86400);ok(len(B())==1 and os.path.exists(o+'/คลิป/ก/เรื่อง'),'kept for a week');keep.bins(n+8*86400);ok(not B() and not os.path.exists(o+'/คลิป/ก/เรื่อง') and os.path.exists(o+'/ข้อมูลเว็บ'),'then gone for good, backup copy too')
if BAD: sys.exit(1)
print('keep OK')
