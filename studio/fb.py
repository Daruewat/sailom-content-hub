"""ส่งคลิปขึ้นเพจ Facebook เองตามเวลาที่ตั้งในเว็บ (ตั้งเวลาไว้ใน Facebook คอมดับก็ยังลง)
ใช้ช่องทาง videos เพราะ Reels API รับแค่ 90 วินาที ส่วนวิดีโอแนวตั้งในเพจแสดงเป็น Reels อยู่แล้ว และใส่ปกได้
เก็บแค่สิทธิ์ของเพจที่ชื่อตรงกับช่องเรา เข้ารหัสในคอมเครื่องนี้ ไม่เก็บ App secret กับสิทธิ์บัญชีส่วนตัว"""
import glob,html,json,os,re,secrets,threading,time,urllib.error,urllib.parse,urllib.request
API=os.environ.get('FB_API','https://graph.facebook.com/v26.0');UP=os.environ.get('FB_UP','https://graph-video.facebook.com/v26.0')
CAN=('tuppa','fish','pj','lr','hl');PL='Facebook Reels';AHEAD=48*3600;STEP=float(os.environ.get('FB_STEP',120));NEED={'pages_show_list','pages_read_engagement','pages_manage_posts'}
C={};STOP=threading.Event();LK=threading.RLock();H=None
class Lost(Exception): pass
F_=lambda:H.J('cache','fb.bin')
def load():
    try: C.update(json.loads(H.dpapi(open(F_(),'rb').read(),False).decode()))
    except (OSError,ValueError): pass
def store():
    with open(F_(),'wb') as f: f.write(H.dpapi(json.dumps(C).encode(),True))
    if not H.NT: os.chmod(F_(),0o600)
def on(): return [k for k in CAN if C.get(k,{}).get('tok')]
def why(e):
    try: r=json.load(e)['error'];return r.get('code',0),str(r.get('error_user_msg') or r.get('message',''))[:140]
    except Exception: return 0,''
def get(path,tok,**q):
    q['access_token']=tok;return json.load(urllib.request.urlopen(f'{API}/{path}?'+urllib.parse.urlencode(q),timeout=40))
def call(k,f):
    """เรียก Facebook ในนามเพจ สิทธิ์ใช้ไม่ได้แล้วให้บอกเจ้าของเชื่อมใหม่"""
    try: return f(C[k]['tok'])
    except urllib.error.HTTPError as e:
        c,m=why(e)
        if c==190: C.pop(k,None);store();raise Lost(k)
        raise ValueError(f'{c} {m}' if m else f'Facebook ตอบ {e.code}')
# ---------- หน้าเชื่อมในเครื่อง ----------
def page(msg='',nonce=''):
    from yt import BT,IN
    m=f'<p style="color:#ffc21a">{html.escape(msg)}</p>' if msg else '';n=f'<input type=hidden name=nonce value="{nonce}">';F='<form method=post action=/facebook style="margin:12px 0">'
    o=''.join(f'<li>{H.CHN[k]}: '+(f'เชื่อมแล้ว ({html.escape(C[k]["name"])})' if k in on() else 'ยังไม่เชื่อม')+'</li>' for k in CAN)
    return f'<h1>ลง Facebook อัตโนมัติ</h1>{m}<ul>{o}</ul><h2>{"เชื่อมใหม่ หรือเพิ่มเพจ" if on() else "เชื่อมเพจ"}</h2><p>วางค่าจาก Meta for Developers ใช้ครั้งเดียวตอนเชื่อม ไม่เก็บ App secret ไว้ อย่าส่งให้ใครหรือวางในแชท</p>{F}{n}<input name=id placeholder="App ID" {IN}><input type=password name=sec placeholder="App secret" {IN}><input type=password name=tok placeholder="Access token จาก Graph API Explorer" {IN}><button {BT}>เชื่อมเพจ</button></form>'+(f'<hr>{F}{n}<button {BT} name=off value=all>เลิกเชื่อมทั้งหมด</button></form>' if on() else '')
