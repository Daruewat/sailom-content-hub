import json,os,subprocess,sys,time,urllib.request as U,urllib.parse as P,urllib.error
import shutil,tempfile;HERE=os.path.dirname(os.path.abspath(__file__));T=os.path.join(tempfile.mkdtemp(),'pc');os.makedirs(T+'/studio');shutil.copy(HERE+'/../studio/hub.py',T+'/studio');shutil.copy(HERE+'/fake_make.py',T+'/make.py');sys.path.insert(0,T+'/studio');BAD=[];os.environ.update(PYTHONUTF8='1',HUB_PORT='8799',HUB_DB='http://127.0.0.1:9911',HUB_AUTH='http://127.0.0.1:9911',HUB_POLL='1',HUB_NO_BROWSER='1',HUB_WEB='http://127.0.0.1:9911/_dump')
import hub
f=subprocess.Popen([sys.executable,HERE+'/fake_db.py']);time.sleep(1)
def put(k,o): U.urlopen(U.Request('http://127.0.0.1:9911/'+k,json.dumps({a:hub.enc(b) for a,b in o.items()}).encode(),method='PUT'))
def dump():
    d=json.load(U.urlopen('http://127.0.0.1:9911/_dump'));return {k:{a:hub.dec(b) for a,b in v.items()} for k,v in d['D'].items()},d['L']
def ok(c,m): print('PASS' if c else 'FAIL',m,flush=True);c or BAD.append(m)
pj={'title':'a','scenes':[{'narration':'x'}]}
put('i1',{'ch':'tuppa','title':'ตอนหนึ่ง','note':'keep','stage':'draft','clip':{'state':'queued','t':1},'proj':pj})
put('i2',{'title':'พัง','stage':'draft','clip':{'state':'queued','t':2},'proj':{**pj,'title':'พัง'}})
put('i3',{'title':'เฉยๆ','stage':'draft'});put('ai-key',{'kind':'cfg','key':'SECRETKEY'})
log=open(T+'/hub.log','w',encoding='utf-8');h=subprocess.Popen([sys.executable,T+'/studio/hub.py'],stdout=log,stderr=log);time.sleep(2)
class NR(U.HTTPRedirectHandler):
    def redirect_request(s,*a): return None
o=U.build_opener(NR);B='http://127.0.0.1:8799'
def req(p,d=None,h={}):
    try: r=o.open(U.Request(B+p,d,h));return r.status,r.headers,r.read()
    except urllib.error.HTTPError as e: return e.code,e.headers,e.read()
ok(req('/',h={'Host':'evil.com'})[0]==403,'foreign Host blocked')
ok(req('/pair',P.urlencode({'nonce':'x','token':'EVIL'}).encode())[0]==403,'bad nonce refused')
n=req('/pair')[1]['Location'].split('pair=')[1].split('.',1)[1]
ok(dump()[0]['i1']['clip']['state']=='queued','nothing before pairing')
ok(req('/pair',P.urlencode({'nonce':n,'token':'RT1'}).encode())[0]==303,'paired')
ok(req('/pair',P.urlencode({'nonce':n,'token':'RT1'}).encode())[0]==403,'nonce single use')
os.makedirs(T+'/inbox',exist_ok=True)
def ib(n,ops): p=T+'/inbox/'+n;open(p+'.t','w').write(json.dumps({'ops':ops}));os.replace(p+'.t',p)
ib('a.json',[{'op':'add','id':'ep1','fields':{'ch':'tuppa','title':'EP1','stage':'sched','at':'2026-12-23T20:30'}},{'op':'add','id':'i3','fields':{'title':'ทับ'}},{'op':'update','id':'i3','fields':{'note':'ใหม่'}}])
ib('b.json',[{'op':'update','id':'i3','fields':{'kind':'x'}}])
seen=[]
for _ in range(60):
    d,l=dump();c=d['i1']['clip'];s=(c['state'],c.get('pct'));seen.append(s) if s not in seen else 0
    if d['i2']['clip']['state']=='error': break
    time.sleep(.3)
