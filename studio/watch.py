"""เฝ้าคอมแล้วแจ้งเตือนทาง Telegram: ความร้อน ความหนัก แรม ดิสก์ สถานะทำคลิป และเตือนเวลาลงคลิป
ส่งออกอย่างเดียว บอตตอบเฉพาะแชทของเจ้าของที่กดเชื่อมด้วยรหัส สั่งอะไรกับคอมไม่ได้นอกจากถามสถานะ รหัสบอตเข้ารหัสไว้ในเครื่องนี้เท่านั้น"""
import html,json,os,re,secrets,shutil,socket,subprocess,sys,threading,time,urllib.error,urllib.parse,urllib.request
API=os.environ.get('HUB_TG','https://api.telegram.org');STEP=float(os.environ.get('HUB_TG_STEP',15));NT=os.name=='nt'
H=None;STOP=threading.Event();C={};LINK={'code':None};LOCK=threading.Lock();LAST={};PS=None
KB={'keyboard':[[{'text':'สถานะ'}],[{'text':'เงียบ 3 ชั่วโมง'},{'text':'เปิดแจ้งเตือน'}]],'resize_keyboard':True}
P=lambda *a:H.J('cache',*a)
def load():
    try: C.update(json.loads(H.dpapi(open(P('telegram.bin'),'rb').read(),False).decode()))
    except (OSError,ValueError): pass
def store():
    b=H.dpapi(json.dumps(C).encode(),True);open(P('telegram.bin'),'wb').write(b)
    if not NT: os.chmod(P('telegram.bin'),0o600)
def forget(): C.clear();LINK['code']=None;os.path.exists(P('telegram.bin')) and os.remove(P('telegram.bin'))
def call(m,d=None,tok=None,timeout=20,photo=None):
    u=f'{API}/bot{tok or C["token"]}/{m}'
    if photo:
        b=secrets.token_hex(12);q=b''.join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k,v in d.items())+f'--{b}\r\nContent-Disposition: form-data; name="photo"; filename="cover.jpg"\r\nContent-Type: image/jpeg\r\n\r\n'.encode()+open(photo,'rb').read()+f'\r\n--{b}--\r\n'.encode();h={'Content-Type':'multipart/form-data; boundary='+b}
    else: q=json.dumps(d or {}).encode();h={'Content-Type':'application/json'}
    return json.load(urllib.request.urlopen(urllib.request.Request(u,q,h),timeout=timeout))['result']
def send(t,photo=None):
    """คืน True ถ้าส่งถึง เน็ตหลุดหรือยังไม่เชื่อมไม่ทำให้งานหลักล้ม"""
    if not C.get('chat'): return False
    try:
        if photo and os.path.exists(photo): call('sendPhoto',{'chat_id':C['chat'],'caption':t[:1000]},photo=photo,timeout=60)
        else: call('sendMessage',{'chat_id':C['chat'],'text':t[:4000],'reply_markup':KB})
        return True
    except Exception as e: H.say('ส่ง Telegram ไม่ได้',type(e).__name__,getattr(e,'code',''));return False
def tell(t,photo=None):
    """แจ้งเหตุการณ์ (เงียบไว้ถ้าผู้ใช้สั่งเงียบ)"""
    if C.get('chat') and time.time()>=C.get('mute',0): threading.Thread(target=send,args=(t,photo),daemon=True).start()
# ---------- วัดค่า ----------
def psutil_():
    global PS
    if PS is None:
        try: import psutil;PS=psutil
        except ImportError:
            u=H.J('tools','uv.exe');PS=False
            if os.path.exists(u):
                try: subprocess.run([u,'pip','install','-q','--no-deps','--python',sys.executable,'psutil'],check=True,timeout=300,env={**os.environ,'UV_LINK_MODE':'copy','UV_CACHE_DIR':H.J('tools','cache')});import importlib;importlib.invalidate_caches();import psutil;PS=psutil
                except Exception as e: H.say('ลงตัววัดเครื่องไม่สำเร็จ',type(e).__name__)
    return PS or None
