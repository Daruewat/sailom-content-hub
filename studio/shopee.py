"""ดึงข้อมูลสินค้าจากลิงก์ผ่าน Shopee Affiliate Open API ของบัญชีนายหน้าเอง (ช่องทางที่ Shopee เปิดให้ ไม่แกะหน้าเว็บ)
ได้ชื่อ ราคา รูปหลัก และทำลิงก์นายหน้าให้ App ID กับ Secret เข้ารหัสไว้ในคอมเครื่องนี้"""
import hashlib,html,io,json,os,re,secrets,time,urllib.error,urllib.parse,urllib.request
API=os.environ.get('SHOPEE_API','https://open-api.affiliate.shopee.co.th/graphql');C={};H=None
OKH=re.compile(r'(^|\.)(shopee\.co\.th|shp\.ee|susercontent\.com)$');ID=re.compile(r'(?:-i\.|/product/|/opaanlp/|/universal-link/product/)(\d+)[./](\d+)')
F_=lambda:H.J('cache','shopee.bin')
def load():
    try: C.update(json.loads(H.dpapi(open(F_(),'rb').read(),False).decode()))
    except (OSError,ValueError): pass
def store():
    with open(F_(),'wb') as f: f.write(H.dpapi(json.dumps(C).encode(),True))
    if not H.NT: os.chmod(F_(),0o600)
def on(): return bool(C.get('id') and C.get('sec'))
def gql(q,cred=None):
    c=cred or C;b=json.dumps({'query':q},ensure_ascii=False).encode();t=str(int(time.time()));s=hashlib.sha256(c['id'].encode()+t.encode()+b+c['sec'].encode()).hexdigest()
    r=urllib.request.Request(API,b,{'Content-Type':'application/json','Authorization':f'SHA256 Credential={c["id"]}, Timestamp={t}, Signature={s}'})
    try: j=json.load(urllib.request.urlopen(r,timeout=30))
    except urllib.error.HTTPError as e: raise ValueError(f'Shopee ตอบ {e.code}')
    if j.get('errors'):
        e=j['errors'][0];k=(e.get('extensions') or {}).get('code');raise ValueError({10020:'App ID หรือ Secret ไม่ถูกต้อง',10030:'ขอถี่เกินไป รอสักครู่',10033:'บัญชีนายหน้าถูกระงับ',10035:'บัญชีนี้ยังไม่ได้รับสิทธิ์ Open API ต้องขอเปิดกับ Shopee ก่อน'}.get(k) or f'Shopee: {str(e.get("message",""))[:100]}')
    return j['data']
class _Stop(urllib.request.HTTPRedirectHandler):
    def redirect_request(s,q,fp,code,msg,hd,u):
        h=urllib.parse.urlparse(u)
        if h.scheme!='https' or not OKH.search(h.hostname or ''): raise ValueError('ลิงก์นี้ไม่ได้ไปที่ Shopee')
        if ID.search(urllib.parse.unquote(u)): raise _Got(u)          # รู้เลขสินค้าแล้ว ไม่ต้องเปิดหน้าสินค้า
        return super().redirect_request(q,fp,code,msg,hd,u)
class _Got(Exception): pass
def ids(u):
    p=urllib.parse.urlparse(u)
    if p.scheme!='https' or not OKH.search(p.hostname or ''): raise ValueError('ใช้ได้เฉพาะลิงก์ Shopee')
    m=ID.search(urllib.parse.unquote(u))
    if not m:
        try: urllib.request.build_opener(_Stop).open(urllib.request.Request(u,method='HEAD'),timeout=20)
        except _Got as g: m=ID.search(urllib.parse.unquote(str(g)))
        except urllib.error.HTTPError as e: raise ValueError(f'เปิดลิงก์สั้นไม่ได้ ({e.code}) ลองก๊อปลิงก์จากหน้าสินค้าโดยตรง')
    if not m: raise ValueError('หาเลขสินค้าในลิงก์ไม่เจอ ลองก๊อปลิงก์จากหน้าสินค้าโดยตรง')
    return m[1],m[2]
def photo(u):
    """โหลดรูปหลัก ตรวจว่าเป็นรูปจริง คืนเป็น jpg"""
    from PIL import Image
    p=urllib.parse.urlparse(u)
    if p.scheme!='https' or not OKH.search(p.hostname or ''): raise ValueError('ที่อยู่รูปไม่ใช่ของ Shopee')
    b=urllib.request.urlopen(u,timeout=30).read(9_000_000);im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((1600,1600));o=io.BytesIO();im.save(o,'JPEG',quality=90);return o.getvalue()
