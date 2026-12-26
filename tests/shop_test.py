"""ดึงสินค้าจากลิงก์และรับรูปจากเว็บ: ฐานข้อมูลกับ Shopee เป็นของจำลอง"""
import base64,hashlib,http.server,io,json,os,shutil,subprocess,sys,tempfile,threading,time,urllib.request as U
HERE=os.path.dirname(os.path.abspath(__file__));T=os.path.join(tempfile.mkdtemp(),'pc');os.makedirs(T+'/studio');os.makedirs(T+'/cache');os.makedirs(T+'/logs')
for n in('hub','shopee','yt'): shutil.copy(f'{HERE}/../studio/{n}.py',T+'/studio')
os.environ.update(HUB_DB='http://127.0.0.1:9911',SHOPEE_API='http://127.0.0.1:9914/graphql',HUB_WAIT='0.2');sys.path.insert(0,T+'/studio')
from PIL import Image
import hub,shopee
f=subprocess.Popen([sys.executable,HERE+'/fake_db.py']);time.sleep(1);BAD=[];hub.token=lambda:'ID'
def ok(c,m): print('PASS' if c else 'FAIL',m,flush=True);c or BAD.append(m)
def put(k,o): U.urlopen(U.Request('http://127.0.0.1:9911/'+k,json.dumps({a:hub.enc(b) for a,b in o.items()}).encode(),method='PUT'))
def dump(): return {k:{a:hub.dec(b) for a,b in v.items()} for k,v in json.load(U.urlopen('http://127.0.0.1:9911/_dump'))['D'].items()}
def jpg(c,z=(800,600)): o=io.BytesIO();Image.new('RGB',z,c).save(o,'JPEG');return o.getvalue()
SEC='A'*32;SEEN=[];MODE={}
class S(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_POST(s):
        b=s.rfile.read(int(s.headers['Content-Length']));h=s.headers['Authorization'];t=h.split('Timestamp=')[1].split(',')[0];g=h.split('Signature=')[1];q=json.loads(b)['query'];SEEN.append(q)
        o={'errors':[{'message':'x','extensions':{'code':10020}}]} if g!=hashlib.sha256(b'12345678'+t.encode()+b+SEC.encode()).hexdigest() else {'errors':[{'message':'x','extensions':{'code':10035}}]} if MODE.get('deny') else {'data':{'productOfferV2':{'nodes':[] if 'itemId:404' in q else [{'productName':'ชั้นวาง 3 ชั้น','priceMin':'199.00','priceMax':'199.00' if 'itemId:22' in q else '299','imageUrl':'https://cf.shopee.co.th/file/x','offerLink':'https://s.shopee.co.th/abc','ratingStar':'4.9','shopName':'ร้าน','commissionRate':'0.05'}]}}}
        b=json.dumps(o).encode();s.send_response(200);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
threading.Thread(target=http.server.ThreadingHTTPServer(('127.0.0.1',9914),S).serve_forever,daemon=True).start()
shopee.start(hub);hub.shopee=shopee;F=lambda **k:shopee.post({a:[b] for a,b in k.items()})
ok(not shopee.on() and 'ไม่ถูกแบบ' in F(id='x',sec='y'),'bad shape explained');ok('ไม่ถูกต้อง' in F(id='12345678',sec='B'*32) and not shopee.on(),'wrong secret explained, not kept')
MODE['deny']=1;ok('สิทธิ์ Open API' in F(id='12345678',sec=SEC),'account without API access explained');MODE.clear();ok(F(id='12345678',sec=SEC)=='เชื่อมแล้ว' and SEC not in shopee.page('',''),'linked, secret never shown')
ok(shopee.ids('https://shopee.co.th/%E0%B8%8A%E0%B8%B1%E0%B9%89%E0%B8%99-i.11.22?sp=1')==('11','22') and shopee.ids('https://shopee.co.th/product/11/22')==('11','22'),'product numbers from links')
for u in('https://evil.com/x-i.1.2','http://shopee.co.th/x-i.1.2','https://shopee.co.th.evil.com/a-i.1.2','file:///etc/passwd'):
    try: shopee.ids(u);ok(False,'refused '+u)
    except ValueError: ok(True,'refused '+u)
try: shopee.photo('https://127.0.0.1/x');ok(False,'photo host')
except ValueError: ok(True,'photo only from Shopee')
shopee.photo=lambda u:jpg('red')
put('p1',{'kind':'product','ch':'hl','title':'รอข้อมูลจากลิงก์','link':'https://shopee.co.th/x-i.11.22','pull':True});put('p2',{'kind':'product','ch':'hl','title':'รอ','link':'https://shopee.co.th/x-i.11.33','pull':True});put('p3',{'kind':'product','ch':'hl','title':'รอ','link':'https://shopee.co.th/x-i.11.404','pull':True})
hub.products(True);d=dump();ok(d['p1']['title']=='ชั้นวาง 3 ชั้น' and d['p1']['price']=='199' and d['p1']['link']=='https://s.shopee.co.th/abc' and d['p1']['pull'] is False and d['p1']['got']==1 and Image.open(io.BytesIO(base64.b64decode(d['p1']['see']))).width==640,'link becomes name, price, picture and affiliate link')
ok(d['p2']['price']=='' and d['p2']['range']=='199-299','price range is not one price');ok(d['p3']['pull'] is False and 'โปรแกรมนายหน้า' in d['p3']['err'] and not hub.shelf('p3'),'missing product explained, no folder')
ok(os.path.exists(T+'/สินค้า/ชั้นวาง 3 ชั้น/p1.jpg'),'picture saved');hub.products(True);ok(dump()['p1']['foot']==1,'counted')
put('p4',{'kind':'product','ch':'hl','title':'กล่อง','pics':3});b=lambda c:base64.b64encode(jpg(c)).decode();put('img-p4-1',{'kind':'cfg','pic':b('red')});put('img-p4-2',{'kind':'cfg','pic':b('blue')})
hub.products(True);d=dump();ok(not d['p4'].get('got') and 'img-p4-1' in d and hub._live,'waits until every picture arrived');put('img-p4-3',{'kind':'cfg','pic':b('green')});hub.products(True);d=dump()
ok(d['p4']['got']==3 and not [k for k in d if k.startswith('img-')] and sorted(os.listdir(T+'/สินค้า/กล่อง'))==['.item','p1.jpg','p2.jpg','p3.jpg'],'pictures saved on the PC and removed from the web')
ok(hub.footage({'foot':'p4','pics':True}) is None and os.environ['FOOT_DIR'].endswith('กล่อง'),'clip finds its pictures');ok('ยังมาไม่ถึง' in hub.footage({'foot':'p9','pics':True}),'clear message when missing')
# หาสินค้าเอง
N=lambda i,**k:{'itemId':i,'shopId':7,'productName':f'ชั้น {i}','priceMin':'199','priceMax':'199','sales':500,'ratingStar':'4.8','commissionRate':'0.08','productLink':'x',**k}
Q=[];g0=shopee.gql;shopee.gql=lambda q,cred=None:(Q.append(q),{'productOfferV2':{'nodes':[N(1,sales=5),N(2,ratingStar='3.9'),N(3,priceMin='2500'),N(4),N(5,sales=9000)]}})[1]
x=shopee.find('ชั้น" }evil{');ok(x['id']=='7.5' and shopee.ids(x['link'])==('7','5') and 'keyword:"ชั้น  }evil{"' in Q[0],'best seller chosen, keyword stays a string');ok(shopee.find('ก',{'7.5'})['id']=='7.4' and shopee.find('ก',{'7.5','7.4'}) is None,'never the same product twice, weak ones refused')
import types;TL=[];hub.watch=types.SimpleNamespace(tell=lambda t,*a:TL.append(t));os.environ['HUB_NO_BROWSER']='1';rl=time.localtime;hub.time=types.SimpleNamespace(**{k:getattr(time,k) for k in dir(time) if not k.startswith('__')});hub.time.localtime=lambda *a:time.struct_time((2026,12,25,10,0,0,4,359,0)) if not a or a[0] is None else rl(*a)
put('auto-cfg',{'kind':'cfg','hl':True});put('plan-hl',{'kind':'stat','topics':[{'t':'กล่องใต้เตียง'},{'t':'ตะขอแขวน'}]});J=hub.J('cache','hunt.json');hub.hunt({});ok(not os.path.exists(J),'off by default');hub.hunt({'hl':True});P=[v for k,v in dump().items() if v.get('auto')];ok(len(P)==1 and P[0]['pull'] and P[0]['want']==1 and P[0]['who']=='june' and 'เลือกสินค้า' in TL[-1],'picks one product into the clip line');hub.hunt({'hl':True});ok(len([v for v in dump().values() if v.get('auto')])==1,'once a day')
os.remove(J);[U.urlopen(U.Request('http://127.0.0.1:9911/'+k,b'null',method='PUT')) for k in ()];put([k for k,v in dump().items() if v.get('auto')][0],{'kind':'cfg'});on0=shopee.on;shopee.on=lambda:False;hub.hunt({'hl':True});ok('shopee.co.th/search?keyword=' in TL[-1] and 'กล่องใต้เตียง' in TL[-1] and not [v for v in dump().values() if v.get('auto')],'without API: idea sent, nothing scraped');shopee.on=on0;shopee.gql=g0
n0=len(TL);put('shop-cands',{'kind':'cfg','list':[{'t':'พรมแมว','p':'159','c':15.0,'s':1000,'l':'https://s.shopee.co.th/cat','f':9},{'t':'ตะกร้ารั้ว','p':'169','c':14.0,'s':7000,'l':'https://s.shopee.co.th/fence','f':2},{'t':'ลิงก์ปลอม','p':'9','c':90.0,'l':'https://evil.com/s','f':10},{'t':'ชั้นรองเท้า','p':'92','c':22.0,'s':2000,'l':'https://s.shopee.co.th/shoe','f':7}]})
hub.time=types.SimpleNamespace(**{k:getattr(time,k) for k in dir(time) if not k.startswith('__')});hub.time.localtime=lambda *a:time.struct_time((2026,12,25,10,0,0,4,359,0)) if not a or a[0] is None else rl(*a)
for _ in range(3): os.path.exists(J) and os.remove(J);shopee.on=lambda:False;hub.hunt({'hl':True})
shopee.on=on0;hub.time=time;ok('s.shopee.co.th/cat' in TL[n0] and 's.shopee.co.th/shoe' in TL[n0+1] and 'keyword=' in TL[n0+2],'prepared products offered best first, once each, unfit and foreign links never');os.remove(J)
ML=[];put('want-scenes',{'kind':'cfg','list':[{'t':'เรือพาย','ch':'fish','id':'c1','n':1,'s':[2,5]},{'t':'ศาลา','ch':'fish','id':'c1','n':1}]});put('c1',{'ch':'fish','title':'ปลาช่อนหน้าแล้ง'});W=hub.watch;os.environ['HUB_LACK']='0'
hub.watch=types.SimpleNamespace(C={},send=lambda t:ML.append(t) or True);hub.lack();ok(not ML,'no Telegram yet: nothing marked as told');hub.watch.C.update(chat=1,mute=time.time()+99);hub.lack();ok(not ML,'silent while muted');hub.watch.C['mute']=0
hub.watch.send=lambda t:False;hub.lack();ok(not os.path.exists(hub.J('cache','lack.json')),'failed message is tried again');hub.watch.send=lambda t:ML.append(t) or True;hub.lack();hub.lack();ok(len(ML)==1 and 'ปลาช่อนหน้าแล้ง' in ML[0] and 'เรือพาย (ฉาก 2, 5)' in ML[0] and 'ศาลา' in ML[0] and 'วาดภาพที่ค้าง' in ML[0],'missing pictures told once, in one message')
hub.watch=W
D=lambda n:time.strftime('%Y-%m-%dT18:30',rl(time.time()+n*86400));hub.time=time;C={'state':'done'};ok(hub.cover([{'ch':'fish','stage':'sched','at':D(1),'clip':C},{'ch':'fish','stage':'review','clip':C},{'ch':'fish','stage':'review','clip':C,'proj':{'join':['a']}},{'ch':'fish','stage':'posted','at':D(-1),'clip':C}],'fish')==2,'days covered')
f.kill()
if BAD: print('FAILED',BAD);sys.exit(1)
print('shop OK')