def afterburner():
    """อุณหภูมิซีพียูจาก MSI Afterburner ที่เปิดอยู่ (Windows ไม่ให้โปรแกรมทั่วไปอ่านเอง) ไม่เปิด = None"""
    if not NT: return None
    import ctypes,struct;k=ctypes.windll.kernel32
    k.OpenFileMappingW.restype=ctypes.c_void_p;k.MapViewOfFile.restype=ctypes.c_void_p;k.MapViewOfFile.argtypes=[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_uint32,ctypes.c_size_t];k.UnmapViewOfFile.argtypes=[ctypes.c_void_p];k.CloseHandle.argtypes=[ctypes.c_void_p]
    h=k.OpenFileMappingW(4,False,'MAHMSharedMemory')
    if not h: return None
    p=k.MapViewOfFile(h,4,0,0,0);v=None
    try:
        if p:
            sig,_,hs,n,es=struct.unpack('<5I',ctypes.string_at(p,20))
            if sig==0x4D41484D and es>=1304 and n<512: v=mahm(ctypes.string_at(p+hs,n*es),n,es)
    finally:
        if p: k.UnmapViewOfFile(p)
        k.CloseHandle(h)
    return v
def mahm(b,n,es):
    import struct;L=[]
    for i in range(n):
        e=b[i*es:(i+1)*es];m=e[:260].split(b'\0')[0].decode('latin1').lower();x=struct.unpack_from('<f',e,1300)[0]
        if re.fullmatch(r'cpu\d* temperature',m) and 1<x<130: L.append(((m=='cpu temperature'),x))
    return round(max(L)[1] if any(a for a,_ in L) else max(x for _,x in L)) if L else None
def gpu():
    x=shutil.which('nvidia-smi')
    if not x: return None
    try:
        r=subprocess.run([x,'--query-gpu=temperature.gpu,utilization.gpu,power.draw,fan.speed','--format=csv,noheader,nounits'],capture_output=True,text=True,timeout=10,creationflags=0x08000000 if NT else 0).stdout.strip().splitlines()[0].split(',');f=lambda x:float(x) if re.fullmatch(r'\s*[\d.]+\s*',x) else None;return int(r[0]),int(r[1]),f(r[2]) if len(r)>2 else None,f(r[3]) if len(r)>3 else None
    except Exception: return None
_lhm=0
def lhm():
    """LibreHardwareMonitor (ฟรี) ถ้าเจ้าของเปิดไว้พร้อม Remote Web Server: ความร้อนซีพียู พัดลมทุกตัว กำลังไฟซีพียู"""
    global _lhm
    if time.time()<_lhm: return {}
    try: d=json.load(urllib.request.urlopen(os.environ.get('LHM','http://127.0.0.1:8085/data.json'),timeout=2))
    except Exception: _lhm=time.time()+300;return {}
    o={'fan':[]};num=lambda v:float(re.sub(r'[^\d.]','',v.replace(',','.')) or 0)
    def go(n,cpu):
        t=str(n.get('Text',''));v=str(n.get('Value',''));cpu=cpu or bool(re.search(r'ryzen|intel core|\bcpu\b',t,re.I) and n.get('Children'))
        if v.endswith('RPM') and num(v)>0: o['fan'].append([t[:24],round(num(v))])
        elif cpu and re.search(r'°?C$',v) and re.search(r'tctl|tdie|package',t,re.I): o['ct']=max(o.get('ct',0),round(num(v)))
        elif cpu and v.endswith('W') and re.search(r'package',t,re.I): o['cw']=num(v)
        for c in n.get('Children') or []: go(c,cpu)
    go(d,False);return o
def watts(s):
    """กำลังไฟที่ปลั๊กโดยประมาณ ไม่รวมจอ: ซีพียู + การ์ดจอ + บอร์ด แรม ดิสก์ พัดลม แล้วหารประสิทธิภาพตัวจ่ายไฟ"""
    cw=s.get('cw') or 15+72*(s.get('cpu') or 0)/100;return round((cw+(s.get('gw') or 12)+25)/.87)
