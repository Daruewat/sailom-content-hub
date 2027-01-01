"""ส่งคลิปขึ้น YouTube เองตามเวลาที่ตั้งในเว็บ (ลงแบบส่วนตัว + ตั้งเวลาเผยแพร่ ให้ YouTube เปิดเองตรงเวลา คอมดับก็ยังลง)
สิทธิ์ที่ขอ: อัปโหลด กับ อ่านข้อมูลช่อง เท่านั้น ลบหรือแก้คลิปเดิมไม่ได้ เก็บเข้ารหัสในคอมเครื่องนี้"""
import base64,glob,hashlib,html,json,os,re,secrets,threading,time,urllib.error,urllib.parse,urllib.request
G=os.environ.get('YT_AUTH','https://accounts.google.com/o/oauth2/v2/auth');TK=os.environ.get('YT_TOKEN','https://oauth2.googleapis.com/token');API=os.environ.get('YT_API','https://www.googleapis.com')
SCOPE='https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly'
OWN={'tuppa':'UCNwt0Iz8T5Djkh2k2UHpf_w'}                      # ช่องที่รู้ตัวแล้ว ต้องตรง ID เท่านั้น
CAN=('tuppa','fish','pj','lr');PL='YouTube Shorts';LONG='YouTube คลิปยาว';AHEAD=48*3600;STEP=float(os.environ.get('YT_STEP',120))
C={};A={};ST={};STOP=threading.Event();LK=threading.RLock();H=None
class Lost(Exception): pass
F_=lambda:H.J('cache','yt.bin')
def load():
    try: C.update(json.loads(H.dpapi(open(F_(),'rb').read(),False).decode()))
    except (OSError,ValueError): pass
def store():
    with open(F_(),'wb') as f: f.write(H.dpapi(json.dumps(C).encode(),True))
    if not H.NT: os.chmod(F_(),0o600)
def on(): return [k for k in CAN if C.get('ch',{}).get(k,{}).get('rt')]
def form(d):
    q=urllib.request.Request(TK,urllib.parse.urlencode({'client_id':C['id'],'client_secret':C['sec'],**d}).encode());return json.load(urllib.request.urlopen(q,timeout=40))
def token(k):
    a=A.get(k)
    if a and time.time()<a[1]: return a[0]
    try: j=form({'grant_type':'refresh_token','refresh_token':C['ch'][k]['rt']})
    except urllib.error.HTTPError as e:
        if e.code in(400,401,403): C['ch'][k].pop('rt',None);store();raise Lost(k)
        raise
    A[k]=(j['access_token'],time.time()+int(j.get('expires_in',3600))-120);return A[k][0]
def api(tok,path,**q): return json.load(urllib.request.urlopen(urllib.request.Request(f'{API}/youtube/v3/{path}?'+urllib.parse.urlencode(q),headers={'Authorization':'Bearer '+tok}),timeout=40))
def mine(tok):
    L=api(tok,'channels',part='id,snippet,contentDetails',mine='true').get('items') or []
    if not L: raise ValueError('บัญชีนี้ไม่มีช่อง YouTube')
    return L[0]
