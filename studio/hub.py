"""ตัวเชื่อมคอมกับเว็บรวมงาน: รับงานจากเว็บ ทำคลิป รายงานสถานะกลับ และรับคำสั่งจากโฟลเดอร์ inbox
เว็บและคอมคุยกันผ่านฐานข้อมูลเดียวกัน ใช้สิทธิ์บัญชีที่เจ้าของล็อกอินในเว็บ (กดเชื่อมครั้งเดียว) ไม่มีใครต่อเข้าคอมจากภายนอก"""
import math,base64,glob,gzip,hashlib,html,http.server,io,json,os,re,secrets,shutil,socket,subprocess,sys,threading,time,traceback,urllib.error,urllib.parse,urllib.request,webbrowser
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,R)
J=lambda *a:os.path.join(R,*a);VER='1.1';PORT=int(os.environ.get('HUB_PORT',8765));PC='pc-status';NT=os.name=='nt'
WEB=os.environ.get('HUB_WEB','https://daruewat.github.io/sailom-content-hub/');KEY='AIzaSyDjzjFWel3WfTlw09wkjEhCPTzIdwCkSFY'  # คีย์ฝั่งเว็บ เปิดเผยได้ สิทธิ์อยู่ที่ rules
AUTH=os.environ.get('HUB_AUTH','https://securetoken.googleapis.com')+'/v1/token?key='+KEY
DB=os.environ.get('HUB_DB','https://firestore.googleapis.com')+'/v1/projects/sailom-content-hub/databases/(default)/documents'
TOK=J('cache','link2.bin');NONCE=secrets.token_urlsafe(24);POLL=float(os.environ.get('HUB_POLL',20))
FIELDS={'ch','plat','title','note','link','stage','ready','at','scenes','proj','clip','style','created','thumb','thumbV','plats','cap','prev','last','list','yt','fb','fix','arc'}
CHN={'tuppa':'เจ๋งเจอผี','hl':'ห้องเล็กเป๊ะ','en':'Nobody Told Norm','fish':'ปลากินยัง','pj':'ร้านป้าแจ๋ว','lr':'กฎข้อสุดท้าย','mc':'JSL TV'}   # หนึ่งช่องหนึ่งโฟลเดอร์ใต้ clips
try: import screen as con                               # หน้าจอ CMD แบบอ่านง่าย
except Exception: con=None
def say(*a):
    t=' '.join([time.strftime('%H:%M:%S'),*map(str,a)]);con.event(t[:8],t[9:]) if con and con.ON else print(t,flush=True)
    try:                                       # เก็บไว้ให้ Claude อ่านตอนมีปัญหา ไม่มีรหัสหรือสิทธิ์ในนี้
        p=J('logs','hub.txt')
        if os.path.exists(p) and os.path.getsize(p)>200000: os.replace(p,p+'.old')
        open(p,'a',encoding='utf-8').write(t+'\n')
    except OSError: pass
# ---------- เก็บสิทธิ์แบบเข้ารหัสด้วยบัญชี Windows ----------
def dpapi(b,enc):
    if not NT: return b
    import ctypes;from ctypes import wintypes as W
    class B(ctypes.Structure): _fields_=[('n',W.DWORD),('p',ctypes.POINTER(ctypes.c_char))]
    s=ctypes.create_string_buffer(b,len(b));i=B(len(b),ctypes.cast(s,ctypes.POINTER(ctypes.c_char)));o=B();f=ctypes.windll.crypt32
    f=f.CryptProtectData if enc else f.CryptUnprotectData
    if not f(ctypes.byref(i),None,None,None,None,1,ctypes.byref(o)): raise OSError('dpapi')
    r=ctypes.string_at(o.p,o.n);ctypes.windll.kernel32.LocalFree.argtypes=[ctypes.c_void_p];ctypes.windll.kernel32.LocalFree(o.p);return r
class Unlinked(Exception): pass
class _NoWatch:                                # ไม่มีไฟล์ watch.py ก็ทำคลิปได้ตามเดิม
    def __getattr__(s,k): return lambda *a,**q:None
watch=_NoWatch();yt=_NoWatch();fb=_NoWatch();shopee=_NoWatch();stats=_NoWatch();keep=_NoWatch();away=_NoWatch();QUIT=threading.Event()
LK=threading.RLock();BUSY=threading.Event()
def locked(f):
    def g(*a,**k):
        with LK: return f(*a,**k)
    return g
_t={'id':None,'exp':0}
def save_token(t):
    with open(TOK,'wb') as f: f.write(dpapi(t.encode(),True))
    if not NT: os.chmod(TOK,0o600)
@locked
def token():
    if _t['id'] and time.time()<_t['exp']: return _t['id']
    try: rt=dpapi(open(TOK,'rb').read(),False).decode()
    except OSError: raise Unlinked
    q=urllib.request.Request(AUTH,urllib.parse.urlencode({'grant_type':'refresh_token','refresh_token':rt}).encode(),{'Content-Type':'application/x-www-form-urlencoded'})
    try: j=json.load(urllib.request.urlopen(q,timeout=30))
    except urllib.error.HTTPError as e:
        try: why=json.load(e)['error']['message'][:120]
        except Exception: why=''
        say('ขอสิทธิ์เข้าเว็บไม่ผ่าน',e.code,why)
        if e.code in(400,403): _t['id']=None;os.path.exists(TOK) and os.remove(TOK);raise Unlinked
        raise
    if j.get('refresh_token') and j['refresh_token']!=rt: save_token(j['refresh_token'])
    _t.update(id=j['id_token'],exp=time.time()+int(j.get('expires_in',3600))-120);return _t['id']
# ---------- ฐานข้อมูล ----------
def enc(v):
    if v is None: return {'nullValue':None}
    if isinstance(v,bool): return {'booleanValue':v}
    if isinstance(v,int): return {'integerValue':str(v)}
    if isinstance(v,float): return {'doubleValue':v}
    if isinstance(v,str): return {'stringValue':v}
    if isinstance(v,bytes): return {'bytesValue':base64.b64encode(v).decode()}
    if isinstance(v,(list,tuple)): return {'arrayValue':{'values':[enc(x) for x in v]}}
    return {'mapValue':{'fields':{k:enc(x) for k,x in v.items()}}}
def dec(v):
    k,x=next(iter(v.items()))
    return {'integerValue':lambda:int(x),'doubleValue':lambda:float(x),'arrayValue':lambda:[dec(i) for i in x.get('values',[])],'mapValue':lambda:{a:dec(b) for a,b in x.get('fields',{}).items()},'nullValue':lambda:None}.get(k,lambda:x)()
def api(method,path,body=None):
    q=urllib.request.Request(DB+path,json.dumps(body).encode() if body is not None else None,{'Authorization':'Bearer '+token(),'Content-Type':'application/json'},method=method)
    return json.load(urllib.request.urlopen(q,timeout=30))
