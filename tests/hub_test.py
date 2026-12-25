import os;os.environ['HUB_AFTER']='0'
import json,os,subprocess,sys,time,urllib.request as U,urllib.parse as P,urllib.error
import shutil,tempfile;HERE=os.path.dirname(os.path.abspath(__file__));T=os.path.join(tempfile.mkdtemp(),'pc');os.makedirs(T+'/studio');shutil.copy(HERE+'/../studio/hub.py',T+'/studio');shutil.copy(HERE+'/../studio/watch.py',T+'/studio');shutil.copy(HERE+'/../studio/yt.py',T+'/studio');shutil.copy(HERE+'/../studio/away.py',T+'/studio');shutil.copy(HERE+'/../studio/fb.py',T+'/studio');shutil.copy(HERE+'/../studio/shopee.py',T+'/studio');shutil.copy(HERE+'/../studio/stats.py',T+'/studio');shutil.copy(HERE+'/../studio/keep.py',T+'/studio');shutil.copy(HERE+'/fake_make.py',T+'/make.py');sys.path.insert(0,T+'/studio');BAD=[];os.environ.update(PYTHONUTF8='1',HUB_PORT='8799',HUB_DB='http://127.0.0.1:9911',HUB_AUTH='http://127.0.0.1:9911',HUB_POLL='1',HUB_TG='http://127.0.0.1:9911',HUB_TG_STEP='1',HUB_FOOT='1',YT_API='http://127.0.0.1:9912',YT_TOKEN='http://127.0.0.1:9912/token',YT_STEP='1',YT_COVER='2',YT_DL=T+'/dl',FB_API='http://127.0.0.1:9913',FB_UP='http://127.0.0.1:9913',FB_STEP='1',HUB_AUTO='1',HUB_NO_BROWSER='1',HUB_WEB='http://127.0.0.1:9911/_dump')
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
# ---------- Telegram ----------
import re,struct
def tg(): return json.load(U.urlopen('http://127.0.0.1:9911/_tg'))
def says(o): U.urlopen(U.Request('http://127.0.0.1:9911/_up',json.dumps(o).encode(),method='PUT'))
def form(**k): return req('/telegram',P.urlencode(k).encode())
nn=lambda:re.search(r'name=nonce value="([^"]+)"',req('/telegram')[2].decode())[1]
TK='123456:'+'A'*35
ok(form(nonce='x',token=TK)[0]==403,'telegram form needs nonce');ok('ไม่ถูกแบบ' in form(nonce=nn(),token='hello')[2].decode(),'bad token shape explained');ok('ไม่รับรหัส' in form(nonce=nn(),token='999999:'+'A'*35)[2].decode(),'refused token explained')
ok(form(nonce=nn(),token=TK)[0]==303,'token saved');pg=req('/telegram')[2].decode();code=re.search(r'start=([0-9a-f]{16})',pg)[1];ok(TK not in pg,'token never shown')
says({'chat':{'id':666,'type':'private'},'text':'สถานะ'});says({'chat':{'id':666,'type':'private'},'text':'/start wrong'});time.sleep(2);ok(tg()==[],'strangers get no answer')
says({'chat':{'id':7,'type':'private'},'text':'/start '+code});time.sleep(2);m=tg();ok(m and m[0][1]['chat_id']==7 and 'เชื่อมแล้ว' in m[0][1]['text'] and 'ดิสก์เหลือ' in m[0][1]['text'],'owner linked, status sent')
says({'chat':{'id':666,'type':'private'},'text':'/start '+code});says({'chat':{'id':666,'type':'private'},'text':'สถานะ'});time.sleep(2);m=tg();ok(all(x[0]!='sendMessage' or x[1]['chat_id']==7 for x in m) and sum('เชื่อมแล้ว' in str(x) for x in m)==1,'code works once, strangers still ignored')
ok(b'AAAA' not in open(T+'/cache/telegram.bin','rb').read() or os.name!='nt','bot token encrypted on Windows')
import watch;watch.H=hub
S=dict(t=0,df=200,cpu=99,mp=50,mu=8,mt=32,top=('game',90),ct=60);watch._b.clear();hub.st['state']='work'
ok(watch.judge(S,1000)==[],'busy while making a clip is normal');h1={**S,'ct':88};ok(watch.judge(h1,1000)==[] and 'ซีพียูร้อน 88' in ''.join(watch.judge(h1,1065)) and watch.judge(h1,1200)==[],'heat: waits 60s, warns once')
ok(watch.judge(S,1300)==['ซีพียูเย็นลงแล้ว'],'tells when cool again');hub.st['state']='idle';ok(watch.judge(S,2000)==[] and 'game' in ''.join(watch.judge(S,2700)),'busy without a clip: after 10 min')
e=lambda n,v:n.encode().ljust(1300,b'\0')+struct.pack('<f',v)+b'\0'*20
ok(watch.mahm(e('GPU temperature',55)+e('CPU1 temperature',70)+e('CPU temperature',63.4),3,1324)==63 and watch.mahm(e('GPU temperature',55),1,1324) is None,'reads CPU temperature from Afterburner data')
os.makedirs(T+'/cache',exist_ok=True);now=time.mktime(time.strptime('2026-12-24T20:01','%Y-%m-%dT%H:%M'));wj=T+'/cache/web-state.json';json.dump({'items':{'a':{'ch':'tuppa','title':'EP1','stage':'sched','at':'2026-12-24T20:30','plats':['TikTok','YouTube Shorts'],'posted':{'TikTok':1},'cap':'แคป'},'b':{'stage':'draft','at':'2026-12-24T20:30'}}},open(wj,'w',encoding='utf-8'))
a=watch.reminders(now);b=watch.reminders(now+60);c=watch.reminders(now+1800);ok(len(a)==1 and 'อีก 29 นาที' in a[0] and b==[] and len(c)==1 and 'แคป' in c[0] and 'TikTok' not in c[0],'post reminders: 30 min and on time, once each');os.remove(wj);os.remove(T+'/cache/reminded.json')
import http.server as _hs,threading as _th,json as _j
class _L(_hs.BaseHTTPRequestHandler):
    def do_GET(s): b=_j.dumps({'Text':'PC','Children':[{'Text':'AMD Ryzen 5 2600','Children':[{'Text':'Core (Tctl/Tdie)','Value':'71.5 °C'},{'Text':'Package','Value':'82.0 W'}]},{'Text':'Nuvoton','Children':[{'Text':'Fan #1','Value':'1250 RPM'},{'Text':'Fan #2','Value':'0 RPM'}]},{'Text':'GPU','Children':[{'Text':'GPU Core','Value':'55.0 °C'},{'Text':'GPU Package','Value':'20 W'}]}]}).encode();s.send_response(200);s.end_headers();s.wfile.write(b)
    def log_message(s,*a): pass