DAY={};HIST=[];_pub=[0,0]
def energy(s,now=None):
    """สะสมหน่วยไฟต่อวัน และเก็บเส้น 24 ชั่วโมง ทุก 10 นาที"""
    now=now or s['t'];f=P('energy.json')
    if not DAY and not HIST:
        try: j=json.load(open(f));DAY.update(j['day']);HIST.extend(j['hist'])
        except (OSError,ValueError,KeyError,TypeError): pass
    dt=now-_pub[1] if _pub[1] else 0;_pub[1]=now
    if 0<dt<=180: k=time.strftime('%Y-%m-%d',time.localtime(now));DAY[k]=round(DAY.get(k,0)+s['w']*dt/3600,3)
    if not HIST or now-HIST[-1][0]>=600: HIST.append([int(now),round(s.get('cpu') or 0),s.get('ct') or 0,s.get('gt') or 0,s['w']]);HIST[:]=[x for x in HIST if now-x[0]<=86400][-150:]
    for k in sorted(DAY)[:-70]: DAY.pop(k)
def publish(s,now=None):
    """ส่งขึ้นเว็บทุก 3 นาที เปิดดูจากมือถือที่ไหนก็ได้ (อ่านได้เฉพาะบัญชีเจ้าของ)"""
    now=now or time.time()
    if now-_pub[0]<180: return
    _pub[0]=now
    with open(P('energy.json')+'.tmp','w') as f: json.dump({'day':DAY,'hist':HIST},f);f.flush();os.fsync(f.fileno())      # ไฟดับกลางคันไฟล์ต้องไม่หาย
    os.replace(P('energy.json')+'.tmp',P('energy.json'))
    r=lambda k,n=0:None if s.get(k) is None else round(s[k],n) if n else round(s[k])
    up=round((now-PS.boot_time())/3600,1) if PS else None
    H.patch('pc-health',{'kind':'stat','at':int(now*1000),'cpu':r('cpu'),'ct':r('ct'),'gt':r('gt'),'gu':r('gu'),'gf':r('gf'),'fan':[f'{a}|{b}' for a,b in s.get('fan') or []][:8],'mu':r('mu',1),'mt':r('mt'),'df':r('df'),'w':s['w'],'up':up,'day':DAY,'hist':json.dumps(HIST,separators=(',',':')),'bad':[x[2] for x in checks(s) if x[1]],'tg':bool(C.get('chat')),'away':(lambda f:f() if f else {})(getattr(getattr(H,'away',None),'info',None)) or {}},exists=None)
def sample():
    p=psutil_();s={'t':time.time()};g=gpu();s.update(lhm())
    if g: s['gt'],s['gu'],s['gw'],s['gf']=g
    if not s.get('ct'):
        try: s['ct']=afterburner()
        except Exception: s['ct']=None
    d=shutil.disk_usage(H.R);s['df']=d.free/2**30
    if p:
        s['cpu']=p.cpu_percent(None);m=p.virtual_memory();s['mu'],s['mt'],s['mp']=(m.total-m.available)/2**30,m.total/2**30,m.percent;T={};n=p.cpu_count() or 1
        for q in p.process_iter(['name']):
            try: c=q.cpu_percent(None)
            except Exception: continue
            m_=(q.info['name'] or '').replace('.exe','')
            if q.pid and 'Idle' not in m_: T[m_]=T.get(m_,0)+c/n
        s['top']=max(T.items(),key=lambda x:x[1]) if T else None
    s['w']=watts(s);LAST.clear();LAST.update(s);return s