def doc(d): return d['name'].rsplit('/',1)[1],{k:dec(v) for k,v in d.get('fields',{}).items()}
LIGHT='kind dl fit fitwhy check ch plat plats title note link stage ready at scenes proj clip style created cap prev last full list yt fb fix arc posted postedAt pv days dir do err facts foot got kw msg n name pics price seen shop src state stop t tips to topics v ver want wait pull why'.split()
def pick(fields): return {'select':{'fields':[{'fieldPath':f} for f in fields]}}      # ไม่ดึงภาพปกมาด้วย โควตาส่งออกฟรีมี 10 GB ต่อเดือน
def query(state):
    r=api('POST',':runQuery',{'structuredQuery':{'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'clip.state'},'op':'EQUAL','value':enc(state)}},'limit':20}})
    return [doc(x['document']) for x in r if 'document' in x]
def patch(i,f,exists=True):
    if not f: raise ValueError('patch ว่าง')      # ไม่มี updateMask = เขียนทับทั้งเอกสาร ห้ามเด็ดขาด
    q=[('updateMask.fieldPaths',k) for k in f]+([('currentDocument.exists',str(exists).lower())] if exists is not None else [])
    return api('PATCH','/items/'+urllib.parse.quote(i,safe='')+'?'+urllib.parse.urlencode(q+[('mask.fieldPaths','kind')]),{'fields':{k:enc(v) for k,v in f.items()}})
def every(light=False):
    ref=DB.split('/v1/',1)[1]+'/items/~'                    # เอกสารที่ขึ้นต้น ~ คือวิดีโอตัวอย่าง ใหญ่ ไม่ต้องโหลดมาด้วย
    r=api('POST',':runQuery',{'structuredQuery':{'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'__name__'},'op':'LESS_THAN','value':{'referenceValue':ref}}},**(pick(LIGHT) if light else {})}})
    return {k:v for k,v in (doc(x['document']) for x in r if 'document' in x) if v.get('kind')!='cfg'}   # ไม่แตะค่าตั้งส่วนตัว เช่น คีย์ AI
def wants():
    try: return doc(api('GET','/items/want-scenes'))[1].get('list') or []
    except urllib.error.HTTPError as e:
        if e.code==404: return []
        raise
_snap=0
@locked
def snapshot(force=False):
    """สำเนาสิ่งที่อยู่ในเว็บ ไว้ให้ Claude อ่านจากในแชท"""
    global _snap
    if not force and time.time()-_snap<900: return
    s={k:{a:b for a,b in v.items() if a not in('thumb','thumbV')} for k,v in every(True).items()};p=J('cache','web-state.json')
    json.dump({'at':time.strftime('%F %T'),'want':wants(),'items':s},open(p+'.tmp','w',encoding='utf-8'),ensure_ascii=False,indent=1);os.replace(p+'.tmp',p);_snap=time.time()
st={'state':'idle','msg':'พร้อมทำงาน','last':0}
@locked
def beat(state=None,msg=None,force=False):
    if state: force=force or state!=st['state'];st['state']=state
    if msg is not None: st['msg']=msg
    if force or time.time()-st['last']>60:
        st['last']=time.time();patch(PC,{'kind':'pc','name':socket.gethostname(),'at':int(time.time()*1000),'state':st['state'],'msg':st['msg'],'ver':VER,'yt':yt.on() or [],'fb':fb.on() or [],'shop':bool(shopee.on())},exists=None)
# ---------- คำสั่งจากแชท ----------
@locked
def pend(q=None):
    p=J('cache','covers.json')
    if q is not None: json.dump(q,open(p,'w',encoding='utf-8'),ensure_ascii=False);return q
    try: return json.load(open(p,encoding='utf-8'))
    except (OSError,ValueError): return {}
@locked
def inbox():
    n=0
    for f in sorted(glob.glob(J('inbox','*.json'))+glob.glob(J('inbox','next','*.json'))+glob.glob(J('inbox','v2','*.json'))):
        try:
            for o in json.load(open(f,encoding='utf-8'))['ops']:
                if o['op']=='cover':                       # เปลี่ยนภาพปก ทำตอนว่างหลังคลิปเสร็จ
                    if not re.fullmatch(r'[\w-]{1,80}',o['id']) or not isinstance(o['cover'],dict): raise ValueError('cover')
                    q=pend();q[o['id']]=o['cover'];pend(q);continue
                if o['op']=='join':                        # คลิปยาวส่งมาเป็นท่อน ต่อกลับเป็นไฟล์เดียวในโฟลเดอร์คลิป
                    t=os.path.realpath(J('clips',*str(o['to']).split('/')));b=b''
                    if not t.startswith(os.path.realpath(J('clips'))+os.sep) or not t.endswith('.mp4') or not re.fullmatch(r'[\w-]{1,60}',o['id']): raise ValueError('join')
                    ps=[J('inbox','parts',f"{o['id']}.{k}") for k in range(int(o['n']))]
                    for p in ps:
                        if not os.path.exists(p): raise ValueError('ท่อนไม่ครบ '+p)
                        b+=gzip.decompress(open(p,'rb').read())
                    if hashlib.sha256(b).hexdigest()!=o['sha']: raise ValueError('ไฟล์ที่ต่อไม่ตรงต้นฉบับ')
                    os.makedirs(os.path.dirname(t),exist_ok=True);open(t+'.tmp','wb').write(b);os.replace(t+'.tmp',t);[os.remove(p) for p in ps];say('ต่อไฟล์คลิปแล้ว',os.path.basename(t),len(b)>>20,'MB');continue
                if o['op']=='art':                         # ภาพที่ Claude วาดเพิ่ม เข้าคลังแล้วตัดออกจากรายการที่รอวาด
                    if not re.fullmatch(r'art-[\w-]{1,60}',o['id']) or o['ch'] not in('tuppa','fish') or not isinstance(o['art'],dict) or not str(o['pic']).startswith('data:image/jpeg;base64,'): raise ValueError('art')
                    patch(o['id'],{'kind':'art','ch':o['ch'],'t':str(o['t'])[:120],'art':o['art'],'pic':o['pic'],'score':10,'created':int(time.time()*1000)},exists=None);n+=1
                    l=wants();k=[w for w in l if not(w.get('ch')==o['ch'] and w.get('t') in o.get('done',[o['t']]))]
                    if len(k)<len(l): patch('want-scenes',{'list':k,'t':int(time.time()*1000)})
                    continue
                i=o['id'];x=o['fields'];bad=set(x)-FIELDS
                if o['op'] not in('add','update') or bad or not re.fullmatch(r'[\w-]{1,80}',i) or i==PC: raise ValueError(f'คำสั่งไม่ถูกต้อง {o.get("op")} {bad}')
                if o['op']=='add':
                    try: api('GET','/items/'+i);say('มีอยู่แล้ว ข้าม',i);continue
                    except urllib.error.HTTPError as e:
                        if e.code!=404: raise
                    x={'created':int(time.time()*1000),**x}
                patch(i,x,exists=o['op']=='update');n+=1
            d='done'
        except (ValueError,KeyError,TypeError,urllib.error.HTTPError) as e:
            if isinstance(e,urllib.error.HTTPError) and e.code in(401,429,500,503): raise
            d='error';say('คำสั่งจากแชทใช้ไม่ได้',os.path.basename(f),e);open(J('logs','inbox-error.txt'),'a',encoding='utf-8').write(f'{f}: {e}\n')
        os.makedirs(J('inbox',d),exist_ok=True);os.replace(f,J('inbox',d,os.path.basename(f)))
    if n and 'keep' in sys.modules: sys.modules['keep'].WAKE.set()   # คลิปที่ส่งมาจากแชทให้ดูในเว็บได้เลย ไม่ต้องรอครึ่งชั่วโมง
    if n: say(f'อัปเดตเว็บตามที่สั่งในแชท {n} รายการ');snapshot(True)
# ---------- วิดีโอสินค้าที่ถ่ายเอง: หนึ่งสินค้าหนึ่งโฟลเดอร์ใต้ "สินค้า" ----------
VIDS=('.mp4','.mov','.m4v','.3gp','.webm','.mkv','.jpg','.jpeg','.png','.webp');_foot=0;_live=False
def shelf(pid):
    for t in glob.glob(J('สินค้า','*','.item')):
        try:
            if open(t).read()==pid: return os.path.dirname(t)
        except OSError: pass
def shots(d): return sorted(f for f in os.listdir(d) if f.lower().endswith(VIDS))
def pull(i,it):
    """ลิงก์อย่างเดียว: ขอข้อมูลกับรูปหลักจาก Shopee แล้วส่งรูปเล็กกลับไปให้เว็บเขียนบท"""
    try:
        if not shopee.on(): raise ValueError('ยังไม่ได้เชื่อม Shopee นายหน้าในคอม')
        x=shopee.look(it.get('link',''));b=shopee.photo(x.pop('img'))
    except (ValueError,KeyError,TypeError,OSError) as e: patch(i,{'pull':False,'err':str(e)[:160] if isinstance(e,ValueError) else 'ดึงข้อมูลจาก Shopee ไม่ได้ ลองใหม่'});say('ดึงสินค้าจากลิงก์ไม่ได้',type(e).__name__,e);return None
    from PIL import Image
    im=Image.open(io.BytesIO(b));im.thumbnail((640,640));o=io.BytesIO();im.save(o,'JPEG',quality=80);x={**x,'pull':False,'err':'','see':base64.b64encode(o.getvalue()).decode(),'pics':1}
    it.update(x);d=room(i,it);open(os.path.join(d,'p1.jpg'),'wb').write(b);patch(i,{**x,'got':1});it['got']=1;say('ดึงสินค้าจากลิงก์แล้ว',x['title'][:40]);return d
def room(i,it):
    d=shelf(i)
    if not d:
        n=re.sub(r'[\\/:*?"<>|#%&\s]+',' ',str(it.get('title') or '')).strip(' .')[:50].strip(' .') or i;d=J('สินค้า',n)
        if os.path.exists(d): d+=f' ({i[-5:]})'
        os.makedirs(d);open(os.path.join(d,'.item'),'w').write(i);say('สร้างโฟลเดอร์สินค้า',os.path.basename(d))
    return d
def photos(i,it,d):
    """รับรูปที่เจ้าของเลือกในเว็บ เก็บลงโฟลเดอร์สินค้า แล้วลบสำเนาในเว็บ"""
    from PIL import Image
    n=min(12,int(it.get('pics') or 0))
    for k in range(1,n+1):
        try: v=doc(api('GET',f'/items/img-{i}-{k}'))[1]
        except urllib.error.HTTPError as e:
            if e.code==404: return False            # เว็บยังส่งไม่ครบ รอบหน้ามาใหม่
            raise
        im=Image.open(io.BytesIO(base64.b64decode(v['pic']))).convert('RGB');im.thumbnail((2000,2000));im.save(os.path.join(d,f'p{k}.jpg'),'JPEG',quality=92)
    patch(i,{'got':n});it['got']=n;say(f'รับรูปสินค้า {n} รูป',str(it.get('title'))[:40])
    for k in range(1,n+1):
        try: api('DELETE',f'/items/img-{i}-{k}')
        except (OSError,ValueError): pass
    return True
@locked
def products(force=False):
    """สร้างโฟลเดอร์ให้สินค้าใหม่ในเว็บ และรายงานจำนวนไฟล์ที่วางไว้"""
    global _foot,_live
    if not force and time.time()-_foot<float(os.environ.get('HUB_FOOT',20 if _live else 90)): return
    _live=False;_foot=time.time();r=api('POST',':runQuery',{'structuredQuery':{'from':[{'collectionId':'items'}],'where':{'fieldFilter':{'field':{'fieldPath':'kind'},'op':'EQUAL','value':enc('product')}},'limit':100}})
    for i,it in (doc(x['document']) for x in r if 'document' in x):
        if it.get('pull') or (it.get('pics') or 0)>(it.get('got') or 0): _live=True       # มีของรออยู่ ถามถี่ขึ้น
        if it.get('pull'): pull(i,it);continue
        if it.get('err') and not it.get('pics'): continue
        d=room(i,it)
        if (it.get('pics') or 0)>(it.get('got') or 0): photos(i,it,d)
        n=len(shots(d));b=os.path.basename(d)
        if it.get('foot')!=n or it.get('dir')!=b: patch(i,{'foot':n,'dir':b})
def footage(P):
    """บอกตัววาดว่าวิดีโอของสินค้านี้อยู่ไหน คืนข้อความผิดพลาดหรือ None"""
    os.environ.pop('FOOT_DIR',None)
    if not P.get('foot'): return None
    d=shelf(str(P['foot']))
    if P.get('pics') and (not d or not shots(d)):
        for _ in range(6):
            products(True);d=shelf(str(P['foot']))
            if d and shots(d): break
            time.sleep(float(os.environ.get('HUB_WAIT',10)))
        else: return 'รูปสินค้ายังมาไม่ถึงคอม ลองกดทำใหม่'
    if not d or not shots(d): return 'ยังไม่มีวิดีโอในโฟลเดอร์สินค้า ถ่ายแล้ววางก่อน'
    os.environ['FOOT_DIR']=d
_auto=0
_miss=[0]
def cover(I,k,now=None):
    """มีคลิปพอไปอีกกี่วัน นับแบบเดียวกับ cover ในเว็บ"""
    day=lambda s:int(time.mktime(time.strptime(s,'%Y-%m-%d'))//1);d0=day(time.strftime('%Y-%m-%d',time.localtime(now)));far=wait=0
    for x in I:
        if x.get('kind') or x.get('arc') or x.get('ch')!=k or x.get('stage')=='posted' or (x.get('clip') or {}).get('state') in(None,'error'): continue
        if x.get('stage')=='sched' and x.get('at'): far=max(far,round((day(x['at'][:10])-d0)/86400))
        elif not (x.get('proj') or {}).get('join'): wait+=1
    return far+wait
def pick_cand():
    """ตัวที่ดีที่สุดในรายการที่เจ้าของนำเข้าจากหน้านายหน้า (เรียงแบบเดียวกับเว็บ) ตัวที่เสนอไปแล้วไม่เสนอซ้ำ"""
    f=J('cache','cand.json')
    try: L=doc(api('GET','/items/shop-cands'))[1].get('list') or []
    except urllib.error.HTTPError as e:
        if e.code==404: return None
        raise
    try: old=json.load(open(f,encoding='utf-8'))
    except (OSError,ValueError): old=[]
    n=lambda v:float(v) if re.fullmatch(r'\d+(\.\d+)?',str(v)) else 0.
    L=[x for x in L if isinstance(x,dict) and x.get('t') and not x.get('x') and n(x.get('f',5))>=4 and x.get('l') not in old and re.match(r'https://([\w-]+\.)*(shopee\.co\.th|shp\.ee)/',str(x.get('l')))]
    if not L: return None
    x=max(L,key=lambda x:n(x.get('f',5))*3+min(10,n(x.get('p'))*n(x.get('c'))/400)+min(6,math.log10(1+n(x.get('s')))*1.5));json.dump((old+[x['l']])[-300:],open(f,'w',encoding='utf-8'));return {**x,'c':n(x.get('c'))}
def hunt(c):
    """ห้องเล็กเป๊ะ: หาสินค้าตามแผนวิเคราะห์วันละชิ้น ผ่าน API นายหน้าของ Shopee แล้วส่งเข้าสายทำคลิปเดิม
    ยังไม่มีสิทธิ์ API: ไม่แกะหน้าเว็บ Shopee แต่ส่งชนิดสินค้าพร้อมลิงก์ค้นหาไปทาง Telegram ให้เจ้าของเลือกเอง"""
    f=J('cache','hunt.json')
    try: h=json.load(open(f,encoding='utf-8'))
    except (OSError,ValueError): h={}
    if c.get('hl') is not True or time.time()-(h.get('t') or 0)<20*3600 or not 9<=time.localtime().tm_hour<21: return
    I=every(True)
    if cover(I.values(),'hl')>=5 or any(v.get('kind')=='product' and v.get('auto') and (v.get('pull') or v.get('want')) for v in I.values()): return
    T=[t['t'] for t in (I.get('plan-hl') or {}).get('topics') or [] if t.get('t')]
    if not T: return
    old=h.get('kw') or [];T=[t for t in T if t not in old] or T;kw=T[0];h.update(t=time.time(),kw=(old+[kw])[-12:]);keep_=lambda:(json.dump(h,open(f+'.tmp','w',encoding='utf-8'),ensure_ascii=False),os.replace(f+'.tmp',f));keep_()   # จดก่อน ถ้าพลาดจะไม่วนถามถี่
    if shopee.on():
        for kw in T[:3]:
            x=shopee.find(kw,set(h.get('ids') or []))
            if x: break
        else: x=None
        if x:
            h['ids']=((h.get('ids') or [])+[x['id']])[-300:];i='pa'+secrets.token_hex(5)
            patch(i,{'kind':'product','ch':'hl','src':'pics','auto':True,'title':x['title'],'price':'','link':x['link'],'facts':'','pull':True,'want':1,'who':'june','created':int(time.time()*1000)},exists=None);patch('auto-cfg',{'nudge':int(time.time()*1000)})
            say('เลือกสินค้าให้แล้ว',kw,x['title'][:40]);watch.tell(f'เลือกสินค้ามาทำคลิปห้องเล็กเป๊ะ: {x["title"][:80]}\nขายแล้ว {x["sold"]} ชิ้น คะแนน {x["star"]}')
            if not os.environ.get('HUB_NO_BROWSER'): webbrowser.open(WEB+'?auto=1')
        else: say('ยังไม่เจอสินค้าที่ผ่านเกณฑ์',kw)
    elif best:=pick_cand(): watch.tell(f'สินค้าน่าทำวันนี้ จากรายการที่เตรียมไว้: {best["t"][:90]}\nราคา {best.get("p") or "-"} บาท ค่าคอม {best.get("c") or 0:g}%\nเปิดลิงก์แล้วแชร์รูปสินค้า 3-9 รูปเข้าแอปศูนย์รวมงาน\n{best["l"]}');say('ส่งสินค้าจากรายการทาง Telegram',best['t'][:40])
    else: watch.tell(f'สินค้าน่าทำวันนี้ของห้องเล็กเป๊ะ: {kw}\nเลือกตัวที่ชอบ แล้วเอาลิงก์กับรูปไปวางในเว็บ ระบบทำคลิปต่อให้\nhttps://shopee.co.th/search?keyword={urllib.parse.quote(kw)}');say('ส่งไอเดียสินค้าทาง Telegram',kw)
    keep_()
_ask=0
def lack():
    """ฉากไหนยังไม่มีภาพ บอกเจ้าของทาง Telegram ครั้งเดียวต่อคลิปต่อภาพ ให้มาสั่ง Claude วาดในแชท"""
    global _ask
    if time.time()-_ask<float(os.environ.get('HUB_LACK',120)): return
    _ask=time.time();C=getattr(watch,'C',{})
    if not C.get('chat') or time.time()<C.get('mute',0): return      # ยังไม่เชื่อมหรือสั่งเงียบอยู่ ไว้แจ้งรอบหน้า
    f=J('cache','lack.json');key=lambda w:f"{w.get('id')}|{w.get('t')}"
    try: done=json.load(open(f,encoding='utf-8'))
    except (OSError,ValueError): done=[]
    G={}
    for w in wants():
        if w.get('t') and key(w) not in done: G.setdefault((w.get('ch'),w.get('id')),[]).append(w)
    for (ch,i),L in G.items():
        try: ti=doc(api('GET','/items/'+urllib.parse.quote(str(i),safe='')))[1].get('title') or ''
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
            ti=''
        s='\n'.join('- '+str(w['t'])[:120]+(' (ฉาก '+', '.join(str(int(n)) for n in w['s'])+')' if w.get('s') else '') for w in L)
        if not watch.send(f'ภาพไม่พอสำหรับฉากในคลิป {CHN.get(ch,"")}: {ti[:80]}\n\nยังไม่มีภาพ:\n{s}\n\nตอนนี้ใช้ภาพใกล้เคียงแทนไปก่อน อย่าเพิ่งอนุมัติ\nไปที่แชท Claude แล้วพิมพ์ว่า: วาดภาพที่ค้าง'): return
        done=(done+[key(w) for w in L])[-400:];json.dump(done,open(f+'.tmp','w',encoding='utf-8'),ensure_ascii=False);os.replace(f+'.tmp',f);say('แจ้งว่าขาดภาพแล้ว',ti[:40],len(L),'ภาพ')
def nudge():
    """เติมคลิปเอง: ถ้าเจ้าของเปิดไว้และคลิปเหลือน้อย เปิดหน้าเว็บให้วันละครั้ง (คีย์ AI อยู่ที่เว็บ ไม่เคยมาที่คอม)"""
    global _auto
    if time.time()-_auto<float(os.environ.get('HUB_AUTO',1800)): return
    _auto=time.time();f=J('cache','auto.txt')
    try: c=doc(api('GET','/items/auto-cfg'))[1]
    except urllib.error.HTTPError as e:
        if e.code==404: return
        raise
    n=c.get('nudge') or 0;a=time.time()*1000-n
    if 24e5<a<108e5 and _miss[0]!=n and os.path.exists(f) and abs(os.path.getmtime(f)*1000-n)<6e5 and not any((c.get('last_'+k) or 0)>=n-6e5 for k in('tuppa','fish')):
        _miss[0]=n;say('เปิดเว็บแล้วแต่ยังไม่มีคลิปใหม่');watch.tell('ถึงเวลาทำคลิปต่อ แต่หน้าเว็บบนคอมไม่ได้ทำ อาจยังไม่ได้ล็อกอิน เปิดเว็บในมือถือค้างไว้สัก 3 นาที ระบบจะทำต่อให้')
    try: hunt(c)
    except (OSError,ValueError,KeyError,TypeError) as e: say('หาสินค้ารอบนี้ไม่ได้',type(e).__name__,e if isinstance(e,ValueError) else '')
    if os.path.exists(f) and time.time()-os.path.getmtime(f)<20*3600: return
    on=[k for k in('tuppa','fish') if c.get(k) is True and time.time()*1000-(c.get('last_'+k) or 0)>20*36e5]
    if not on: return
    I=every(True).values()
    if all(cover(I,k)>=5 for k in on): return
    if time.localtime().tm_hour<int(os.environ.get('HUB_AFTER',15)) and min(cover(I,k) for k in on)>1: return      # โควตา Gemini ฟรีเริ่มใหม่ 15:00 ทำตอนนั้นได้รุ่นเก่ง ทั้งบทและภาพ
    open(f,'w').write(time.strftime('%F %T'));say('คลิปใกล้หมด เปิดเว็บให้ทำคลิปต่อเอง');patch('auto-cfg',{'nudge':int(time.time()*1000)})
    if not os.environ.get('HUB_NO_BROWSER'): webbrowser.open(WEB+'?auto=1')
# ---------- ทำคลิป ----------
def side():
    """รับคำสั่งจากแชทและส่งสัญญาณว่าคอมเปิดอยู่ ทำงานคู่ขนานแม้กำลังทำคลิป"""
    while not QUIT.wait(POLL):
        try:
            if os.path.exists(TOK): inbox();beat();products();snapshot();lack()
        except (OSError,ValueError,Unlinked): pass
        except Exception as e: say('งานเบื้องหลังสะดุด ทำต่อ',type(e).__name__,e)   # ห้ามให้ตัวส่งสัญญาณตายเงียบ
def busy_elsewhere():
    """กันชนกับ 2-make-clip.bat ที่เปิดเอง (ใช้โฟลเดอร์ทำงานเดียวกัน)"""
    if not NT: return False
    try: return bool(subprocess.run(['powershell','-NoProfile','-Command',"(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object {$_.CommandLine -match 'make\\.py'} | Measure-Object).Count"],capture_output=True,text=True,timeout=40).stdout.strip() not in('','0'))
    except Exception: return False
def tags(): return glob.glob(J('clips','*','.item'))+glob.glob(J('clips','*','*','.item'))
def home(i):
    t=[t for t in tags() if open(t).read()==i]        # เปลี่ยนชื่อแล้วทำใหม่จะมีสองโฟลเดอร์ ใช้อันล่าสุด
    if t: return os.path.dirname(max(t,key=os.path.getmtime))
def rel(o): return os.path.relpath(o,J('clips')).replace(os.sep,'/')
def migrate():
    """ย้ายคลิปที่ยังไม่แยกช่องเข้าโฟลเดอร์ของช่อง"""
    old=glob.glob(J('clips','*','.item'));its=every() if old else {}
    for t in old:
        o=os.path.dirname(t);i=open(t).read();it=its.get(i)
        if not it or it.get('ch') not in CHN: continue
        n=J('clips',CHN[it['ch']],os.path.basename(o))
        if os.path.exists(n): continue
        try: os.rename(o,n)
        except OSError: say('ย้ายไม่ได้ มีโปรแกรมเปิดไฟล์อยู่ จะลองใหม่รอบหน้า',os.path.basename(o));continue
        say('ย้ายไปโฟลเดอร์ช่อง',rel(n))
        if it.get('clip'): patch(i,{'clip':{**it['clip'],'folder':rel(n)}})
def dress(o,P):
    """ภาพปกสองขนาด และต่อปกท้ายคลิปแนวตั้ง 0.6 วินาที ไว้ให้เลือกเป็นปก Shorts ในแอปมือถือ"""
    ti=os.path.basename(o);T=J('cache','cover');shutil.rmtree(T,ignore_errors=True);os.makedirs(T);c=os.path.join(T,'c.json')
    if not os.path.exists(os.path.join(o,ti+' แนวตั้ง.mp4')): ti=os.path.basename(glob.glob(glob.escape(o)+'/* แนวตั้ง.mp4')[0])[:-len(' แนวตั้ง.mp4')]
    json.dump(P,open(c,'w',encoding='utf-8'),ensure_ascii=False)
    r=subprocess.run([sys.executable,J('studio','cover.py'),c,T],capture_output=True,text=True,encoding='utf-8',errors='replace')
    if r.returncode: raise RuntimeError('cover '+r.stderr[-300:])
    v,b,x,t=os.path.join(o,ti+' แนวตั้ง.mp4'),os.path.join(o,'.body.mp4'),os.path.join(T,'n.mp4'),os.path.join(T,'t.mp4')
    if not os.path.exists(b): shutil.copy(v,b)
    F=lambda n:shutil.which(n) or n
    a=json.loads(subprocess.run([F('ffprobe'),'-v','error','-select_streams','a:0','-show_entries','stream=sample_rate,channels','-of','json',b],capture_output=True,text=True,check=True).stdout)['streams'][0]
    subprocess.run([F('ffmpeg'),'-v','error','-y','-loop','1','-framerate','24','-t','0.625','-i',os.path.join(T,'c_thumb.jpg'),'-f','lavfi','-t','0.625','-i',f"anullsrc=r={a['sample_rate']}:cl={'mono' if a['channels']==1 else 'stereo'}",'-vf','scale=1080:1920:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest',t],check=True)
    open(os.path.join(T,'l.txt'),'w',encoding='utf-8').write(''.join("file '"+p.replace(os.sep,'/').replace("'","'\\''")+"'\n" for p in(b,t)))
    subprocess.run([F('ffmpeg'),'-v','error','-y','-f','concat','-safe','0','-i',os.path.join(T,'l.txt'),'-c','copy','-movflags','+faststart',x],check=True)
    shutil.move(x,v)
    for s,d in(('c_thumb.jpg',' ปกแนวตั้ง.jpg'),('c_thumb_wide.jpg',' ปกแนวนอน.jpg')): shutil.copy(os.path.join(T,s),os.path.join(o,ti+d))
def recover():
    """ทำปกใหม่ตามที่สั่งในแชท เฉพาะงานที่คลิปเสร็จแล้ว"""
    for i,c in list(pend().items()):
        try: it=doc(api('GET','/items/'+i))[1]
        except urllib.error.HTTPError as e:
            if e.code!=404: raise
            it=None
        o=home(i)
        if it and ((it.get('clip') or {}).get('state')!='done' or not o or not it.get('proj')): continue
        if it:
            P={**it['proj'],'cover':c};say('ทำภาพปก',it.get('title'));footage(P)
            try: dress(o,P);patch(i,{'proj':P,'thumb':thumb(o),'thumbV':thumb(o,'ตั้ง')});poke()
            except urllib.error.URLError: raise
            except Exception as e: say('ทำภาพปกไม่สำเร็จ',e)
        q=pend();q.pop(i,None) if q.get(i)==c else None;pend(q)
def folder(M,i,title,ch=None):
    o=J('clips',CHN.get(ch,'อื่นๆ'),M.safe(title));t=os.path.join(o,'.item')
    if os.path.isdir(o) and (not os.path.exists(t) or open(t).read()!=i) and os.listdir(o): o+=f' ({i[-5:]})'
    return o
def thumb(o,k='นอน'):
    try:
        from PIL import Image
        im=Image.open(glob.glob(glob.escape(o)+'/*ปกแนว'+k+'.jpg')[0]).convert('RGB');im.thumbnail((640,640));b=io.BytesIO();im.save(b,'JPEG',quality=70);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    except Exception: return None
def ready_draw():
    """เช็ก (และลง) ตัวช่วยวาดภาพก่อนพากย์ จะได้ไม่เสียเวลาพากย์แล้วไปล้มตอนวาด คืนข้อความผิดพลาดหรือ None"""
    if not os.path.exists(J('studio','motion.py')): return None
    r=subprocess.run([sys.executable,'-c','import motion,fish'+(',real' if os.path.exists(J('studio','real.py')) else '')],cwd=J('studio'),capture_output=True,text=True,encoding='utf-8',errors='replace')
    if r.returncode==0: return None
    open(J('logs','last.txt'),'a',encoding='utf-8').write('\n== ready_draw\n'+r.stderr[-3000:]);return (r.stderr.strip().splitlines() or ['?'])[-1][:160]
def turn(i,it):
    """ทำคลิปทีละงาน ระหว่างนี้ตัววาด 3 มิติหยุดคืนแรมให้ เสร็จแล้ววาดต่อจากเดิม"""
    BUSY.set()
    try: work(i,it)
    finally: BUSY.clear()
def work(i,it):
    import importlib;M=importlib.import_module('make');P=it.get('proj');c=dict(it.get('clip') or {});t=time.time();title=it.get('title') or (P or {}).get('title') or i
    def put(**k): c.update(k);patch(i,{'clip':c})
    if not P or not P.get('scenes'): put(state='error',error='งานนี้ยังไม่มีฉาก');return
    e=footage(P)
    if e: put(state='error',error=e);return
    e=ready_draw()
    if e: say('ตัวช่วยวาดภาพยังไม่พร้อม',e);put(state='error',error='ตัวช่วยวาดภาพยังไม่พร้อม บอก Claude ได้เลย');return
    say('เริ่มทำ',title);last=[0];st.update(pct=1,detail='',id=i);watch.tell('เริ่มทำคลิป: '+title)
    def hook(*a,**k):
        away.tick()
        s=' '.join(map(str,a)).strip();con and con.ON or print(s,flush=True);m=re.search(r'พากย์แล้ว (\d+)/(\d+)',s);d=re.search(r'วาดภาพ (\d+)/(\d+)',s)
        p=5+75*int(m[1])/int(m[2]) if m else 82+17*int(d[1])/int(d[2]) if d else None
        if p is None and not s.startswith(('กำลัง','คาดว่า','มีบาง')): return
        if p is not None: c['pct']=round(max(p,c.get('pct',0)))
        if d and time.time()-last[0]<15 and d[1]!=d[2]: return
        last[0]=time.time();c['msg']=re.sub(r' ปิดหน้าต่าง.*','',s);st.update(pct=c.get('pct',0),detail=c['msg'])
        try: patch(i,{'clip':c});beat('work',title,True)
        except Exception as e: say('ส่งสถานะไม่ได้ ทำต่อ',type(e).__name__)
    c.pop('error',None);put(state='working',pct=1,msg='กำลังเริ่ม',pc=socket.gethostname(),t0=int(t*1000));beat('work',title,True)
    M.print=hook;o=folder(M,i,title,it.get('ch'));k=hashlib.md5(json.dumps(P,sort_keys=True).encode()).hexdigest()[:12]
    try: M.make(dict(P=P,o=o,k=k,done=False,m=0))
    except Exception as e:
        open(J('logs','last.txt'),'a',encoding='utf-8').write(traceback.format_exc());say('ทำไม่สำเร็จ',e);watch.tell(f'ทำคลิปไม่สำเร็จ: {title}\nบอก Claude ให้ดูได้เลย');retry(lambda:put(state='error',error=str(e)[:120],msg=''));return
    open(os.path.join(o,'.item'),'w').write(i);w=[]
    try:
        b=os.path.join(o,'.body.mp4');os.path.exists(b) and os.remove(b);dress(o,P)
    except Exception as e: say('ใส่ภาพปกไม่สำเร็จ ใช้ปกเดิม',e)
    try: w=json.load(open(J('cache','work','v','weak.json')))
    except OSError: pass
    f={'ready':True};th=thumb(o)
    if th: f['thumb']=th
    tv=thumb(o,'ตั้ง')
    if tv: f['thumbV']=tv
    def fin():
        cur=doc(api('GET','/items/'+urllib.parse.quote(i,safe='')))[1]
        if cur.get('stage','draft')=='draft': f['stage']='review'
        c.pop('tries',None);c.update(state='done',pct=100,msg='',weak=w,folder=rel(o),took=int(time.time()-t),doneAt=int(time.time()*1000));patch(i,{**f,'clip':c})
    retry(fin);poke();say('เสร็จแล้ว',title);pv=glob.glob(glob.escape(o)+'/*ปกแนวตั้ง.jpg');watch.tell(f'คลิปเสร็จแล้ว: {title}\nใช้เวลา {(time.time()-t)/60:.0f} นาที เข้าเว็บไปตรวจและกดอนุมัติได้เลย',pv[0] if pv else None)
def poke():
    w=getattr(keep,'WAKE',None)
    if hasattr(w,'set'): w.set()      # มีคลิปใหม่ ให้ตัวส่งคลิปขึ้นเว็บทำงานเลย
def retry(f):
    """ผลลัพธ์ของงานต้องส่งถึงเว็บ เน็ตหลุดก็รอ"""
    for n in range(200):
        try: return f()
        except urllib.error.HTTPError as e:
            if e.code==404: say('งานนี้ถูกลบจากเว็บแล้ว');return
            err=e
        except (OSError,Unlinked) as e: err=e
        away.tick();say('รอเน็ตเพื่อส่งผล',type(err).__name__);time.sleep(min(300,POLL*(n+1)))
# ---------- หน้าเว็บเล็กในเครื่อง: เชื่อมบัญชี + เปิดดูคลิป (เข้าได้เฉพาะเครื่องนี้) ----------
class S(http.server.ThreadingHTTPServer): allow_reuse_address=not NT;daemon_threads=True   # บน Windows ค่าเดิมยอมให้เปิดซ้อนได้
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def ok(s): return s.headers.get('Host','') in(f'127.0.0.1:{PORT}',f'localhost:{PORT}')
    def page(s,t,code=200):
        b=('<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width"><title>Sailom Clip</title><style>body{background:#0f1214;color:#e8ecec;font:18px/1.6 Sarabun,Leelawadee UI,sans-serif;max-width:900px;margin:32px auto;padding:0 16px}a{color:#9fd3c7}video{width:100%;max-height:70vh;background:#000;border-radius:10px}</style>'+t).encode()
        s.send_response(code);s.send_header('Content-Type','text/html; charset=utf-8');s.send_header('Content-Length',str(len(b)));s.send_header('Referrer-Policy','no-referrer');s.end_headers();s.wfile.write(b)
    def go(s,u): s.send_response(303);s.send_header('Location',u);s.send_header('Cache-Control','no-store');s.end_headers()
    def do_GET(s):
        if not s.ok(): return s.send_error(403)
        p=urllib.parse.unquote(urllib.parse.urlparse(s.path).path)
        if p=='/pair': say('ส่งเบราว์เซอร์ไปหน้าเว็บเพื่อกดเชื่อม');return s.go(f'{WEB}?pair={PORT}.{NONCE}')
        if p=='/telegram' and not isinstance(watch,_NoWatch): return s.page(watch.page(nonce=NONCE))
        if p.startswith('/youtube') and not isinstance(yt,_NoWatch):
            if p=='/youtube/back': m=yt.arrive(urllib.parse.parse_qs(urllib.parse.urlparse(s.path).query));threading.Thread(target=beat,kwargs={'force':True},daemon=True).start();return s.page(yt.page(m,NONCE))
            return s.page(yt.page(nonce=NONCE))
        if p=='/facebook' and not isinstance(fb,_NoWatch): return s.page(fb.page(nonce=NONCE))
        if p=='/shopee' and not isinstance(shopee,_NoWatch): return s.page(shopee.page(nonce=NONCE))
        if p.startswith('/item/'):
            o=home(p[6:])
            if o: return s.go('/clips/'+urllib.parse.quote(rel(o))+'/')
            return s.page('<p>ไม่พบคลิปนี้ในคอมเครื่องนี้</p>',404)
        if p.startswith('/foot/'):                 # เปิดโฟลเดอร์สินค้าบนจอเครื่องนี้ ให้ลากวิดีโอมาวาง
            d=shelf(p[6:])
            if not d: return s.page('<p>ยังไม่มีโฟลเดอร์ของสินค้านี้ รอ 1-2 นาทีแล้วลองใหม่</p>',404)
            if NT: os.startfile(d)
            return s.page(f'<h1>{html.escape(os.path.basename(d))}</h1><p>เปิดโฟลเดอร์ให้แล้ว ลากวิดีโอที่ถ่ายมาวาง แล้วกลับไปที่เว็บ</p><p>ตอนนี้มี {len(shots(d))} ไฟล์</p>')
        base=os.path.realpath(J('clips'));q=os.path.realpath(os.path.join(base,p[7:].strip('/'))) if p.startswith('/clips/') else base
        if q!=base and not q.startswith(base+os.sep): return s.send_error(403)
        if os.path.isdir(q):
            ds=[d for d in sorted(os.listdir(q)) if os.path.isdir(os.path.join(q,d))];r0='' if q==base else urllib.parse.quote(rel(q))+'/'
            if ds or q==base: return s.page(f'<h1>{"คลิปในเครื่องนี้" if q==base else html.escape(rel(q))}</h1>'+''.join(f'<p><a href="/clips/{r0}{urllib.parse.quote(d)}/">{html.escape(d)}</a></p>' for d in ds))
            fs=sorted(f for f in os.listdir(q) if f[0]!='.');u=lambda f:'/clips/'+r0+urllib.parse.quote(f)
            return s.page(f'<h1>{html.escape(os.path.basename(q))}</h1>'+''.join(f'<h2>{"แนวตั้ง" if "แนวตั้ง" in f else "แนวนอน"}</h2><video controls preload=metadata src="{u(f)}"></video>' for f in fs if f.endswith('.mp4'))+'<h2>ไฟล์</h2>'+''.join(f'<p><a download href="{u(f)}">{html.escape(f)}</a></p>' for f in fs))
        if not os.path.isfile(q): return s.send_error(404)
        n=os.path.getsize(q);a,b=0,n-1;m=re.fullmatch(r'bytes=(\d*)-(\d*)',s.headers.get('Range',''))
        if m and (m[1] or m[2]): a,b=(int(m[1]),min(n-1,int(m[2]) if m[2] else n-1)) if m[1] else (max(0,n-int(m[2])),n-1)
        if a>b: return s.send_error(416)
        s.send_response(206 if m else 200);s.send_header('Content-Type',{'.mp4':'video/mp4','.jpg':'image/jpeg','.srt':'text/plain; charset=utf-8'}.get(os.path.splitext(q)[1],'application/octet-stream'));s.send_header('Accept-Ranges','bytes');s.send_header('Content-Length',str(b-a+1))
        if m: s.send_header('Content-Range',f'bytes {a}-{b}/{n}')
        s.end_headers()
        try:
            with open(q,'rb') as f:
                f.seek(a);left=b-a+1
                while left>0:
                    d=f.read(min(left,1<<18));left-=len(d);s.wfile.write(d)
        except OSError: pass
    def do_POST(s):
        global NONCE
        if s.ok() and s.path=='/telegram' and not isinstance(watch,_NoWatch):
            q=urllib.parse.parse_qs(s.rfile.read(min(int(s.headers.get('Content-Length',0)),4000)).decode())
            if not secrets.compare_digest(q.get('nonce',[''])[0],NONCE): return s.page('<p>หน้านี้หมดอายุ <a href="/telegram">เปิดใหม่</a></p>',403)
            m=watch.post(q);return s.page(watch.page(m,NONCE)) if m else s.go('/telegram')
        if s.ok() and s.path=='/youtube' and not isinstance(yt,_NoWatch):
            q=urllib.parse.parse_qs(s.rfile.read(min(int(s.headers.get('Content-Length',0)),4000)).decode())
            if not secrets.compare_digest(q.get('nonce',[''])[0].encode(),NONCE.encode()): return s.page('<p>หน้านี้หมดอายุ <a href="/youtube">เปิดใหม่</a></p>',403)
            m,u=yt.post(q);return s.go(u) if u else s.page(yt.page(m,NONCE))
        if s.ok() and s.path=='/facebook' and not isinstance(fb,_NoWatch):
            q=urllib.parse.parse_qs(s.rfile.read(min(int(s.headers.get('Content-Length',0)),8000)).decode())
            if not secrets.compare_digest(q.get('nonce',[''])[0].encode(),NONCE.encode()): return s.page('<p>หน้านี้หมดอายุ <a href="/facebook">เปิดใหม่</a></p>',403)
            m=fb.post(q);threading.Thread(target=beat,kwargs={'force':True},daemon=True).start();return s.page(fb.page(m,NONCE))
        if s.ok() and s.path=='/shopee' and not isinstance(shopee,_NoWatch):
            q=urllib.parse.parse_qs(s.rfile.read(min(int(s.headers.get('Content-Length',0)),4000)).decode())
            if not secrets.compare_digest(q.get('nonce',[''])[0].encode(),NONCE.encode()): return s.page('<p>หน้านี้หมดอายุ <a href="/shopee">เปิดใหม่</a></p>',403)
            m=shopee.post(q);threading.Thread(target=beat,kwargs={'force':True},daemon=True).start();return s.page(shopee.page(m,NONCE))
        if not s.ok() or s.path!='/pair': return s.send_error(403)
        say('ได้รับคำขอเชื่อมจากเว็บ');q=urllib.parse.parse_qs(s.rfile.read(min(int(s.headers.get('Content-Length',0)),20000)).decode())
        if not secrets.compare_digest(q.get('nonce',[''])[0],NONCE) or not q.get('token'): say('รหัสเชื่อมไม่ตรงหรือหมดอายุ');return s.page('<p>ลิงก์เชื่อมหมดอายุ <a href="/pair">ลองใหม่</a></p>',403)
        NONCE=secrets.token_urlsafe(24);save_token(q['token'][0]);_t['id']=None
        try: token();s.go(WEB)
        except Exception as e: say('เชื่อมไม่สำเร็จ',type(e).__name__);s.page('<p>เชื่อมไม่สำเร็จ <a href="/pair">ลองใหม่</a></p>',400)
def frames3d():
    """(วาดแล้ว, ทั้งหมด) ตอนการ์ดจอกำลังวาด ไม่ได้วาด = None"""
    try:
        g=json.load(open(J('gpu3d','status.json'),encoding='utf-8'))
        if g.get('state') not in('render','wait') or time.time()-os.path.getmtime(J('gpu3d','status.json'))>900: return None
        return g.get('frames',0),sum(len(x.get('only') or []) or x.get('n',0) for x in json.load(open(J('gpu3d','job.json'),encoding='utf-8'))['scenes'])
    except (OSError,ValueError,KeyError,TypeError,AttributeError): return None
def pulse():
    """เขียนสถานะสดให้หน้าต่างสถานะบนคอมอ่าน"""
    p=J('cache','now.json')
    while not QUIT.is_set():
        try:
            w=sys.modules.get('watch');h=dict(getattr(w,'LAST',None) or {});e=(getattr(w,'DAY',None) or {}).get(time.strftime('%Y-%m-%d'),0)/1000
            open(p+'.tmp','w',encoding='utf-8').write(json.dumps({'at':time.time(),**{k:st.get(k) for k in('state','msg','pct','detail')},**{k:h.get(k) for k in('ct','gt','df')},'kwh':round(e,2)},ensure_ascii=False));os.replace(p+'.tmp',p)
        except OSError: pass
        if con and con.ON: con.draw({**st,**{k:h.get(k) for k in('ct','gt','df')},'kwh':e},frames3d())
        QUIT.wait(3)
def panel(small=False):
    """หน้าต่างสถานะ ภาษาไทยถูกต้อง อ่านง่ายกว่าจอดำ ถ้าเปิดได้ให้ย่อจอดำลง"""
    if not NT or os.environ.get('HUB_NO_BROWSER'): return
    try:
        x=os.path.join(os.path.dirname(sys.executable),'pythonw.exe');x=x if os.path.exists(x) else sys.executable
        p=subprocess.Popen([x,J('studio','panel.py')],cwd=R,stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=open(J('logs','panel-err.txt'),'w'));time.sleep(4)
        if small and p.poll() in(None,0): import ctypes;h=ctypes.windll.kernel32.GetConsoleWindow();h and ctypes.windll.user32.ShowWindow(h,6)
    except Exception as e: say('หน้าต่างสถานะยังเปิดไม่ได้ ใช้จอดำไปก่อน',type(e).__name__)
def main():
    for d in('inbox',os.path.join('inbox','v2'),'cache','logs','สินค้า',*(os.path.join('clips',c) for c in CHN.values())): os.makedirs(J(d),exist_ok=True)
    fresh=lambda:[os.path.getmtime(f) for f in(__file__,J('studio','watch.py'),J('studio','yt.py'),J('studio','fb.py'),J('studio','shopee.py'),J('studio','stats.py'),J('studio','keep.py'),J('studio','away.py'),J('studio','gpu3d.py'),J('studio','screen.py')) if os.path.exists(f)];me=fresh()
    for n in range(8):                       # ตอนเปิดตัวเองใหม่ พอร์ตเดิมอาจยังปล่อยไม่ทัน
        try: srv=S(('127.0.0.1',PORT),H);break
        except OSError: time.sleep(2)
    else: say('โปรแกรมเปิดอยู่แล้ว เปิดหน้าต่างสถานะให้');panel();raise SystemExit(3)
    o=J('cache','link.bin')                    # ย้ายชื่อกุญแจ: โปรแกรมรุ่นเก่าที่ค้างอยู่เบื้องหลังจะหากุญแจไม่เจอแล้วหยุดอ่านฐานข้อมูลเอง
    if os.path.exists(o): os.path.exists(TOK) and os.remove(o) or os.path.exists(o) and os.replace(o,TOK)
    threading.Thread(target=srv.serve_forever,daemon=True).start()
    os.environ.update(PYTHONUTF8='1',CLIP_UI='1');threading.Thread(target=side,daemon=True).start()
    con and con.start(R)
    threading.Thread(target=pulse,daemon=True).start();threading.Thread(target=panel,args=(True,),daemon=True).start()
    global watch,yt,fb,shopee,stats,keep,away
    try:
        sys.path.insert(0,J('studio'));import watch as w_;w_.start(sys.modules[__name__]);watch=w_
    except Exception as e: say('ตัวแจ้งเตือนยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__)
    try: import yt as y_;y_.start(sys.modules[__name__]);yt=y_
    except Exception as e: say('ตัวส่ง YouTube ยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    try: import fb as f_;f_.start(sys.modules[__name__]);fb=f_
    except Exception as e: say('ตัวส่ง Facebook ยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    try: import shopee as s_;s_.start(sys.modules[__name__]);shopee=s_
    except Exception as e: say('ตัวเชื่อม Shopee ยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    try: import stats as t_;t_.start(sys.modules[__name__]);stats=t_
    except Exception as e: say('ตัวเก็บสถิติยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    try: import make;make.tools()
    except Exception as e: say('เตรียมเครื่องมือไม่สำเร็จ',e)
    try: import keep as k_;k_.start(sys.modules[__name__]);keep=k_
    except Exception as e: say('ตัวสำรองยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    try: import away as a_;a_.start(sys.modules[__name__]);away=a_
    except Exception as e: say('ตัวดูแลตอนไม่อยู่ยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    g3=None
    try: import gpu3d as g3;g3.start(sys.modules[__name__])
    except Exception as e: say('ตัววาด 3 มิติยังใช้ไม่ได้ ทำคลิปได้ตามปกติ',type(e).__name__,e)
    say('เปิดค้างไว้ได้เลย ย่อหน้าต่างนี้ได้ แต่อย่าปิด');asked=False;first=True;wait=0
    while True:
        away.tick()
        try:
            token()
            if first:
                for i,it in query('working'):
                    if (it.get('clip') or {}).get('pc')==socket.gethostname(): 
                        n=(it['clip'].get('tries') or 0)+1      # คลิปที่ทำแล้วล้มทั้งโปรแกรมซ้ำๆ ต้องไม่ขวางคิวตลอดไป
                        patch(i,{'clip':{**it['clip'],'tries':n,**({'state':'queued','msg':'ทำต่อจากที่ค้าง'} if n<6 else {'state':'error','error':'ทำค้างซ้ำหลายรอบ พักไว้ก่อน บอก Claude ได้เลย'})}})
                beat('idle','พร้อมทำงาน',True);migrate();inbox();snapshot(True);first=False;say('เชื่อมกับเว็บแล้ว รองานอยู่');e=ready_draw();say('ตัวช่วยวาดภาพพร้อม' if not e else 'ตัวช่วยวาดภาพยังไม่พร้อม '+e)
            if fresh()!=me:                # Claude ส่งรุ่นใหม่มา เปิดตัวเองใหม่ก่อนเริ่มงานถัดไป
                say('มีรุ่นใหม่ กำลังเปิดใหม่');QUIT.set();con and con.stop();watch.stop();yt.stop();fb.stop();stats.stop();keep.stop();away.stop();g3 and g3.stop();time.sleep(3);srv.shutdown();srv.server_close();raise SystemExit(subprocess.call([sys.executable,os.path.abspath(__file__)]))
            q=query('queued')
            if q:
                if busy_elsewhere(): beat('work','กำลังทำคลิปที่สั่งเองอยู่ งานจากเว็บรอคิว')
                else: turn(*min(q,key=lambda x:(x[1].get('clip') or {}).get('t',0)));beat('idle','พร้อมทำงาน',True);snapshot(True);continue
            if pend() and not busy_elsewhere(): recover()
            nudge()
            if st['state']!='idle' and not q: beat('idle','พร้อมทำงาน')
            wait=0
        except Unlinked:
            first=True
            if not asked: asked=True;say('ยังไม่ได้เชื่อมกับเว็บ กำลังเปิดหน้าให้กดเชื่อม');os.environ.get('HUB_NO_BROWSER') or webbrowser.open(f'http://127.0.0.1:{PORT}/pair')
        except urllib.error.HTTPError as e: say('เว็บตอบกลับผิดปกติ',e.code);wait=min(300,wait*2+30)
        except (OSError,ValueError) as e: say('เน็ตมีปัญหา จะลองใหม่เอง',type(e).__name__);wait=min(300,wait*2+30)
        except Exception as e:
            open(J('logs','last.txt'),'a',encoding='utf-8').write(traceback.format_exc());say('สะดุด จะลองใหม่เอง',type(e).__name__,e);wait=min(300,wait*2+30)
        time.sleep(POLL if not wait else wait)
if __name__=='__main__':
    try: main()
    except KeyboardInterrupt: pass