_v=_hs.HTTPServer(('127.0.0.1',0),_L);_th.Thread(target=_v.serve_forever,daemon=True).start();os.environ['LHM']=f'http://127.0.0.1:{_v.server_port}/';watch._lhm=0;_h=watch.lhm();ok(_h['ct']==72 and _h['cw']==82 and _h['fan']==[['Fan #1',1250]],'reads temperature, power and fans '+str(_h));os.environ['LHM']='http://127.0.0.1:9/';watch._lhm=0;ok(watch.lhm()=={},'works without the sensor program')
ok(55<=watch.watts({'cpu':3,'gw':12})<=70 and 135<=watch.watts({'cpu':100,'gw':12})<=155,'sensible watts');watch.DAY.clear();watch.HIST.clear();watch._pub[:]=[0,0];_n=1.8e9
for _k in range(0,3601,15): watch.energy({'t':_n+_k,'w':120,'cpu':50,'gt':50},_n+_k)
watch.energy({'t':_n+99999,'w':120,'cpu':50,'gt':50},_n+99999);ok(abs(sum(watch.DAY.values())-120)<1 and watch.HIST[-1][0]==int(_n+99999),'one hour at 120 W is 120 Wh, gaps not counted '+str(watch.DAY));_P=[];_o=hub.patch;hub.patch=lambda i,f,exists=True:_P.append((i,f));watch.publish({'t':_n,'w':120,'cpu':50.4,'df':100.2,'gt':50,'fan':[['Fan #1',1250]]},_n+1e6);watch.publish({'w':1,'df':1},_n+1e6+20);hub.patch=_o;ok(len(_P)==1 and _P[0][0]=='pc-health' and _P[0][1]['fan']==['Fan #1|1250'] and _P[0][1]['w']==120,'sent to the web every 3 minutes')
import away as _a,tempfile as _tf;_D=_tf.mkdtemp();os.makedirs(_D+'/cache')
class _H:
    J=staticmethod(lambda *x:os.path.join(_D,*x));say=staticmethod(print);watch=type('W',(),{'tell':staticmethod(print)})