HOT={'ct':85,'gt':83}
def heat(v,k): return 'ร้อนเกินไป' if v>=HOT[k]+5 else 'ร้อน' if v>=HOT[k] else 'อุ่น' if v>=70 else 'ปกติ'
def status():
    s=dict(LAST) or sample();j=H.st;L=[f'คอม {socket.gethostname()} เวลา {time.strftime("%H:%M")}','']
    L.append('กำลังทำคลิป: '+j['msg']+(f'\nคืบหน้า {j["pct"]}%  {j.get("detail","")}' if j.get('pct') else '') if j['state']=='work' else 'ว่างอยู่ พร้อมทำคลิป')
    L.append('')
    if 'cpu' in s: L.append(f'ซีพียู ทำงาน {s["cpu"]:.0f}%'+(f'  {s["ct"]}°C {heat(s["ct"],"ct")}' if s.get('ct') else '  (ดูความร้อนไม่ได้ ต้องเปิด MSI Afterburner หรือ LibreHardwareMonitor)'))
    if 'gt' in s: L.append(f'การ์ดจอ ทำงาน {s["gu"]}%  {s["gt"]}°C {heat(s["gt"],"gt")}')
    if 'mu' in s: L.append(f'แรม ใช้ {s["mu"]:.0f} จาก {s["mt"]:.0f} GB')
    if s.get('fan'): L.append('พัดลม '+', '.join(f'{a} {b} รอบ' for a,b in s['fan'][:5]))
    d=DAY.get(time.strftime('%Y-%m-%d'),0)/1000;L.append(f'กินไฟราว {s["w"]} วัตต์  วันนี้ {d:.2f} หน่วย ราว {d*8:.0f} บาท (หน่วยละ 8)')
    L.append(f'ดิสก์เหลือ {s["df"]:.0f} GB')
    if s.get('top') and s['top'][1]>=5: L.append(f'โปรแกรมที่ใช้หนักสุด: {s["top"][0]} {s["top"][1]:.0f}%')
    b=[x for x in checks(s) if x[1]];L+=['','ควรดูหน่อย: '+', '.join(x[2] for x in b) if b else 'สรุป: '+('ทำงานหนักเพราะกำลังทำคลิป เป็นปกติ' if j['state']=='work' else 'ปกติดี')]
    if time.time()<C.get('mute',0): L.append('ปิดแจ้งเตือนอยู่ถึง '+time.strftime('%H:%M',time.localtime(C['mute'])))
    return '\n'.join(L)
def checks(s):
    """(ชื่อ, ผิดปกติไหม, ข้อความ, ต้องผิดต่อเนื่องกี่วินาทีก่อนเตือน)"""
    w=H.st['state']=='work';o=[]
    for k,n in(('ct','ซีพียู'),('gt','การ์ดจอ')):
        if s.get(k): o.append((k,s[k]>=HOT[k],f'{n}ร้อน {s[k]}°C',60))
    if 'mp' in s: o.append(('mem',s['mp']>=93,f'แรมเกือบเต็ม {s["mp"]:.0f}%',120))
    o.append(('disk',s['df']<15,f'ดิสก์เหลือ {s["df"]:.0f} GB',0))
    if 'cpu' in s: o.append(('busy',not w and s['cpu']>=90,f'ซีพียูทำงาน {s["cpu"]:.0f}% ทั้งที่ไม่ได้ทำคลิป'+(f' ({s["top"][0]})' if s.get('top') else ''),600))
    return o
TIP={'ct':'พักเครื่อง เช็กพัดลมและฝุ่น ถ้าเป็นบ่อยควรเปลี่ยนซิลิโคน','gt':'เช็กพัดลมการ์ดจอและช่องลม','mem':'ปิดโปรแกรมหรือแท็บที่ไม่ใช้','disk':'ลบไฟล์ที่ไม่ใช้ โดยเฉพาะคลิปที่ลงแล้ว','busy':'ถ้าไม่ได้เปิดอะไรไว้ ลองดูใน Task Manager'}
_b={}
def judge(s,now=None):
    """คืนข้อความเตือนที่ต้องส่งตอนนี้ เรื่องเดิมไม่ย้ำใน 45 นาที และบอกเมื่อกลับมาปกติ"""
    now=now or time.time();out=[]
    for k,bad,tx,hold in checks(s):
        b=_b.setdefault(k,{'since':None,'sent':-1e9,'on':False})
        if bad:
            b['since']=b['since'] or now
            if now-b['since']>=hold and now-b['sent']>=2700: b['sent']=now;b['on']=True;out.append(f'เตือน: {tx}\n{TIP[k]}')
        else:
            b['since']=None
            if b['on']: b['on']=False;b['sent']=-1e9;out.append({'ct':'ซีพียูเย็นลงแล้ว','gt':'การ์ดจอเย็นลงแล้ว','mem':'แรมกลับมาปกติแล้ว','disk':'ดิสก์มีที่ว่างพอแล้ว','busy':'ซีพียูกลับมาปกติแล้ว'}[k])
    return out
