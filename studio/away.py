"""ดูแลเครื่องตอนไม่มีคนอยู่: ไม่ให้คอมหลับ เปิดโปรแกรมใหม่เมื่อค้าง เช็กว่าพร้อมเปิดเองหลังไฟดับไหม และรับคำสั่งรีสตาร์ตหรือปิดคอมจากเว็บ"""
import json,os,subprocess,sys,threading,time
H=None;STOP=threading.Event();NT=os.name=='nt';TICK=[0];LIMIT=60;CMD='pc-cmd'
def tick(): TICK[0]+=1                      # ทุกครั้งที่งานขยับ
def calm():
    """คลิกโดนหน้าต่างดำจะทำให้โปรแกรมหยุดค้าง (QuickEdit) ปิดไว้"""
    if not NT: return
    import ctypes;k=ctypes.windll.kernel32;k.GetStdHandle.restype=ctypes.c_void_p;h=ctypes.c_void_p(k.GetStdHandle(-10));m=ctypes.c_uint32()
    if k.GetConsoleMode(h,ctypes.byref(m)): k.SetConsoleMode(h,(m.value&~0x40)|0x80)
def reg(path,name=None):
    """อ่านค่าในทะเบียน Windows อย่างเดียว ไม่แก้: คืนค่า หรือ True ถ้าถามแค่ว่ามีไหม"""
    import winreg
    try:
        with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE,path,0,winreg.KEY_READ|winreg.KEY_WOW64_64KEY) as k: return winreg.QueryValueEx(k,name)[0] if name else True
    except OSError: return None
def boot(): return os.path.exists(os.path.join(os.environ.get('APPDATA',''),'Microsoft','Windows','Start Menu','Programs','Startup','SailomClip.lnk'))
def login(): return str(reg(r'SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon','AutoAdminLogon'))=='1'
def info():
    if not NT: return {}
    return {'boot':boot(),'login':login(),'upd':bool(reg(r'SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired')),'awake':True}
def children():
    try:
        import psutil
        for c in psutil.Process().children(recursive=True): c.kill()
    except Exception: pass
def awake():
    while True:
        if NT:
            import ctypes;ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)   # ห้ามหลับขณะโปรแกรมเปิด จอดับได้ตามปกติ
        if STOP.wait(60): break
    if NT: ctypes.windll.kernel32.SetThreadExecutionState(0x80000000)
def guard(step=60):
    """งานไม่ขยับเลยหนึ่งชั่วโมง = ค้าง ปิดตัวเองแล้วให้ 3-start.bat เปิดใหม่ คลิปที่ค้างทำต่อเอง"""
    n,seen=0,TICK[0]
    while not STOP.wait(step):
        n,seen=(n+1,seen) if TICK[0]==seen else (0,TICK[0])
        if n>=LIMIT: H.say('โปรแกรมค้างเกินหนึ่งชั่วโมง กำลังเปิดใหม่');H.watch.tell('โปรแกรมทำคลิปค้าง กำลังเปิดใหม่ให้เอง');children();os._exit(4)
def order(c,now=None):
    """คำสั่งจากเว็บ ใช้ครั้งเดียว และต้องสดไม่เกิน 15 นาที กันคอมที่เพิ่งเปิดไปทำคำสั่งเก่า"""
    now=now or time.time();t=(c.get('t') or 0)/1000;f=H.J('cache','cmd.txt')
    try: last=float(open(f).read())
    except (OSError,ValueError): last=0
    if c.get('do') not in('restart','off') or t<=last: return None
    open(f,'w').write(str(t));return c['do'] if abs(now-t)<900 else 'old'
def run(d): subprocess.run(['shutdown','/r' if d=='restart' else '/s','/t','30','/c','Sailom Clip'],timeout=30,check=True)
def listen():
    while not STOP.wait(60):
        try: c=H.doc(H.api('GET','/items/'+CMD))[1]
        except Exception: continue            # ยังไม่เคยสั่ง หรือเน็ตหลุด
        try:
            d=order(c)
            if not d: continue
            if d=='old': H.patch(CMD,{'ack':c['t'],'msg':'คอมปิดอยู่ตอนสั่ง เลยไม่ได้ทำ'});continue
            w='รีสตาร์ต' if d=='restart' else 'ปิด';H.patch(CMD,{'ack':c['t'],'msg':f'รับแล้ว กำลัง{w}คอม'});H.say(f'เว็บสั่ง{w}คอม');H.watch.tell(f'กำลัง{w}คอมตามที่สั่งในเว็บ');run(d)
        except Exception as e:
            H.say('ทำคำสั่งจากเว็บไม่ได้',type(e).__name__)
            try: H.patch(CMD,{'ack':c['t'],'msg':'คอมทำคำสั่งนี้ไม่สำเร็จ'})
            except Exception: pass
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;STOP.clear()
    try: calm()
    except Exception: pass
    for f in(awake,guard,listen): threading.Thread(target=f,daemon=True).start()