_a.H=_H;N=1.8e9;ok(_a.order({'do':'off','t':N*1000},N+20)=='off' and _a.order({'do':'off','t':N*1000},N+30) is None,'web command runs once');ok(_a.order({'do':'off','t':(N+50)*1000},N+5000)=='old' and _a.order({'do':'rm','t':(N+90)*1000},N+90) is None and _a.order({},N) is None,'old or unknown commands ignored')
_c=_a.children;_a.children=lambda:None;_x=[];_e=os._exit;os._exit=lambda c:(_x.append(c),_a.STOP.set());_l=_a.LIMIT;_a.LIMIT=3;_a.STOP.clear();_g=_th.Thread(target=_a.guard,args=(.05,));_g.start()
for _k in range(10): _a.tick();time.sleep(.04)
_s=len(_x);_g.join(5);os._exit=_e;_a.LIMIT=_l;_a.STOP.clear();ok(_s==0 and _x==[4],'restarts only when stuck')
os.makedirs(T+'/inbox',exist_ok=True)
def ib(n,ops): p=T+'/inbox/'+n;open(p+'.t','w').write(json.dumps({'ops':ops}));os.replace(p+'.t',p)
ib('a.json',[{'op':'add','id':'ep1','fields':{'ch':'tuppa','title':'EP1','stage':'sched','at':'2026-12-23T20:30'}},{'op':'add','id':'i3','fields':{'title':'ทับ'}},{'op':'update','id':'i3','fields':{'note':'ใหม่'}}])
ib('b.json',[{'op':'update','id':'i3','fields':{'kind':'x'}}])
ib('c.json',[{'op':'art','id':'art-x','ch':'tuppa','t':'เรือ','art':{'back':'<g/>'},'pic':'data:image/jpeg;base64,AA'}]);ib('d.json',[{'op':'art','id':'i1','ch':'tuppa','t':'เรือ','art':{},'pic':'data:image/jpeg;base64,AA'}])
seen=[]
for _ in range(60):
    d,l=dump();c=d['i1']['clip'];s=(c['state'],c.get('pct'));seen.append(s) if s not in seen else 0
    if d['i2']['clip']['state']=='error': break
    time.sleep(.3)