def reminders(now=None):
    """เตือนก่อนลงคลิป 30 นาที และตอนถึงเวลา จากรายการในเว็บ"""
    now=now or time.time();f=P('reminded.json');out=[]
    try: I=json.load(open(P('web-state.json'),encoding='utf-8'))['items']
    except (OSError,ValueError,KeyError): return out
    try: S=json.load(open(f))
    except (OSError,ValueError): S={}
    for i,x in I.items():
        if x.get('kind') or x.get('stage')!='sched' or not x.get('at'): continue
        try: t=time.mktime(time.strptime(x['at'][:16],'%Y-%m-%dT%H:%M'))
        except ValueError: continue
        left=[p for p in(x.get('plats') or [x.get('plat','')]) if p and p not in(x.get('posted') or {})]
        for k,a,b in(('30',t-1800,t-300),('0',t,t+3600)):
            key=f'{i}|{x["at"]}|{k}'
            if a<=now<b and key not in S:
                S[key]=int(now);n=H.CHN.get(x.get('ch'),'');out.append((f'อีก {max(1,round((t-now)/60))} นาทีถึงเวลาลงคลิป' if k=='30' else 'ถึงเวลาลงคลิปแล้ว')+f'\n{n}: {x.get("title","")}\nลงที่: {", ".join(left)}'+('\n\nแคปชัน (กดค้างเพื่อก๊อป)\n'+x['cap'] if k=='0' and x.get('cap') else ''))
    if out: json.dump({k:v for k,v in S.items() if now-v<864000},open(f,'w'))
    return out
# ---------- วงทำงาน ----------
def watcher():
    try: gone=time.time()-os.path.getmtime(P('alive.txt'))
    except OSError: gone=0
    try: sample()
    except Exception: pass
    if gone>600: tell(f'คอมกลับมาเปิดแล้ว หายไป {gone/60:.0f} นาที' if gone<7200 else f'คอมเปิดแล้ว ปิดไป {gone/3600:.0f} ชั่วโมง')
    while not STOP.wait(STEP):
        try:
            open(P('alive.txt'),'w').write('1');s=sample();energy(s)
            try: publish(s)
            except Exception as e: H.say('ส่งสถานะคอมขึ้นเว็บไม่ได้',type(e).__name__)
            if not C.get('chat'): continue
            for m in judge(s)+reminders(): tell(m)
        except Exception as e: H.say('ตัวเฝ้าคอมสะดุด ทำต่อ',type(e).__name__)
def listen():
    off=0
    while not STOP.is_set():
        if not C.get('token'): STOP.wait(2);continue
        try:
            for u in call('getUpdates',{'offset':off,'timeout':25,'allowed_updates':['message']},timeout=40):
                off=u['update_id']+1;m=u.get('message') or {};c=(m.get('chat') or {});t=(m.get('text') or '').strip()
                if STOP.is_set(): return
                handle(c,t)
        except urllib.error.HTTPError as e:
            if e.code in(401,404): H.say('รหัสบอต Telegram ใช้ไม่ได้แล้ว ตั้งใหม่ที่ http://127.0.0.1:%s/telegram'%H.PORT);forget()
            STOP.wait(10)
        except Exception: STOP.wait(10)
def handle(c,t):
    if c.get('type')!='private': return
    if LINK['code'] and re.fullmatch(r'(/start\s+)?'+LINK['code'],t):
        LINK['code']=None;C['chat']=c['id'];store();H.say('เชื่อม Telegram แล้ว');send('เชื่อมแล้วครับ กดปุ่ม "สถานะ" ดูคอมได้ตลอด\nจะเตือนเมื่อร้อน แรมหรือดิสก์ใกล้เต็ม คลิปเสร็จ และถึงเวลาลงคลิป\n\n'+status());return
    if c.get('id')!=C.get('chat'): return                     # คนอื่นทักมา ไม่ตอบ
    if 'เงียบ' in t: C['mute']=time.time()+10800;store();send('ปิดแจ้งเตือน 3 ชั่วโมง ยังถามสถานะได้')
    elif 'เปิดแจ้ง' in t: C['mute']=0;store();send('เปิดแจ้งเตือนแล้ว')
    else: send(status())