# ---------- หน้าเชื่อมในเครื่อง ----------
BT='style="font:inherit;padding:10px 20px;border-radius:999px;border:0;background:#ffc21a;color:#1a1200;cursor:pointer;text-decoration:none;display:inline-block"';IN='autocomplete=off style="font:inherit;width:100%;box-sizing:border-box;padding:12px;border-radius:10px;border:1px solid #444;background:#1b1f24;color:#fff;margin:0 0 12px"'
def pickup():
    """หยิบไฟล์ client_secret ที่เจ้าของเพิ่งโหลดจาก Google Cloud ในโฟลเดอร์ Downloads เฉพาะของโปรเจกต์เรา ไม่ต้องก๊อปวาง"""
    D=os.environ.get('YT_DL') or os.path.join(os.path.expanduser('~'),'Downloads')
    for f in sorted(glob.glob(os.path.join(glob.escape(D),'client_secret*.json')),key=os.path.getmtime,reverse=True):
        try: j=json.load(open(f,encoding='utf-8'));w='web' in j;j=j.get('web') or j.get('installed') or {}
        except (OSError,ValueError,AttributeError): continue
        if w and H.WEB not in j.get('redirect_uris',[]) or not w and C.get('id'): continue
        if j.get('project_id')=='sailom-content-hub' and re.fullmatch(r'[\w-]+\.apps\.googleusercontent\.com',j.get('client_id','')) and re.fullmatch(r'[\w-]{10,80}',j.get('client_secret','')):
            with LK: C.clear();C.update(id=j['client_id'],sec=j['client_secret'],web=w,ch={});store()
            H.say('ได้ไฟล์รหัส YouTube แล้ว');return os.path.basename(f)
def page(msg='',nonce=''):
    if not C.get('web'):
        f=pickup()
        if f: msg=f'ได้ไฟล์รหัสแล้ว กดเชื่อมช่องได้เลย เสร็จแล้วลบไฟล์ {f} ใน Downloads ทิ้งได้'
    m=f'<p style="color:#ffc21a">{html.escape(msg)}</p>' if msg else '';n=f'<input type=hidden name=nonce value="{nonce}">';F='<form method=post action=/youtube style="margin:12px 0">'
    if not C.get('id'): return f'<meta http-equiv=refresh content="6"><h1>ลง YouTube อัตโนมัติ</h1>{m}<p>กด <b>Download JSON</b> ในหน้า Google Cloud แล้วเปิดหน้านี้ค้างไว้ โปรแกรมจะหยิบไฟล์เอง</p><details><summary>หรือวางเอง</summary><p>วาง Client ID และ Client secret ที่ได้จาก Google Cloud ตรงนี้ เก็บแบบเข้ารหัสในคอมเครื่องนี้เท่านั้น อย่าส่งให้ใครหรือวางในแชท</p>{F}{n}<input name=id placeholder="Client ID (ลงท้าย .apps.googleusercontent.com)" {IN}><input type=password name=sec placeholder="Client secret" {IN}><button {BT}>บันทึก</button></form></details>'
    o=''
    for k in CAN:
        c=C.get('ch',{}).get(k,{});nm=H.CHN[k]
        o+=f'<h2>{nm}</h2>'+(f'<p>เชื่อมแล้ว: {html.escape(c.get("title",""))} คลิปที่อนุมัติและตั้งเวลาแล้วจะขึ้น YouTube เอง</p>{F}{n}<button {BT} name=off value={k}>เลิกเชื่อม</button></form>' if c.get('rt') else f'{F}{n}<button {BT} name=go value={k}>เชื่อมช่องนี้</button></form>')
    return f'<h1>ลง YouTube อัตโนมัติ</h1>{m}<p>ตอน Google ถาม ให้เลือก<b>ช่องที่ชื่อตรงกัน</b> และติ๊กอนุญาตให้ครบทุกช่อง</p>{o}<hr>{F}{n}<button {BT} name=off value=all>ล้างค่าทั้งหมด</button></form>'
def ask(k):
    s,v=secrets.token_urlsafe(24),secrets.token_urlsafe(48);ST.clear();ST.update(s=s,v=v,k=k,t=time.time());return G+'?'+urllib.parse.urlencode({'client_id':C['id'],'redirect_uri':back(),'response_type':'code','scope':SCOPE,'access_type':'offline','prompt':'consent select_account','state':s,'code_challenge':base64.urlsafe_b64encode(hashlib.sha256(v.encode()).digest()).decode().rstrip('='),'code_challenge_method':'S256'})