def post(q):
    g=lambda k:q.get(k,[''])[0].strip()
    with LK:
        if g('off')=='all': C.clear();store();return 'เลิกเชื่อมแล้ว'
        i,s,t=g('id'),g('sec'),g('tok')
        if not re.fullmatch(r'\d{6,25}',i) or not re.fullmatch(r'[0-9a-f]{32}',s) or not re.fullmatch(r'[A-Za-z0-9]{40,}',t): return 'ค่าที่วางไม่ถูกแบบ ก๊อปมาใหม่ให้ครบทั้ง 3 ช่อง'
        try:
            u=get('oauth/access_token',t,grant_type='fb_exchange_token',client_id=i,client_secret=s,fb_exchange_token=t)['access_token']   # อายุยาว เพื่อให้สิทธิ์เพจไม่หมดอายุ
            ok={p['permission'] for p in get('me/permissions',u)['data'] if p['status']=='granted'};L=get('me/accounts',u,fields='id,name,access_token,tasks',limit=100)['data']
        except urllib.error.HTTPError as e: return 'Facebook ไม่ยอมรับ: '+(why(e)[1] or str(e.code))
        if NEED-ok: return 'ยังขาดสิทธิ์ '+', '.join(sorted(NEED-ok))+' เพิ่มใน Graph API Explorer แล้วสร้าง token ใหม่'
        nm=lambda x:re.sub(r'\s+','',x);got=[]
        for k in CAN:
            p=next((p for p in L if nm(p['name'])==nm(H.CHN[k]) and 'CREATE_CONTENT' in p.get('tasks',[])),None)
            if p: C[k]={'id':p['id'],'name':p['name'],'tok':p['access_token']};got.append(p['name'])
        if not got: return 'ไม่พบเพจของเรา ตอนสร้าง token ต้องเลือกเพจทุกช่อง เช่น เจ๋งเจอผี ห้องเล็กเป๊ะ ร้านป้าแจ๋ว ด้วย'
        store();H.say('เชื่อมเพจ Facebook แล้ว',', '.join(got));return 'เชื่อมแล้ว: '+', '.join(got)
# ---------- ส่งคลิป ----------
def ts(at): return time.mktime(time.strptime(at[:16],'%Y-%m-%dT%H:%M'))
def key(t): return re.sub(r'\s+','',str(t or ''))[:60]
def already(k,it):
    """กันลงซ้ำ: เจ้าของอาจตั้งเวลาเองไว้แล้ว เทียบจากต้นแคปชั่น"""
    c=key(it.get('cap'));P=C[k]['id']
    if len(c)<15: return None
    for path,f in((f'{P}/scheduled_posts','id,message'),(f'{P}/videos','id,description')):
        for x in call(k,lambda t:get(path,t,fields=f,limit=50)).get('data',[]):
            if key(x.get('message') or x.get('description'))==c: return x['id']
def upload(k,it,v,cov):
    b=secrets.token_hex(16);o=b''
    f={'title':it['title'][:200],'description':str(it.get('cap') or '')[:5000],'published':'false','scheduled_publish_time':str(int(ts(it['at'])))}
    for a,x in f.items(): o+=f'--{b}\r\nContent-Disposition: form-data; name="{a}"\r\nContent-Type: text/plain; charset=utf-8\r\n\r\n{x}\r\n'.encode()
    for a,p,m in(('source',v,'video/mp4'),('thumb',cov,'image/jpeg')):
        if p: o+=f'--{b}\r\nContent-Disposition: form-data; name="{a}"; filename="{a}{os.path.splitext(p)[1]}"\r\nContent-Type: {m}\r\n\r\n'.encode()+open(p,'rb').read()+b'\r\n'
    o+=f'--{b}--\r\n'.encode()
    return call(k,lambda t:json.load(urllib.request.urlopen(urllib.request.Request(f'{UP}/{C[k]["id"]}/videos',o,{'Authorization':'Bearer '+t,'Content-Type':'multipart/form-data; boundary='+b}),timeout=1800)))['id']
def setfb(i,**k):
    with H.LK: it=H.doc(H.api('GET','/items/'+urllib.parse.quote(i,safe='')))[1];H.patch(i,{'fb':{**(it.get('fb') or {}),**k}});return it
def send(i,it):
    k=it['ch'];o=H.home(i);g=lambda s:(glob.glob(glob.escape(o)+s) or [None])[0] if o else None;v=g('/* แนวตั้ง.mp4') or g('/* แนวนอน.mp4')
    if not v: setfb(i,state='error',msg='ไม่พบไฟล์คลิปในคอม',t=int(time.time()));return
    try:
        x=already(k,it)
        if x: setfb(i,id=x,state='own',msg='',at=it['at'],t=int(time.time()));H.say('มีในเพจอยู่แล้ว ไม่ส่งซ้ำ',it['title']);return
        setfb(i,state='up',at=it['at'],t=int(time.time()));H.say('กำลังส่งขึ้น Facebook',it['title']);x=upload(k,it,v,g('/*ปกแนวตั้ง.jpg' if ' แนวตั้ง' in v else '/*ปกแนวนอน.jpg'))
    except ValueError as e: H.say('ส่งขึ้น Facebook ไม่สำเร็จ',e);setfb(i,state='error',msg=str(e)[:160],t=int(time.time()));return
    setfb(i,id=x,state='sched',msg='',at=it['at'],t=int(time.time()));H.say('อยู่ใน Facebook แล้ว รอเผยแพร่',it['title']);H.watch.tell('ส่งขึ้น Facebook แล้ว รอเผยแพร่ตามเวลา: '+it['title'])