def page(msg='',nonce=''):
    n=f'<input type=hidden name=nonce value="{nonce}">';m=f'<p style="color:#ffc21a">{html.escape(msg)}</p>' if msg else '';F='<form method=post action=/telegram style="margin:16px 0">';B='style="font:inherit;padding:10px 20px;border-radius:999px;border:0;background:#ffc21a;color:#1a1200;cursor:pointer"'
    if C.get('chat'): return f'<h1>Telegram เชื่อมแล้ว</h1>{m}<p>บอต @{html.escape(C.get("bot",""))}</p>{F}{n}<button {B} name=do value=test>ส่งข้อความทดสอบ</button></form>{F}{n}<button {B} name=do value=off>เลิกเชื่อม</button></form>'
    if C.get('token'):
        LINK['code']=LINK['code'] or secrets.token_hex(8);u=f'https://t.me/{C["bot"]}?start={LINK["code"]}'
        return f'<meta http-equiv=refresh content=5><h1>เหลืออีกนิดเดียว</h1>{m}<p>1. เปิดบอต <a href="{u}" target=_blank>@{html.escape(C["bot"])}</a> แล้วกด Start</p><p>หรือเปิดบอตในมือถือ แล้วส่งข้อความนี้ให้บอต</p><p style="font-size:26px"><b>{LINK["code"]}</b></p><p>หน้านี้จะเปลี่ยนเองเมื่อเชื่อมสำเร็จ</p>{F}{n}<button {B} name=do value=off>เริ่มใหม่</button></form>'
    return f'<h1>แจ้งเตือนทาง Telegram</h1>{m}<p>1. ใน Telegram ค้นหา <b>@BotFather</b> ส่งคำว่า <b>/newbot</b> แล้วตั้งชื่อตามที่ถาม (ชื่อที่สองต้องลงท้ายด้วย bot)</p><p>2. ก๊อปรหัสยาวๆ ที่ได้ มาวางตรงนี้ แล้วกดบันทึก</p>{F}{n}<input type=password name=token autocomplete=off placeholder="วางรหัสบอตที่นี่" style="font:inherit;width:100%;padding:12px;border-radius:10px;border:1px solid #444;background:#1b1f24;color:#fff;margin:0 0 12px"><button {B}>บันทึก</button></form><p>รหัสเก็บแบบเข้ารหัสในคอมเครื่องนี้เท่านั้น อย่าส่งให้ใคร รวมถึงในแชท</p>'
def post(q):
    do=q.get('do',[''])[0]
    if do=='off': forget();return 'เลิกเชื่อมแล้ว'
    if do=='test': return 'ส่งแล้ว ดูใน Telegram' if send(status()) else 'ส่งไม่ได้ เช็กเน็ต'
    t=q.get('token',[''])[0].strip()
    if not re.fullmatch(r'\d{5,15}:[\w-]{30,60}',t): return 'รหัสไม่ถูกแบบ ต้องเป็นตัวเลข ตามด้วย : แล้วตัวอักษรยาวๆ'
    try: b=call('getMe',tok=t)
    except urllib.error.HTTPError: return 'Telegram ไม่รับรหัสนี้ ก๊อปใหม่ให้ครบ'
    except Exception: return 'ต่อ Telegram ไม่ได้ เช็กเน็ต'
    C.clear();C.update(token=t,bot=b['username']);LINK['code']=None;store();return ''
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;STOP.clear();load()
    for f in(watcher,listen): threading.Thread(target=f,daemon=True).start()
    H.say('แจ้งเตือน Telegram เปิดอยู่' if C.get('chat') else f'อยากให้แจ้งเตือนเข้า Telegram เปิด http://127.0.0.1:{H.PORT}/telegram')
