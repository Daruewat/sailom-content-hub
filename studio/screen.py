"""หน้าจอ CMD แบบสรุปหน้าเดียว มีสีและแถบความคืบหน้า ใช้คำอังกฤษสั้นๆ เพราะจอ CMD วางสระไทยไม่ถูก
รายละเอียดภาษาไทยอยู่ในหน้าต่างสถานะ (panel.py) และ logs/hub.txt"""
import os,sys,re,json,time,threading
from collections import deque
E='\x1b[';C=dict(g='92',b='96',y='93',r='91',w='97',d='90',t='37');LK=threading.Lock();EV=deque(maxlen=10);ON=False;ROOT='.'
CH={'tuppa':'Ghost','fish':'Fishing','hl':'Room','pj':'Pa Jaew','lr':'Last Rule','en':'Norm','mc':'JSL TV'};_t={'at':0,'m':{}}
def c(k,s,b=0): return f'{E}{"1;" if b else ""}{C[k]}m{s}{E}0m'
def bar(f): return f'{E}104m{" "*f}{E}100m{" "*(36-f)}{E}0m'      # ใช้สีพื้นแทนตัวอักษรบล็อก ไม่เพี้ยนทุกฟอนต์
def chan(title):
    """ชื่อเรื่องภาษาไทย -> ชื่อช่องภาษาอังกฤษ"""
    f=os.path.join(ROOT,'cache','web-state.json')
    try:
        m=os.path.getmtime(f)
        if m!=_t['at']: _t['m']={str(x.get('title')).strip():x.get('ch') for x in json.load(open(f,encoding='utf-8'))['items'].values() if isinstance(x,dict) and not x.get('kind') and x.get('title')};_t['at']=m
    except (OSError,ValueError,KeyError,AttributeError): pass
    k=title.strip()
    if 'เสียง' in k and 'ลบได้' in k: return 'Voice recording'
    q=_t['m'].get(k) or next((v for a,v in _t['m'].items() if len(a)>12 and (k.startswith(a) or a.startswith(k))),None);return CH.get(q,'')
def en(s):
    """บรรทัดในสมุดบันทึก -> (สี, ป้าย, ข้อความอังกฤษ) ไม่รู้จัก = None"""
    w=lambda t,x:t+(f' - {x}' if x else '')
    for p,k,tag,t in((r'เผยแพร่ใน (\S+) แล้ว (.+)','g',' OK ','Posted on {}'),(r'อยู่ใน (\S+) แล้ว รอเผยแพร่ (.+?)(?: \d{4}-\S+)?$','b','WAIT','Scheduled on {}'),(r'กำลังส่งขึ้น (\S+) (.+)','b',' .. ','Uploading to {}')):
        m=re.match(p,s)
        if m: return k,tag,w(t.format(m[1]),chan(m[2]))
    for p,k,tag,t in((r'เริ่มทำ (.+)','b',' .. ','Started'),(r'เสร็จแล้ว (.+)','g',' OK ','Finished'),(r'ส่งคลิปให้ดูในเว็บแล้ว (.+?)(?: [\d.]+ MB)?$','g',' OK ','Preview ready on web')):
        m=re.match(p,s)
        if m: return k,tag,w(t,chan(m[1]))
    m=re.match(r'สำรองงานแล้ว \S+ (\d+) MB',s)
    if m: return 'd',' OK ',f'Backup done ({m[1]} MB)'
    m=re.match(r'อัปเดตเว็บตามที่สั่งในแชท (\d+)',s)
    if m: return 'd',' OK ',f'Got {m[1]} job(s) from Claude'
    for p,k,tag,t in(('ใส่ปกใน YouTube ไม่ได้','y','NOTE','YouTube cover not allowed yet, used a frame'),('คลิปใกล้หมด','b',' .. ','Running low on clips, making a new one'),('เปิดเว็บแล้วแต่ยังไม่มี','y','NOTE','No new clip yet, will try again'),('เริ่มวาดการ์ตูน 3 มิติ','b',' .. ','3D rendering started'),('วาดการ์ตูน 3 มิติเสร็จ','g',' OK ','3D rendering finished'),('ต่อไฟล์คลิปแล้ว','d',' OK ','Clip received'),('แจ้งว่าขาดภาพ','y','NOTE','A scene needs a drawing'),('เชื่อมกับเว็บแล้ว','g',' OK ','Connected to the web'),('มีรุ่นใหม่','b',' .. ','Updating, back in about 15 seconds'),('ลบถาวรจากถังขยะ','d',' OK ','Trash emptied'),('ทำไม่สำเร็จ','r','FAIL','A clip failed, ask Claude'),('สะดุด','y','NOTE','Small hiccup, will retry')):
        if s.startswith(p): return k,tag,t
    m=re.match(r'(Facebook|YouTube) รอรอบหน้า',s)
    if m: return 'y','NOTE',f'{m[1]} did not answer, will retry'
    if s.startswith('คำสั่งจากแชทใช้ไม่ได้'): return 'y','NOTE','A job from Claude was not valid'
    if 'ไม่สำเร็จ' in s: return 'r','FAIL','Something failed, ask Claude'
    if 'ไม่ได้' in s and 'ทำคลิปได้ตามปกติ' in s: return 'y','NOTE','One helper is off, clips still work'
    return None