def look(link):
    a,b=ids(link);n=gql(f'{{productOfferV2(shopId:{a},itemId:{b},limit:1){{nodes{{productName priceMin priceMax imageUrl offerLink ratingStar shopName commissionRate}}}}}}')['productOfferV2']['nodes']
    if not n: raise ValueError('สินค้านี้ไม่อยู่ในโปรแกรมนายหน้า หรือถูกปิดการขาย')
    n=n[0];lo,hi=(float(n.get(k) or 0) for k in('priceMin','priceMax'));f=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
    return {'title':str(n['productName'])[:120],'price':f(lo) if lo and (not hi or abs(hi-lo)<.01) else '','range':f'{f(lo)}-{f(hi)}' if lo and hi and hi-lo>=.01 else '','link':n.get('offerLink') or link,'shop':str(n.get('shopName') or '')[:80],'rate':str(n.get('commissionRate') or ''),'img':n.get('imageUrl') or ''}
def find(kw,seen=()):
    """ค้นสินค้านายหน้าตามคำ เลือกตัวที่คนซื้อเยอะ คะแนนดี ราคาตัดสินใจง่าย และยังไม่เคยทำ"""
    k=json.dumps(re.sub(r'[\r\n"\\]+',' ',str(kw))[:60],ensure_ascii=False);L=[]
    for n in gql(f'{{productOfferV2(keyword:{k},sortType:2,page:1,limit:30){{nodes{{itemId shopId productName priceMin priceMax sales ratingStar commissionRate productLink}}}}}}')['productOfferV2']['nodes']:
        v=lambda a:float(n.get(a) or 0);i=f'{n.get("shopId")}.{n.get("itemId")}'
        if i in seen or not re.fullmatch(r'\d+\.\d+',i) or v('sales')<100 or v('ratingStar')<4.6 or not 39<=v('priceMin')<=700 or v('commissionRate')<.02: continue
        L.append((v('sales')**.35*(v('ratingStar')-4)*(min(v('commissionRate'),.2)+.05),i,n))
    if not L: return None
    _,i,n=max(L,key=lambda x:x[0]);a,b=i.split('.');return {'id':i,'title':str(n['productName'])[:120],'link':f'https://shopee.co.th/product/{a}/{b}','sold':int(float(n.get('sales') or 0)),'star':f'{float(n["ratingStar"]):.1f}'}
def page(msg='',nonce=''):
    from yt import BT,IN
    m=f'<p style="color:#ffc21a">{html.escape(msg)}</p>' if msg else '';n=f'<input type=hidden name=nonce value="{nonce}">';F='<form method=post action=/shopee style="margin:12px 0">'
    return f'<h1>เชื่อม Shopee นายหน้า</h1>{m}<p>{"เชื่อมแล้ว วางลิงก์สินค้าในเว็บได้เลย" if on() else "ยังไม่เชื่อม"}</p><ol><li>เปิด <a href="https://affiliate.shopee.co.th/open_api" target=_blank rel=noopener>affiliate.shopee.co.th/open_api</a> แล้วล็อกอิน</li><li>ก๊อป App ID กับ Secret มาวางที่นี่</li></ol><p>เก็บแบบเข้ารหัสในคอมเครื่องนี้เท่านั้น อย่าส่งให้ใครหรือวางในแชท</p>{F}{n}<input name=id placeholder="App ID" {IN}><input type=password name=sec placeholder="Secret" {IN}><button {BT}>เชื่อม</button></form>'+(f'{F}{n}<button name=off value=1 {BT}>เลิกเชื่อม</button></form>' if on() else '')
def post(q):
    g=lambda k:q.get(k,[''])[0].strip()
    if g('off'): C.clear();store();return 'เลิกเชื่อมแล้ว'
    i,s=g('id'),g('sec')
    if not re.fullmatch(r'\d{5,20}',i) or not re.fullmatch(r'[A-Za-z0-9]{16,64}',s): return 'ค่าที่วางไม่ถูกแบบ ก๊อปมาใหม่ให้ครบทั้ง 2 ช่อง'
    try: gql('{productOfferV2(limit:1){nodes{productName}}}',{'id':i,'sec':s})
    except (ValueError,OSError,KeyError,TypeError) as e: return 'เชื่อมไม่ได้ '+(str(e) if isinstance(e,ValueError) else 'เน็ตมีปัญหา ลองใหม่')
    C.update(id=i,sec=s);store();H.say('เชื่อม Shopee นายหน้าแล้ว');return 'เชื่อมแล้ว'
def stop(): pass
def start(hub):
    global H
    H=hub;load()
    if on(): H.say('ดึงข้อมูลสินค้าจากลิงก์ Shopee ได้')