def post(q):
    """คืน (ข้อความ, ลิงก์ให้ไปต่อ)"""
    g=lambda k:q.get(k,[''])[0].strip()
    with LK:
        if g('off')=='all': C.clear();A.clear();store();return 'ล้างแล้ว',None
        if g('off') in CAN: C.get('ch',{}).pop(g('off'),None);A.pop(g('off'),None);store();return 'เลิกเชื่อมแล้ว',None
        if g('go') in CAN and C.get('id'):
            return '',ask(g('go'))
        i,s=g('id'),g('sec')
        if not re.fullmatch(r'[\w-]+\.apps\.googleusercontent\.com',i) or not re.fullmatch(r'[\w-]{10,80}',s): return 'Client ID หรือ secret ไม่ถูกแบบ ก๊อปมาใหม่ให้ครบ',None
        C.clear();C.update(id=i,sec=s,ch={});store();return 'บันทึกแล้ว กดเชื่อมช่องได้เลย',None
def back(): return H.WEB if C.get('web') else f'http://127.0.0.1:{H.PORT}/youtube/back'
def arrive(q):
    g=lambda k:q.get(k,[''])[0]
    with LK:
        s=dict(ST);ST.clear()
        if not s or not secrets.compare_digest(g('state').encode(),s['s'].encode()) or time.time()-s['t']>900: return 'ลิงก์หมดอายุ กดเชื่อมใหม่'
        if g('error') or not g('code'): return 'ยังไม่ได้อนุญาต กดเชื่อมใหม่ได้'
        try: j=form({'grant_type':'authorization_code','code':g('code'),'redirect_uri':back(),'code_verifier':s['v']})
        except urllib.error.HTTPError as e: H.say('เชื่อม YouTube ไม่ผ่าน',e.code);return 'Google ไม่ยอมรับ ตรวจ Client ID กับ secret แล้วลองใหม่'
        if not all(x in j.get('scope','') for x in SCOPE.split()): return 'ติ๊กอนุญาตไม่ครบ กดเชื่อมใหม่แล้วติ๊กทุกช่อง'
        k=s['k']
        try: c=mine(j['access_token'])
        except urllib.error.HTTPError as e: return 'ยังไม่ได้เปิดใช้ YouTube Data API v3 ในโปรเจกต์ เปิดแล้วรอสัก 2-3 นาที แล้วกดเชื่อมใหม่' if e.code==403 else 'Google ตอบผิดปกติ ลองใหม่'
        except ValueError as e: return str(e)
        t=c['snippet']['title'];used=[x for x,y in C.get('ch',{}).items() if x!=k and y.get('cid')==c['id']]
        if used or c['id']!=OWN.get(k,c['id']) or (k not in OWN and (c['id'] in OWN.values() or H.CHN[k] not in t)): return f'เลือกผิดช่อง ได้ "{t}" แต่ต้องเป็น "{H.CHN[k]}" กดเชื่อมใหม่แล้วเลือกช่องให้ตรง'
        C.setdefault('ch',{})[k]={'rt':j['refresh_token'],'cid':c['id'],'title':t,'up':c['contentDetails']['relatedPlaylists']['uploads']};store();A.pop(k,None);H.say('เชื่อม YouTube แล้ว',t);return 'เชื่อมแล้ว: '+t
# ---------- ส่งคลิป ----------
def spot(it):
    """งานนี้ลงแบบไหน: Shorts ใช้ไฟล์แนวตั้ง คลิปยาวใช้แนวนอน"""
    p=it.get('plats') or [];return PL if PL in p else LONG if LONG in p else None