time.sleep(2);d,l=dump();print(seen)
ok(d['i1']['clip']['state']=='done' and d['i1']['stage']=='review' and d['i1']['ready'] and d['i1']['note']=='keep' and d['i1']['thumb'].startswith('data:') and d['i1']['clip']['weak']==[3],'done, fields kept')
ok(d['i2']['clip']['state']=='error','error reported')
m=json.dumps(tg(),ensure_ascii=False);ok('คลิปเสร็จแล้ว: ตอนหนึ่ง' in m and 'ไม่สำเร็จ: พัง' in m,'clip done / failed sent to Telegram')
ok(d.get('ep1',{}).get('title')=='EP1' and d['i3']['title']=='เฉยๆ' and d['i3']['note']=='ใหม่','inbox add/skip/update')
ok(d['art-x']['kind']=='art' and d['art-x']['art']=={'back':'<g/>'} and 'kind' not in d['i1'] and os.path.exists(T+'/inbox/error/d.json'),'picture from chat goes to the library only')
ok([w['t'] for w in json.load(open(T+'/cache/web-state.json',encoding='utf-8')).get('want',[])]==[w['t'] for w in d.get('want-scenes',{}).get('list',[])],'waiting pictures readable from chat')
ok('kind' not in d['i3'] and os.path.exists(T+'/inbox/error/b.json'),'forbidden field refused')
ok(d['pc-status']['kind']=='pc' and not [x for x in l if str(x).startswith('NOMASK')],'heartbeat, no unmasked write')
ok('ep1' in json.load(open(T+'/cache/web-state.json',encoding='utf-8'))['items'],'snapshot')
r=req('/item/i1');u=r[1]['Location'];pg=req(u)[2].decode();v=pg.split('src="')[1].split('"')[0]
r=req(v,h={'Range':'bytes=10-19'});ok(r[0]==206 and r[2]==bytes(range(10,20)),'range video')
ok(req('/clips/..%2f..%2fcache/link2.bin')[0]==403 ,'no traversal')
ok('%E0%B9%80%E0%B8%88%E0%B9%8B%E0%B8%87%E0%B9%80%E0%B8%88%E0%B8%AD%E0%B8%9C%E0%B8%B5' in u and d['i1']['clip']['folder']=='เจ๋งเจอผี/ตอนหนึ่ง','per-channel folder');ok('เจ๋งเจอผี' in req('/')[2].decode() and 'ตอนหนึ่ง' in req('/clips/'+P.quote('เจ๋งเจอผี')+'/')[2].decode(),'browse by channel')
put('p1',{'kind':'product','ch':'hl','title':'ชั้นวาง 3/4','price':'129'});put('h1',{'ch':'hl','title':'คลิปไม่มีวิดีโอ','clip':{'state':'queued','t':5},'proj':{**pj,'foot':'p1'}});time.sleep(5);d,l=dump()
fd=T+'/สินค้า/ชั้นวาง 3 4';ok(os.path.isdir(fd) and d['p1']['foot']==0 and d['p1']['dir']=='ชั้นวาง 3 4' and d['p1']['price']=='129','product folder made');ok(d['h1']['clip']['state']=='error' and 'วิดีโอ' in d['h1']['clip']['error'],'no footage -> clear message')
open(fd+'/a.mp4','wb').write(b'x');open(fd+'/note.txt','w').write('x');put('h1',{**d['h1'],'clip':{'state':'queued','t':6}});time.sleep(9);d,l=dump();ok(d['p1']['foot']==1,'footage counted');ok(d['h1']['clip']['state']=='done' and os.path.samefile(json.load(open(T+'/foot.txt')),fd),'clip made from that folder');ok(req('/foot/zzz')[0]==404 and req('/foot/..%2f..')[0]==404,'only known product folders open')
ok(not os.path.exists(T+'/cache/auto.txt'),'no browser unless switched on');put('auto-cfg',{'kind':'cfg','fish':True});time.sleep(4);ok(os.path.exists(T+'/cache/auto.txt'),'low stock opens the web once')
# ---------- YouTube ----------
gy=subprocess.Popen([sys.executable,HERE+'/fake_yt.py']);time.sleep(1);ys=lambda **k:U.urlopen(U.Request('http://127.0.0.1:9912/_s',json.dumps(k).encode(),method='PUT'));yg=lambda:json.load(U.urlopen('http://127.0.0.1:9912/_s'))
yf=lambda **k:req('/youtube',P.urlencode(k).encode());yn=lambda:re.search(r'name=nonce value="([^"]+)"',req('/youtube')[2].decode())[1];CI='123-abc.apps.googleusercontent.com'
ok(yf(nonce='x',id=CI,sec='S'*24)[0]==403,'youtube form needs nonce');ok('ไม่ถูกแบบ' in yf(nonce=yn(),id='hi',sec='x')[2].decode(),'bad client id explained');yf(nonce=yn(),id=CI,sec='S'*24)
yf(nonce=yn(),off='all');os.makedirs(T+'/dl',exist_ok=True);jd=lambda n,p,k='installed':open(T+'/dl/client_secret_'+n+'.json','w').write(json.dumps({k:{'project_id':p,'client_id':CI,'client_secret':'S'*24}}));jd('1','other');jd('2','sailom-content-hub','web');ok('Download JSON' in req('/youtube')[2].decode(),'other projects files ignored');jd('3','sailom-content-hub');ok('ได้ไฟล์รหัสแล้ว' in req('/youtube')[2].decode(),'picks up our key file by itself')
ok('S'*24 not in req('/youtube')[2].decode() and (os.name!='nt' or b'SSSS' not in open(T+'/cache/yt.bin','rb').read()),'secret never shown, encrypted on Windows')
def link(k):
    u=yf(nonce=yn(),go=k)[1]['Location'];s=P.parse_qs(P.urlparse(u).query);assert 'force-ssl' not in s['scope'][0];return req('/youtube/back?'+P.urlencode({'state':s['state'][0],'code':'C'}))[2].decode()