time.sleep(2);d,l=dump();print(seen)
ok(d['i1']['clip']['state']=='done' and d['i1']['stage']=='review' and d['i1']['ready'] and d['i1']['note']=='keep' and d['i1']['thumb'].startswith('data:') and d['i1']['clip']['weak']==[3],'done, fields kept')
ok(d['i2']['clip']['state']=='error','error reported')
ok(d.get('ep1',{}).get('title')=='EP1' and d['i3']['title']=='เฉยๆ' and d['i3']['note']=='ใหม่','inbox add/skip/update')
ok('kind' not in d['i3'] and os.path.exists(T+'/inbox/error/b.json'),'forbidden field refused')
ok(d['pc-status']['kind']=='pc' and not [x for x in l if str(x).startswith('NOMASK')],'heartbeat, no unmasked write')
ok('ep1' in json.load(open(T+'/cache/web-state.json',encoding='utf-8'))['items'],'snapshot')
r=req('/item/i1');u=r[1]['Location'];pg=req(u)[2].decode();v=pg.split('src="')[1].split('"')[0]
r=req(v,h={'Range':'bytes=10-19'});ok(r[0]==206 and r[2]==bytes(range(10,20)),'range video')
ok(req('/clips/..%2f..%2fcache/link.bin')[0]==403 ,'no traversal')
ok('%E0%B9%80%E0%B8%88%E0%B9%8B%E0%B8%87%E0%B9%80%E0%B8%88%E0%B8%AD%E0%B8%9C%E0%B8%B5' in u and d['i1']['clip']['folder']=='เจ๋งเจอผี/ตอนหนึ่ง','per-channel folder');ok('เจ๋งเจอผี' in req('/')[2].decode() and 'ตอนหนึ่ง' in req('/clips/'+P.quote('เจ๋งเจอผี')+'/')[2].decode(),'browse by channel')
two=subprocess.run([sys.executable,T+'/studio/hub.py'],capture_output=True,text=True,encoding='utf-8',timeout=20);ok('เปิดอยู่แล้ว' in two.stdout,'single instance')
ok('SECRETKEY' not in open(T+'/cache/web-state.json',encoding='utf-8').read(),'AI key never copied to the PC');ok(b'RT' not in open(T+'/cache/link.bin','rb').read() or os.name!='nt','token encrypted on Windows');h.kill();h.wait();os.makedirs(T+'/clips/เก่า');open(T+'/clips/เก่า/.item','w').write('i3');put('i3',{'ch':'fish','title':'เก่า','clip':{'state':'done'}});put('i4',{'title':'ค้าง','stage':'draft','clip':{'state':'working','pc':hub.socket.gethostname()},'proj':pj})
h=subprocess.Popen([sys.executable,T+'/studio/hub.py'],stdout=log,stderr=log);time.sleep(9);ok(dump()[0]['i4']['clip']['state']=='done','resumes after restart, still linked')
ok(os.path.exists(T+'/clips/ปลากินยัง/เก่า/.item') and dump()[0]['i3']['clip']['folder']=='ปลากินยัง/เก่า','old clip moved to its channel')
os.utime(T+'/studio/hub.py',(1,1));time.sleep(9);n1=open(T+'/hub.log',encoding='utf-8').read().count('เชื่อมกับเว็บแล้ว');ok(n1==3 and req('/')[0]==200,'restarts itself after update')
subprocess.run(['taskkill','/F','/T','/PID',str(h.pid)] if os.name=='nt' else ['pkill','-f',T+'/studio/hub.py'],capture_output=True)
h.kill();f.kill();print(open(T+'/hub.log',encoding='utf-8',errors='replace').read()[-1800:])

if BAD: print('::error::'+', '.join(BAD));sys.exit(1)
print('::notice::hub OK on '+os.name)
