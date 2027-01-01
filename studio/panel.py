"""หน้าต่างสถานะบนคอม แทนจอดำที่วางสระไทยไม่ถูก อ่านไฟล์อย่างเดียว ปิดได้ งานยังเดินต่อ (เปิดใหม่: ดับเบิลคลิก 3-start.bat)"""
import os,sys,json,re,time,socket,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));J=lambda *a:os.path.join(R,*a);NT=os.name=='nt'
BG,CARD,LINE,TX,MU,FA='#12161c','#1b212a','#2a323e','#eef2f6','#9aa7b5','#64717f'
OK,GO,WARN,BAD='#4cc38a','#5aa9f5','#f0b44c','#f2706b'
MON='ม.ค. ก.พ. มี.ค. เม.ย. พ.ค. มิ.ย. ก.ค. ส.ค. ก.ย. ต.ค. พ.ย. ธ.ค.'.split()
def load(*a,d=None):
    try: return json.load(open(J(*a),encoding='utf-8'))
    except (OSError,ValueError): return d
def day(t,now=None):
    n=time.localtime(now);k=time.localtime(t);q=lambda z:time.mktime((z.tm_year,z.tm_mon,z.tm_mday,12,0,0,0,0,-1));d=round((q(k)-q(n))/86400)
    return {0:'วันนี้',1:'พรุ่งนี้',-1:'เมื่อวาน'}.get(d) or f'{k.tm_mday} {MON[k.tm_mon-1]}'
def iso(s,now=None):
    import calendar
    try: t=calendar.timegm(time.strptime(s,'%Y-%m-%dT%H:%M:%SZ'))
    except ValueError: return s
    return day(t,now)+time.strftime(' %H:%M',time.localtime(t))