ok('หมดอายุ' in req('/youtube/back?state=evil&code=C')[2].decode(),'forged return refused');ok('เลือกผิดช่อง' in link('tuppa'),'wrong channel refused')
C1={'snippet':{'title':'เจ๋งเจอผี'},'contentDetails':{'relatedPlaylists':{'uploads':'UU1'}}};ys(ch={'id':'UCNwt0Iz8T5Djkh2k2UHpf_w',**C1});ok('เชื่อมแล้ว: เจ๋งเจอผี' in link('tuppa'),'right channel linked')
json.dump({'web':{'project_id':'sailom-content-hub','client_id':CI,'client_secret':'S'*24,'redirect_uris':['http://127.0.0.1:9911/_dump']}},open(T+'/dl/client_secret_9.json','w'))
now=lambda:int(time.time()*1000);put('yt-link',{'kind':'cfg','ask':'tuppa','for':'tuppa','t':now()});time.sleep(3);z=dump()[0]['yt-link'];qs=P.parse_qs(P.urlparse(z['url']).query);ok(qs['redirect_uri'][0]=='http://127.0.0.1:9911/_dump' and z['ask']=='','web asks, PC makes the Google link')
put('yt-link',{'kind':'cfg','code':'C','state':'evil','for':'tuppa','t':now()});time.sleep(3);z=dump()[0]['yt-link'];ok(not z['ok'] and 'หมดอายุ' in z['msg'],'forged code from web refused')
put('yt-link',{'kind':'cfg','ask':'tuppa','for':'tuppa','t':now()});time.sleep(3);z=dump()[0]['yt-link'];st_=P.parse_qs(P.urlparse(z['url']).query)['state'][0];put('yt-link',{'kind':'cfg','code':'C','state':st_,'for':'tuppa','t':now()});time.sleep(3);d,l=dump();z=d['yt-link'];ok(z['ok'] and 'เจ๋งเจอผี' in z['msg'] and z['code']=='' and d['pc-status']['yt']==['tuppa'],'linked from the web, code wiped')
at=lambda h:time.strftime('%Y-%m-%dT%H:%M',time.localtime(time.time()+h*3600));d,l=dump();Y={**d['i1'],'stage':'sched','plats':['YouTube Shorts'],'cap':'แคปชั่น <b> #ผีไทย','at':at(3)};open(T+'/clips/เจ๋งเจอผี/ตอนหนึ่ง/ตอนหนึ่ง แนวตั้ง.mp4','wb').write(b'v'*5000);ys(fail=1)
put('i1',Y);time.sleep(4);d,l=dump();ok(d['i1']['yt']['state']=='error' and 'โควตา' in d['i1']['yt']['msg'],'quota error shown');ys(fail=0);put('i1',Y);put('y2',{**Y,'title':'ไกลไป','at':at(90)});put('y3',{**Y,'title':'เลยเวลา','at':at(-1)});put('y4',{**Y,'title':'ไม่ลงยูทูบ','plats':['TikTok']});time.sleep(7)
d,l=dump();g=yg();b=g['up'][0];y=d['i1']['yt'];ok(len(g['up'])==1 and y['state']=='sched' and y['id']=='vid1' and g['v']['vid1']['n']==5000,'uploaded once, only the due clip')
ok(b['status']['privacyStatus']=='private' and b['status']['publishAt']==time.strftime('%Y-%m-%dT%H:%M:00Z',time.gmtime(time.mktime(time.strptime(Y['at'],'%Y-%m-%dT%H:%M')))) and b['status']['selfDeclaredMadeForKids'] is False and b['status']['containsSyntheticMedia'] and '<' not in b['snippet']['description'] and b['snippet']['tags']==['ผีไทย'],'private + scheduled, not for kids, AI label');ok(d['i1'].get('note')=='keep','item fields kept')
g['v']['vid1']['b']['status']={'privacyStatus':'public'};ys(v=g['v']);put('i1',{**d['i1'],'yt':{**y,'at':at(-.01),'thumb':False}});time.sleep(4);d,l=dump();ok(d['i1']['yt']['state']=='public' and d['i1']['stage']=='posted' and d['i1']['posted'].get('YouTube Shorts'),'ticks posted when public')
put('i1',{**Y,'at':at(4)});time.sleep(4);d,l=dump();ok(len(yg()['up'])==1 and d['i1']['yt']['id']=='vid1','already on YouTube: never uploaded twice');[put(k,{**Y,'stage':'draft'}) for k in('i1','y2','y3','y4')]
open(T+'/clips/เจ๋งเจอผี/ตอนหนึ่ง/ตอนหนึ่ง แนวนอน.mp4','wb').write(b'h'*7777);put('i1',{**Y,'title':'ตอนหนึ่ง เต็มเรื่อง','plats':['YouTube คลิปยาว'],'at':at(5)});time.sleep(4);d,l=dump();ok(yg()['v'][d['i1']['yt']['id']]['n']==7777,'long clip uses the horizontal file');put('i1',{**Y,'stage':'draft'})
open(T+'/clips/เจ๋งเจอผี/ตอนหนึ่ง/ตอนหนึ่ง ปกแนวตั้ง.jpg','wb').write(b'c'*333);ys(nophone=1);put('i1',{**Y,'stage':'posted','yt':{'id':'vid1','state':'public','at':at(-2),'thumb':'ไม่ได้'}});time.sleep(5);d,l=dump();a=d['i1']['yt']['thumb'];ys(nophone=0);time.sleep(6);d,l=dump();ok(a=='ไม่ได้' and d['i1']['yt']['thumb'] is True and d['i1']['stage']=='posted' and yg()['th'][-1]==333,'cover retried by itself once the phone is verified');put('i1',{**Y,'stage':'draft'})
ok(d['pc-status']['yt']==['tuppa'],'web knows which channel is linked');gy.kill()
# ---------- Facebook ----------
gf=subprocess.Popen([sys.executable,HERE+'/fake_fb.py']);time.sleep(1);fs=lambda **k:U.urlopen(U.Request('http://127.0.0.1:9913/_s',json.dumps(k).encode(),method='PUT'));fg=lambda:json.load(U.urlopen('http://127.0.0.1:9913/_s'))
ff=lambda **k:req('/facebook',P.urlencode(k).encode());fn=lambda:re.search(r'name=nonce value="([^"]+)"',req('/facebook')[2].decode())[1];ft=lambda sec='a'*32:ff(nonce=fn(),id='123456789',sec=sec,tok='E'*60)[2].decode()
ok(ff(nonce='x',id='1')[0]==403,'facebook form needs nonce');ok('ไม่ถูกแบบ' in ff(nonce=fn(),id='abc',sec='x',tok='y')[2].decode() and 'bad secret' in ft('b'*32),'bad values explained')
fs(perm=0);ok('pages_manage_posts' in ft(),'missing permission named');fs(perm=1);h_=ft();raw=open(T+'/cache/fb.bin','rb').read();ok('เชื่อมแล้ว: เจ๋งเจอผี' in h_ and 'ร้านอื่น' not in h_ and b'a'*32 not in raw and b'E'*60 not in raw and b'PX' not in raw and 'PAGE1' not in h_,'only our page kept; secret and personal token thrown away')
Z={**Y,'plats':['Facebook Reels'],'cap':'แคปชั่นยาวพอสำหรับเทียบว่าลงซ้ำไหม','at':at(3)};open(T+'/clips/เจ๋งเจอผี/ตอนหนึ่ง/ตอนหนึ่ง ปกแนวตั้ง.jpg','wb').write(b'j'*50);put('i1',Z);put('f2',{**Z,'at':at(90)});put('f3',{**Z,'ch':'hl','proj':{'mode':'cart'}});time.sleep(5);d,l=dump();g=fg()
ok(g['n']==1 and d['i1']['fb']['state']=='sched' and g['v']['fb1']['scheduled_publish_time']==int(time.mktime(time.strptime(Z['at'],'%Y-%m-%dT%H:%M'))) and 'name="thumb"' in g['body'] and 'false' in g['body'],'facebook: scheduled once with cover, others wait')
g['v']['fb1']['published']=True;fs(v=g['v']);put('i1',{**d['i1'],'fb':{**d['i1']['fb'],'at':at(-.01)}});time.sleep(4);d,l=dump();ok(d['i1']['stage']=='posted' and d['i1']['posted'].get('Facebook Reels'),'facebook: ticks posted')
fs(sched=[{'id':'1_7','message':Z['cap']}]);put('i1',{**Z,'at':at(4)});time.sleep(4);d,l=dump();ok(fg()['n']==1 and d['i1']['fb']['state']=='own','facebook: owner scheduled it himself, no duplicate')
fs(bad=1,sched=[]);put('i1',{**Z,'at':at(5)});time.sleep(4);d,l=dump();ok(fg()['n']==1 and 'ยังไม่เชื่อม' in req('/facebook')[2].decode() and d['pc-status']['fb']==[],'expired page access asks to reconnect');[put(k,{**Z,'stage':'draft'}) for k in('i1','f2','f3')];gf.kill()
two=subprocess.run([sys.executable,T+'/studio/hub.py'],capture_output=True,text=True,encoding='utf-8',timeout=20);ok('เปิดอยู่แล้ว' in two.stdout,'single instance')
ok('SECRETKEY' not in open(T+'/cache/web-state.json',encoding='utf-8').read(),'AI key never copied to the PC');ok(b'RT' not in open(T+'/cache/link2.bin','rb').read() or os.name!='nt','token encrypted on Windows');h.kill();h.wait();os.makedirs(T+'/clips/เก่า');open(T+'/clips/เก่า/.item','w').write('i3');put('i3',{'ch':'fish','title':'เก่า','clip':{'state':'done'}});put('i4',{'title':'ค้าง','stage':'draft','clip':{'state':'working','pc':hub.socket.gethostname()},'proj':pj})
h=subprocess.Popen([sys.executable,T+'/studio/hub.py'],stdout=log,stderr=log);time.sleep(9);ok(dump()[0]['i4']['clip']['state']=='done','resumes after restart, still linked')
ok(os.path.exists(T+'/clips/ปลากินยัง/เก่า/.item') and dump()[0]['i3']['clip']['folder']=='ปลากินยัง/เก่า','old clip moved to its channel')
os.utime(T+'/studio/hub.py',(1,1));time.sleep(9);n1=open(T+'/hub.log',encoding='utf-8').read().count('เชื่อมกับเว็บแล้ว');says({'chat':{'id':7,'type':'private'},'text':'สถานะ'});k0=sum('ดิสก์เหลือ' in str(x) and 'คอม ' in str(x) for x in tg());time.sleep(3);k1=sum('ดิสก์เหลือ' in str(x) and 'คอม ' in str(x) for x in tg());ok(k1-k0==1,'one answer after restart');ok(n1==3 and req('/')[0]==200,'restarts itself after update')
subprocess.run(['taskkill','/F','/T','/PID',str(h.pid)] if os.name=='nt' else ['pkill','-f',T+'/studio/hub.py'],capture_output=True)
h.kill();f.kill();print(open(T+'/hub.log',encoding='utf-8',errors='replace').read()[-1800:])

if BAD: print('::error::'+', '.join(BAD));sys.exit(1)
print('::notice::hub OK on '+os.name)