def event(t,s):
    q=en(s)
    if q:
        with LK:
            if EV and EV[-1][3]==q[2] and EV[-1][1]==q[0]: EV.pop()
            EV.append((t[:5],*q))
def page(n,total=None,W=66):
    """หนึ่งหน้า = รายการบรรทัด (n = ข้อมูลเดียวกับ cache/now.json)"""
    L=c('d','-'*W);wk=n.get('state')=='work';o=['','  '+c('w','SAILOM CLIP',1)+' '*(W-16)+c('t',time.strftime('%H:%M')),'  '+L,'']
    if wk:
        p=max(0,min(100,int(n.get('pct') or 0)));d=str(n.get('detail') or '');m=re.search(r'(\d+)/(\d+)',d);r=re.search(r'อีกราว (\d+) นาที',d);h=chan(str(n.get('msg') or ''));st='Voice' if 'พากย์' in d else 'Drawing' if 'วาด' in d or 'ภาพ' in d else 'Preparing';f=round(36*p/100)
        o+=['  '+c('b','WORKING',1)+'   '+c('w',h or 'Making a clip'),'  '+bar(f)+c('w',f'  {p:3d}%',1),'  '+c('t',st+(f' {m[1]} of {m[2]}' if m else '')+(f', about {r[1]} min left' if r and int(r[1]) else ''))]
    elif total: p=min(100,round(100*total[0]/max(1,total[1])));f=round(36*p/100);o+=['  '+c('b','RENDERING 3D',1),'  '+bar(f)+c('w',f'  {p:3d}%',1),'  '+c('t',f'{total[0]:,} of {total[1]:,} frames')]
    else: o+=['  '+c('g','READY',1)+'   '+c('w','Waiting for the next job'),'','']
    g=lambda k,v,u,hot=999:None if not v else c('d',k+' ')+c('r' if v>=hot else 'w',f'{v:.0f}{u}')
    o+=['','  '+'    '.join(x for x in(g('CPU',n.get('ct'),' C',85),g('GPU',n.get('gt'),' C',83),c('d','Power today ')+c('w',f"{n['kwh']:.1f} units") if n.get('kwh') else None,g('Disk free',n.get('df'),' GB')) if x),'','  '+c('w','RECENT',1)]
    with LK: ev=list(EV)
    o+=[f'  {c("d",t)}  {c(k,"["+tag+"]")} {c("t" if k=="d" else "w",tx[:W-16])}' for t,k,tag,tx in reversed(ev)]+['']*(10-len(ev))
    return o+['  '+L,'  '+c('y','Keep this window open. Minimize is OK.',1),'  '+c('d','Thai details: double-click 3-start.bat to open the status window.')]
def start(root):
    """เปิดโหมดหน้าเดียวเมื่ออยู่ในจอ CMD จริง คืน True ถ้าใช้ได้"""
    global ON,ROOT
    ROOT=root
    if os.name!='nt' or os.environ.get('HUB_PLAIN') or not sys.stdout or not sys.stdout.isatty(): return False
    try:
        import ctypes;k=ctypes.windll.kernel32;h=k.GetStdHandle(-11);m=ctypes.c_uint32()
        if not k.GetConsoleMode(h,ctypes.byref(m)) or not k.SetConsoleMode(h,m.value|4): return False
        os.system('mode con: cols=74 lines=30');k.SetConsoleMode(h,m.value|4)
        try:
            for x in open(os.path.join(root,'logs','hub.txt'),encoding='utf-8',errors='replace').read().splitlines()[-60:]: event(x[:8],x[9:])
        except OSError: pass
        sys.stdout.write(E+'2J'+E+'?25l');ON=True;return True
    except Exception: return False
def draw(n,total=None):
    if not ON: return
    try: sys.stdout.write(E+'H'+''.join(x+E+'K\n' for x in page(n,total))+E+'J');sys.stdout.flush()
    except (OSError,ValueError): pass
def stop():
    global ON
    if ON: ON=False;sys.stdout.write(E+'0m'+E+'?25h\n');sys.stdout.flush()