HIDE=('สำรองงานเองทุก','แจ้งเตือน Telegram','ลง YouTube อัตโนมัติ','ลง Facebook อัตโนมัติ','เก็บสถิติช่อง','ตัวช่วยวาดภาพพร้อม','เปิดค้างไว้','มีรุ่นใหม่','เชื่อมกับเว็บแล้ว','ดูแนวที่คนนิยม','แจ้งว่าขาดภาพ','วาดภาพ ','พากย์แล้ว','ตัววาด 3 มิติพร้อม')
def nice(s,now=None):
    """ข้อความในสมุดบันทึก -> (สี, หัวข้อ, รายละเอียด) หรือ None ถ้าไม่ต้องโชว์"""
    if s.startswith(HIDE): return None
    s=re.sub(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ',lambda m:iso(m[0],now),s);g=lambda p:re.match(p,s)
    m=g(r'เผยแพร่ใน (\S+) แล้ว (.+)')
    if m: return OK,f'ลง {m[1]} แล้ว',m[2]
    m=g(r'อยู่ใน (\S+) แล้ว รอเผยแพร่ (.+?)(?: ((?:วันนี้|พรุ่งนี้|เมื่อวาน|\d+ \S+) \d\d:\d\d))?$')
    if m: return GO,f'ส่งเข้า {m[1]} แล้ว'+(f' จะลง {m[3]}' if m[3] else ' รอถึงเวลาลง'),m[2]
    m=g(r'กำลังส่งขึ้น (\S+) (.+)')
    if m: return GO,f'กำลังส่งขึ้น {m[1]}',m[2]
    m=g(r'เริ่มทำ (.+)')
    if m: return GO,'เริ่มทำคลิป',m[1]
    m=g(r'เสร็จแล้ว (.+)')
    if m: return OK,'ทำคลิปเสร็จ',m[1]
    m=g(r'ส่งคลิปให้ดูในเว็บแล้ว (.+?)(?: [\d.]+ MB)?$')
    if m: return OK,'เปิดดูในเว็บได้แล้ว',m[1]
    if s.startswith('ใส่ปกใน YouTube ไม่ได้'): return WARN,'YouTube ใส่ปกไม่ได้ ใช้ภาพจากคลิปแทน','ช่องนี้ต้องยืนยันเบอร์โทรใน YouTube ก่อน'
    m=g(r'สำรองงานแล้ว \S+ (\d+) MB')
    if m: return FA,'สำรองงานแล้ว',f'{m[1]} MB'
    m=g(r'ลบถาวรจากถังขยะ (?:[^/]*/)?(.+)')
    if m: return FA,'ล้างถังขยะ',m[1]
    m=g(r'อัปเดตเว็บตามที่สั่งในแชท (.+)')
    if m: return FA,'รับงานจาก Claude',m[1]
    if s.startswith('คลิปใกล้หมด'): return GO,'คลิปใกล้หมด กำลังคิดเรื่องใหม่',''
    if s.startswith('เปิดเว็บแล้วแต่ยังไม่มี'): return WARN,'ยังคิดเรื่องใหม่ไม่ได้','ระบบจะลองใหม่เองในรอบหน้า'
    if s.startswith(('Facebook รอรอบหน้า','YouTube รอรอบหน้า')): return WARN,s.split()[0]+' ยังไม่ตอบ','ระบบจะลองใหม่เอง'
    bad='ไม่สำเร็จ' in s or 'สะดุด' in s
    return (BAD if bad else WARN if 'ไม่ได้' in s or 'ยังไม่' in s else MU),s[:160],''
def rows(text,mt,n=60,now=None):
    """บรรทัดล่าสุดขึ้นก่อน พร้อมวันที่ (ในไฟล์มีแต่เวลา เลยนับวันย้อนจากบรรทัดสุดท้าย)"""
    L=[(x[:8],x[9:].strip()) for x in text.splitlines() if re.match(r'\d\d:\d\d:\d\d ',x)];o=[];d=mt;pv=None;sent=set()
    for h,s in reversed(L):
        if pv and h>pv: d-=86400
        pv=h;m=re.match(r'(?:อยู่ใน|เผยแพร่ใน) (\S+) แล้ว (?:รอเผยแพร่ )?(.+)',s)
        if m: sent.add((m[1],m[2][:24]))
        m=re.match(r'กำลังส่งขึ้น (\S+) (.+)',s)
        if m and (m[1],m[2][:24]) in sent: continue          # ส่งสำเร็จแล้ว ไม่ต้องโชว์ขั้นกลางซ้ำ
        q=nice(s,now)
        if q: o.append((day(d,now),h[:5],*q))
        if len(o)>=n: break
    return o
def plan(w,now=None):
    """(จำนวนรออนุมัติ, คลิปที่จะลงถัดไป)"""
    now=now or time.time();a=0;nx=None
    for x in ((w or {}).get('items') or {}).values():
        if not isinstance(x,dict) or x.get('kind') or x.get('arc'): continue
        if x.get('stage')=='review' and (x.get('clip') or {}).get('state')=='done': a+=1
        if x.get('stage')=='sched':
            try: t=time.mktime(time.strptime(x['at'][:16],'%Y-%m-%dT%H:%M'))
            except (KeyError,ValueError,TypeError): continue
            if t>now and (not nx or t<nx[0]): nx=(t,x.get('title') or '')
    return a,nx
def fonts():
    if NT:
        import ctypes
        for f in('Kanit-Regular.ttf','Kanit-Bold.ttf','Kanit-Black.ttf'): ctypes.windll.gdi32.AddFontResourceExW(J('studio','fonts',f),0x10,0)
def main():
    lock=socket.socket()
    try: lock.bind(('127.0.0.1',47631))
    except OSError: return
    if NT:
        import ctypes
        try: ctypes.windll.shcore.SetProcessDpiAwareness(1)
        except Exception: pass
    fonts();import tkinter as tk;from tkinter import font as tf
    W=tk.Tk();W.title('Sailom Clip');W.configure(bg=BG);k=W.winfo_fpixels('1i')/96 if NT else 1;z=lambda n:int(n*k);W.geometry(f'{z(560)}x{z(760)}');W.minsize(z(420),z(480))
    fam=set(tf.families(W));hd='Kanit' if 'Kanit' in fam else 'Leelawadee UI';bd=next((f for f in('Leelawadee UI','Tahoma','Kanit','Noto Sans Thai') if f in fam),'TkDefaultFont')
    F=lambda s,b=0,f=None:(f or bd,-z(s),'bold' if b else 'normal')
    L=lambda p,t='',s=14,c=TX,b=0,f=None,**q:tk.Label(p,text=t,font=F(s,b,f),fg=c,bg=p['bg'],anchor='w',justify='left',**q)
    top=tk.Frame(W,bg=BG);top.pack(fill='x',padx=z(20),pady=(z(16),z(10)));dot=tk.Canvas(top,width=z(14),height=z(14),bg=BG,highlightthickness=0);dot.pack(side='left',padx=(0,z(9)));od=dot.create_oval(z(2),z(2),z(13),z(13),fill=OK,outline='')
    state=L(top,'',20,TX,1,hd);state.pack(side='left');clk=L(top,'',15,MU);clk.pack(side='right')
    card=tk.Frame(W,bg=CARD,highlightbackground=LINE,highlightthickness=1);card.pack(fill='x',padx=z(20));inn=tk.Frame(card,bg=CARD);inn.pack(fill='x',padx=z(16),pady=z(14))
    ttl=L(inn,'',17,TX,1,hd);ttl.pack(fill='x');det=L(inn,'',14,MU);det.pack(fill='x',pady=(z(2),0));bar=tk.Canvas(inn,height=z(10),bg=CARD,highlightthickness=0)
    g3=L(inn,'',14,MU);inf=tk.Frame(W,bg=BG);inf.pack(fill='x',padx=z(20),pady=(z(14),0));R_=[]
    for a in('รออนุมัติ','คลิปถัดไป','เครื่อง'):
        f=tk.Frame(inf,bg=BG);f.pack(fill='x',pady=z(2));L(f,a,14,MU,width=9).pack(side='left',anchor='n');v=L(f,'',14,TX);v.pack(side='left',fill='x',expand=True);R_.append(v)
    L(W,'ที่ผ่านมา',16,TX,1,hd).pack(fill='x',padx=z(20),pady=(z(16),z(6)))
    L(W,'ปิดหน้าต่างนี้ได้ งานยังเดินต่อ เปิดใหม่ด้วย 3-start.bat',12,FA).pack(side='bottom',fill='x',padx=z(20),pady=(z(4),z(10)))
    box=tk.Frame(W,bg=BG);box.pack(fill='both',expand=True,padx=z(20))
    T=tk.Text(box,bg=BG,fg=TX,bd=0,highlightthickness=0,wrap='word',font=F(14),cursor='arrow',spacing1=z(5),spacing3=z(2),tabs=(z(54),z(72)));T.pack(fill='both',expand=True)
    for c in(OK,GO,WARN,BAD,MU,FA): T.tag_config(c,foreground=c)
    T.tag_config('day',font=F(13,1,hd),foreground=MU,spacing1=z(12));T.tag_config('h',font=F(14,1),foreground=TX);T.tag_config('q',font=F(14),foreground=FA);T.tag_config('row',lmargin2=z(72));T.tag_config('s',font=F(14),foreground=MU,lmargin1=z(72),lmargin2=z(72),spacing1=0);T.config(state='disabled')
    me=os.path.getmtime(__file__);old=[None]
    def fit(e=None):
        w=W.winfo_width()-z(80);ttl.config(wraplength=w);det.config(wraplength=w);g3.config(wraplength=w);R_[1].config(wraplength=w-z(70))
    W.bind('<Configure>',fit)
    def tick():
        try: draw()
        except Exception as e: open(J('logs','panel.txt'),'w',encoding='utf-8').write(repr(e))
        W.after(2000,tick)
    def draw():
        if os.path.getmtime(__file__)!=me:                     # Claude ส่งหน้าตาใหม่มา
            lock.close();subprocess.Popen([sys.executable,__file__],cwd=R);W.destroy();return
        now=time.time();open(J('cache','panel.txt'),'w').write(str(int(now)));clk.config(text=time.strftime('%H:%M'));n=load('cache','now.json',d={});ok=now-n.get('at',0)<90;wk=ok and n.get('state')=='work';g=load('gpu3d','status.json',d={})
        try: gl=g.get('state') in('render','wait') and now-os.path.getmtime(J('gpu3d','status.json'))<900
        except OSError: gl=False
        c,s=(BAD,'โปรแกรมหยุดอยู่') if not ok else (GO,'กำลังทำคลิป') if wk else (GO,'กำลังเรนเดอร์ 3 มิติ') if gl else (OK,'ว่าง รองานใหม่');dot.itemconfig(od,fill=c);state.config(text=s)
        ttl.config(text=n.get('msg') or '' if wk else 'ไม่มีงานค้าง' if ok and not gl else 'การ์ตูน 3 มิติ' if ok else 'ดับเบิลคลิก 3-start.bat เพื่อเปิดใหม่');p=n.get('pct') if wk else None;d=n.get('detail') or '' if wk else ''
        N=sum(len(x.get('only') or []) or x.get('n',0) for x in (load('gpu3d','job.json',d={}).get('scenes') or []) if isinstance(x,dict)) if gl else 0
        if gl and not wk and N: p=min(100,100*g.get('frames',0)/N);d=f"วาดแล้ว {g.get('frames',0):,} จาก {N:,} ภาพ"
        det.config(text=(d+(f'   {p:.0f}%' if p else '')) or ('ระบบจะเริ่มเองเมื่อมีงานเข้ามา' if ok and not wk and not gl else ''))
        if p is None: bar.pack_forget()
        else:
            if not bar.winfo_ismapped(): bar.pack(fill='x',pady=(z(10),z(2)),after=det);W.update_idletasks()
            w,h=bar.winfo_width(),z(10);bar.delete('all');pill=lambda x,c:bar.create_line(h/2,h/2,max(h/2+1,x-h/2),h/2,width=h-1,capstyle='round',fill=c);pill(w,LINE);pill(w*max(.02,p/100),GO)
        a,nx=plan(load('cache','web-state.json'));R_[0].config(text=f'{a} คลิป' if a else 'ไม่มี',fg=WARN if a else TX);R_[1].config(text=f"{day(nx[0])} {time.strftime('%H:%M',time.localtime(nx[0]))}  {nx[1]}" if nx else 'ยังไม่มีคลิปที่ตั้งเวลาไว้')
        R_[2].config(text='   '.join(x for x in(f"ซีพียู {n['ct']:.0f}°" if n.get('ct') else '',f"การ์ดจอ {n['gt']:.0f}°" if n.get('gt') else '',f"ไฟวันนี้ {n['kwh']:.1f} หน่วย" if n.get('kwh') else '',f"ดิสก์เหลือ {n['df']:.0f} GB" if n.get('df') else '') if x) or 'กำลังอ่านค่า',fg=BAD if max(n.get('ct') or 0,n.get('gt') or 0)>=85 else TX)
        f=J('logs','hub.txt');mt=os.path.getmtime(f)
        if old[0]!=(mt,time.strftime('%F')):
            old[0]=(mt,time.strftime('%F'));y=T.yview()[0];T.config(state='normal');T.delete('1.0','end');pv=None
            for dd,h,c,a_,b_ in rows(open(f,encoding='utf-8',errors='replace').read(),mt):
                if dd!=pv: T.insert('end',dd+'\n','day');pv=dd
                T.insert('end',h+'\t',('q','row'));T.insert('end','●\t',(c,'row'));T.insert('end',a_+'\n',('h','row'))
                if b_: T.insert('end',b_+'\n','s')
            T.config(state='disabled');T.yview_moveto(y if y>.02 else 0)
    if os.environ.get('PANEL_SHOT'): W.after(int(os.environ['PANEL_SHOT']),W.destroy)
    fit();tick();W.mainloop()
if __name__=='__main__': main()