def ts(at): return time.mktime(time.strptime(at[:16],'%Y-%m-%dT%H:%M'))
def clean(t,n): return re.sub(r'[<>]','',str(t or '')).strip()[:n]
def body(it):
    cap=clean(it.get('cap'),4500);tg=re.findall(r'#([^\s#]+)',cap)[:10]
    return {'snippet':{'title':clean(it['title'],100),'description':cap,'tags':tg,'categoryId':'24','defaultLanguage':'th','defaultAudioLanguage':'th'},
            'status':{'privacyStatus':'private','publishAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(ts(it['at']))),'selfDeclaredMadeForKids':False,'containsSyntheticMedia':True,'embeddable':True}}
def already(k,tok,title):
    """กันลงซ้ำ: เจ้าของอาจลงเอง หรือคอมดับตอนส่งเสร็จพอดี"""
    try: L=api(tok,'playlistItems',part='snippet',playlistId=C['ch'][k]['up'],maxResults=25).get('items',[])
    except urllib.error.HTTPError as e:
        if e.code==404: return None                             # ช่องที่ยังไม่มีคลิปเลย
        raise
    n=lambda s:re.sub(r'\s+',' ',s).strip().lower();t=n(clean(title,100))
    return next((x['snippet']['resourceId']['videoId'] for x in L if n(x['snippet']['title'])==t or n(x['snippet']['title']).startswith(t+' ')),None)
def upload(tok,f,b):
    n=os.path.getsize(f);h={'Authorization':'Bearer '+tok}
    q=urllib.request.Request(f'{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=true',json.dumps(b).encode(),{**h,'Content-Type':'application/json; charset=utf-8','X-Upload-Content-Length':str(n),'X-Upload-Content-Type':'video/mp4'})
    u=urllib.request.urlopen(q,timeout=60).headers['Location']
    with open(f,'rb') as d: return json.load(urllib.request.urlopen(urllib.request.Request(u,d,{**h,'Content-Type':'video/mp4','Content-Length':str(n)},method='PUT'),timeout=1800))['id']
def why(e):
    try: r=json.load(e)['error'];return (r.get('errors') or [{}])[0].get('reason') or r.get('message','')[:80]
    except Exception: return ''
def setyt(i,**k):
    """อ่านสดก่อนเขียน เจ้าของอาจแก้งานในเว็บระหว่างส่ง"""
    with H.LK: it=H.doc(H.api('GET','/items/'+urllib.parse.quote(i,safe='')))[1];y={**(it.get('yt') or {}),**k};H.patch(i,{'yt':y});return it
def send(i,it):
    k=it['ch'];o=H.home(i);v=glob.glob(glob.escape(o)+f'/* แนว{"นอน" if spot(it)==LONG else "ตั้ง"}.mp4') if o else []
    if not v: setyt(i,state='error',msg='ไม่พบไฟล์คลิปในคอม',at=it['at'],t=int(time.time()));return
    tok=token(k);x=already(k,tok,it['title'])
    if not x:
        setyt(i,state='up',at=it['at'],t=int(time.time()));H.say('กำลังส่งขึ้น YouTube',it['title'])
        try: x=upload(tok,v[0],body(it))
        except urllib.error.HTTPError as e:
            r=why(e);H.say('ส่งขึ้น YouTube ไม่สำเร็จ',e.code,r);setyt(i,state='error',msg={'quotaExceeded':'โควตาวันนี้หมด','uploadLimitExceeded':'YouTube จำกัดจำนวนคลิปวันนี้','youtubeSignupRequired':'บัญชีนี้ยังไม่มีช่อง'}.get(r,r or f'YouTube ตอบ {e.code}'),t=int(time.time()));return
    s=(api(tok,'videos',part='status',id=x).get('items') or [{}])[0].get('status',{});pub=s.get('privacyStatus')=='public';w=s.get('publishAt')
    if not pub and not w: setyt(i,id=x,state='error',msg='คลิปอยู่ใน YouTube แล้วแต่ยังไม่ได้ตั้งเวลา เปิด YouTube Studio ดู',t=int(time.time()));return
    setyt(i,id=x,state='sched',msg='',at=it['at'],thumb=False,t=int(time.time()));H.say('อยู่ใน YouTube แล้ว รอเผยแพร่',it['title'],w or 'สาธารณะ');H.watch.tell('ส่งขึ้น YouTube แล้ว รอเผยแพร่ตามเวลา: '+it['title'])
def cover(i,it,vid,tok,quiet=False):
    """ใส่ปกจริง ช่องที่ยังไม่ยืนยันเบอร์ YouTube จะไม่ให้ใส่ (403)"""
    o=H.home(i);p=glob.glob(glob.escape(o)+f'/*ปกแนว{"นอน" if spot(it)==LONG else "ตั้ง"}.jpg') if o else []
    if not p: return True
    try: urllib.request.urlopen(urllib.request.Request(f'{API}/upload/youtube/v3/thumbnails/set?videoId='+vid,open(p[0],'rb').read(),{'Authorization':'Bearer '+tok,'Content-Type':'image/jpeg'}),timeout=60).read();return True
    except urllib.error.HTTPError as e:
        if not quiet: H.say('ใส่ปกใน YouTube ไม่ได้ ใช้ภาพจากคลิปแทน',e.code,why(e))
        return 'ไม่ได้'
AGAIN=[0]
def recover(now=None):
    """คลิปที่ใส่ปกไม่ได้ ลองใหม่ทุก 2 ชม. ช่องละคลิปก่อน ผ่านแล้วค่อยใส่ที่เหลือ"""
    now=now or time.time()
    if now-AGAIN[0]<float(os.environ.get('YT_COVER',7200)): return
    AGAIN[0]=now;no=set()
    r=H.api('POST',':runQuery',{'structuredQuery':{**H.pick(['kind','stage','ch','title','cap','plats','at','clip.state','posted','yt','fb','proj.mode']),'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'yt.thumb'},'op':'EQUAL','value':H.enc('ไม่ได้')}},'limit':40}})
    for i,it in (H.doc(x['document']) for x in r if 'document' in x):
        k=it.get('ch');y=it.get('yt') or {}
        if k in no or k not in on() or not y.get('id') or y.get('thumb')!='ไม่ได้' or not spot(it): continue
        if cover(i,it,y['id'],token(k),True) is True: setyt(i,thumb=True);H.say('ใส่ปกใน YouTube แล้ว',it['title'])
        else: no.add(k)
def follow(i,it):
    y=it['yt'];tok=token(it['ch']);L=api(tok,'videos',part='status,processingDetails',id=y['id']).get('items') or []
    if not L: setyt(i,state='error',msg='คลิปถูกลบจาก YouTube');return
    s=L[0]['status']
    if y.get('thumb') is False and L[0].get('processingDetails',{}).get('processingStatus')=='succeeded':
        r=cover(i,it,y['id'],tok)
        setyt(i,thumb=r)
    if s.get('privacyStatus')=='public':
        with H.LK:                                                # Facebook อาจติ๊กพร้อมกัน
            c=H.doc(H.api('GET','/items/'+urllib.parse.quote(i,safe='')))[1];ps={**(c.get('posted') or {})};ps.setdefault(spot(c) or PL,int(time.time()*1000));f={'posted':ps,'yt':{**c['yt'],'state':'public','msg':''}}
            if all(p in ps for p in c.get('plats') or []): f.update(stage='posted',postedAt=int(time.time()*1000))
            H.patch(i,f)
        H.say('เผยแพร่ใน YouTube แล้ว',it['title']);H.watch.tell(f'ลง YouTube แล้ว: {it["title"]}\nhttps://youtu.be/{y["id"]}')
    elif s.get('publishAt'):                                     # เจ้าของอาจเลื่อนเวลาใน YouTube Studio เอง
        a=time.strftime('%Y-%m-%dT%H:%M',time.localtime(__import__('calendar').timegm(time.strptime(s['publishAt'][:19],'%Y-%m-%dT%H:%M:%S'))))
        if a!=y.get('at'): setyt(i,at=a)
    elif time.time()>ts(y['at'])+1800 and y.get('state')!='error': setyt(i,state='error',msg='ถึงเวลาแล้วแต่ YouTube ยังไม่เปิดสาธารณะ เปิด YouTube Studio ดู');H.watch.tell('YouTube ยังไม่เปิดคลิปนี้: '+it['title'])
def tick(now=None):
    now=now or time.time()
    r=H.api('POST',':runQuery',{'structuredQuery':{**H.pick(['kind','stage','ch','title','cap','plats','at','clip.state','posted','yt','fb','proj.mode']),'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'stage'},'op':'EQUAL','value':H.enc('sched')}},'limit':60}})
    for i,it in (H.doc(x['document']) for x in r if 'document' in x):
        k=it.get('ch');y=it.get('yt') or {}
        if k not in on() or not spot(it) or it.get('kind'): continue
        try:
            if y.get('id'):
                if y.get('state')!='public' and (y.get('thumb') is False or now>ts(y['at'])-60 or int(now)%1800<STEP): follow(i,it)
            elif it.get('at') and (it.get('clip') or {}).get('state')=='done' and not (it.get('posted') or {}).get(spot(it)) and 900<ts(it['at'])-now<AHEAD and (y.get('state') not in('error','up') or now-y.get('t',0)>3600): send(i,it)
        except Lost: H.say('สิทธิ์ YouTube หมดอายุ เชื่อมใหม่ที่',f'http://127.0.0.1:{H.PORT}/youtube');H.watch.tell('สิทธิ์ YouTube หมดอายุ เปิดหน้าเชื่อมบนคอมแล้วกดเชื่อมใหม่');H.beat(force=True)
LK_='yt-link'
def relay():
    """เชื่อมช่องจากหน้าเว็บได้ทุกเครื่อง: เว็บขอ -> คอมสร้างลิงก์ -> Google ส่งรหัสกลับที่เว็บ -> คอมแลกสิทธิ์เอง (รหัสใช้ได้ครั้งเดียว และใช้ไม่ได้ถ้าไม่มีกุญแจในคอมนี้)"""
    try: d=H.doc(H.api('GET','/items/'+LK_))[1]
    except urllib.error.HTTPError as e:
        if e.code==404: return False
        raise
    if time.time()*1000-(d.get('t') or 0)>9e5: return False
    w=lambda **k:H.patch(LK_,{'kind':'cfg','ask':'','code':'','state':'','url':'','msg':'',**k,'t':int(time.time()*1000)})
    if d.get('code'):
        w(msg='กำลังเชื่อม...');m=arrive({'code':[d['code']],'state':[d.get('state','')]});w(msg=m,ok=m.startswith('เชื่อมแล้ว'));H.beat(force=True);return True
    if d.get('ask') in CAN:
        if not C.get('web'): pickup()
        w(url=ask(d['ask'])) if C.get('web') else w(msg='คอมยังไม่มีไฟล์รหัส บอก Claude ได้เลย',ok=False);return True
    return bool(d.get('url'))
def listen():
    busy=False
    while not STOP.wait(min(STEP,3 if busy else 15)):
        try: busy=relay()
        except (OSError,ValueError,H.Unlinked): pass
        except Exception as e: H.say('เชื่อม YouTube จากเว็บสะดุด',type(e).__name__,e)
def loop():
    while not STOP.wait(STEP):
        if not on(): continue
        try: tick();recover()
        except (OSError,ValueError,H.Unlinked,Lost) as e: H.say('YouTube รอรอบหน้า',type(e).__name__,getattr(e,'code',''))
        except Exception as e: H.say('ตัวส่ง YouTube สะดุด ทำต่อ',type(e).__name__,e)
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;load();threading.Thread(target=loop,daemon=True).start();threading.Thread(target=listen,daemon=True).start();H.say('ลง YouTube อัตโนมัติ: '+', '.join(H.CHN[k] for k in on()) if on() else f'อยากให้ลง YouTube เอง เปิด http://127.0.0.1:{H.PORT}/youtube')