def follow(i,it):
    y=it['fb'];k=it['ch']
    try: s=call(k,lambda t:get(y['id'],t,fields='published,scheduled_publish_time,permalink_url' if y['state']!='own' else 'id'))
    except ValueError as e: s={'bad':str(e)}
    late=time.time()>ts(y['at'])+1800
    if s.get('published') is True or y['state']=='own' and not s.get('bad') and time.time()>ts(y['at'])+300:
        with H.LK:
            c=H.doc(H.api('GET','/items/'+urllib.parse.quote(i,safe='')))[1];ps={**(c.get('posted') or {})};ps.setdefault(PL,int(time.time()*1000));f={'posted':ps,'fb':{**c['fb'],'state':'public','msg':'','url':s.get('permalink_url','')}}
            if all(p in ps for p in c.get('plats') or [PL]): f.update(stage='posted',postedAt=int(time.time()*1000))
            H.patch(i,f)
        H.say('เผยแพร่ใน Facebook แล้ว',it['title']);H.watch.tell('ลง Facebook แล้ว: '+it['title'])
    elif late and y['state']!='error': setfb(i,state='error',msg='ถึงเวลาแล้วแต่ยังไม่ขึ้นในเพจ เปิดเพจดู');H.watch.tell('Facebook ยังไม่ลงคลิปนี้: '+it['title'])
    elif s.get('scheduled_publish_time'):
        a=s['scheduled_publish_time'];a=time.strftime('%Y-%m-%dT%H:%M',time.localtime(a)) if isinstance(a,(int,float)) else y['at']
        if a!=y['at']: setfb(i,at=a)
def tick(now=None):
    now=now or time.time()
    r=H.api('POST',':runQuery',{'structuredQuery':{**H.pick(['kind','stage','ch','title','cap','plats','at','clip.state','posted','yt','fb','proj.mode']),'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'stage'},'op':'EQUAL','value':H.enc('sched')}},'limit':60}})
    for i,it in (H.doc(x['document']) for x in r if 'document' in x):
        k=it.get('ch');y=it.get('fb') or {}
        if k not in on() or PL not in(it.get('plats') or []) or it.get('kind') or k=='hl' and (it.get('proj') or {}).get('mode') not in('link','pics'): continue   # คลิปปักตะกร้าต้องลงเอง
        try:
            if y.get('id'):
                if y.get('state')!='public' and (now>ts(y['at'])-60 or int(now)%1800<STEP): follow(i,it)
            elif it.get('at') and (it.get('clip') or {}).get('state')=='done' and not (it.get('posted') or {}).get(PL) and 1200<ts(it['at'])-now<AHEAD and (y.get('state') not in('error','up') or now-y.get('t',0)>3600): send(i,it)
        except Lost: H.say('สิทธิ์เพจ Facebook ใช้ไม่ได้แล้ว เชื่อมใหม่ที่',f'http://127.0.0.1:{H.PORT}/facebook');H.watch.tell('สิทธิ์เพจ Facebook ใช้ไม่ได้แล้ว เปิดหน้าเชื่อมบนคอมแล้วเชื่อมใหม่');H.beat(force=True)
def loop():
    while not STOP.wait(STEP):
        if not on(): continue
        try: tick()
        except (OSError,ValueError,H.Unlinked) as e: H.say('Facebook รอรอบหน้า',type(e).__name__,getattr(e,'code',''))
        except Exception as e: H.say('ตัวส่ง Facebook สะดุด ทำต่อ',type(e).__name__,e)
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;load();threading.Thread(target=loop,daemon=True).start();H.say('ลง Facebook อัตโนมัติ: '+', '.join(H.CHN[k] for k in on()) if on() else f'อยากให้ลง Facebook เอง เปิด http://127.0.0.1:{H.PORT}/facebook')
