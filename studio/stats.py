"""เก็บตัวเลขของช่องเราและดูว่าคนไทยกำลังดูคลิปแนวเดียวกันแบบไหน ส่งขึ้นเว็บให้วิเคราะห์
ใช้สิทธิ์อ่านที่เชื่อมไว้แล้วกับ YouTube และ Facebook เท่านั้น ข้อมูลของคลิปช่องอื่นเก็บเฉพาะรอบล่าสุด เกิน 30 วันลบทิ้ง"""
import os,re,threading,time,calendar,urllib.error
STEP=float(os.environ.get('STATS_STEP',120));EVERY=3*3600;STOP=threading.Event();H=None;ASK='stats-ask';_n={};_seen=0
KW={'lr':['การ์ตูนลึกลับ','เรื่องลึกลับ การ์ตูน','เรื่องหลอน หักมุม','นิทานสยองขวัญ'],'pj':['การ์ตูนตลก','การ์ตูนแอนิเมชั่นตลก','คลิปตลกในหมู่บ้าน','ร้านของชำ ตลก'],'tuppa':['เรื่องเล่าผี','การ์ตูนผี','เรื่องหลอน','ผีไทย'],'fish':['ตกปลาชะโด','ตกปลา เหยื่อปลอม','ตกปลา หมายธรรมชาติ','เทคนิคตกปลา'],'hl':['จัดห้องเล็ก','ของใช้ในห้อง Shopee','จัดระเบียบห้อง']}
when=lambda s:calendar.timegm(time.strptime(s[:19],'%Y-%m-%dT%H:%M:%S'))
num=lambda v:int(v) if str(v or '').isdigit() else 0
def secs(d): m=re.fullmatch(r'P(?:(\d+)D)?T?(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?',d or '');return sum(int(x or 0)*k for x,k in zip(m.groups(),(86400,3600,60,1))) if m else 0
def one(i):
    try: return H.doc(H.api('GET','/items/'+i))[1]
    except urllib.error.HTTPError as e:
        if e.code==404: return None
        raise
def youtube(k):
    y=H.yt;tok=y.token(k);c=(y.api(tok,'channels',part='statistics',mine='true').get('items') or [{}])[0].get('statistics',{})
    try: L=[x['snippet']['resourceId']['videoId'] for x in y.api(tok,'playlistItems',part='snippet',playlistId=y.C['ch'][k]['up'],maxResults=50).get('items',[])]
    except urllib.error.HTTPError as e:
        if e.code!=404: raise
        L=[]
    v=y.api(tok,'videos',part='snippet,statistics,contentDetails,status',id=','.join(L)).get('items',[]) if L else []
    return {'subs':num(c.get('subscriberCount')),'views':num(c.get('viewCount')),'vids':[{'id':x['id'],'t':x['snippet']['title'][:100],'at':when(x['snippet']['publishedAt']),'dur':secs(x.get('contentDetails',{}).get('duration')),'v':num(x.get('statistics',{}).get('viewCount')),'l':num(x.get('statistics',{}).get('likeCount')),'c':num(x.get('statistics',{}).get('commentCount'))} for x in v if x.get('status',{}).get('privacyStatus')=='public']}
def facebook(k):
    b=H.fb;P=b.C[k]['id'];p=b.call(k,lambda t:b.get(P,t,fields='followers_count,fan_count'));F='id,title,description,created_time,length,published,likes.summary(true).limit(0),comments.summary(true).limit(0)';ok=True
    try: L=b.call(k,lambda t:b.get(f'{P}/videos',t,fields=F+',views',limit=50)).get('data',[])
    except ValueError: ok=False;L=b.call(k,lambda t:b.get(f'{P}/videos',t,fields=F,limit=50)).get('data',[])      # เพจนี้ยังไม่เปิดให้อ่านยอดดู
    s=lambda x,a:num(((x.get(a) or {}).get('summary') or {}).get('total_count'))
    return {'subs':num(p.get('followers_count') or p.get('fan_count')),'noviews':not ok or bool(L) and not any('views' in x for x in L),'vids':[{'id':x['id'],'t':str(x.get('title') or x.get('description') or '')[:100],'at':when(x['created_time']),'dur':int(float(x.get('length') or 0)),'v':num(x.get('views')),'l':s(x,'likes'),'c':s(x,'comments')} for x in L if x.get('published') is not False]}
def track(old,vids,now):
    """ยอดดูตามอายุคลิป เทียบกันแฟร์แม้ลงคนละวัน เก็บเป็น [ชั่วโมงหลังลง, ยอดดู]"""
    o={v['id']:v.get('h') or [] for v in old or []}
    for v in vids:
        a=round((now-v['at'])/3600,1);h=[p for p in o.get(v['id'],[]) if isinstance(p,(list,tuple,dict))];h=[[p['a'],p['v']] if isinstance(p,dict) else list(p) for p in h]
        if a>=0 and a<=24*15 and (not h or a-h[-1][0]>=(2 if a<30 else 11 if a<96 else 23)): h.append([a,v['v']])
        v['h']=[{'a':p[0],'v':p[1]} for p in h[-40:]]             # ฐานข้อมูลไม่รับรายการซ้อนรายการ
def collect(k,now):
    old=one('stats-'+k) or {};d={'kind':'stat','ch':k,'t':int(now*1000),'err':''};day=time.strftime('%Y-%m-%d',time.localtime(now))
    for n,on,f in(('yt',H.yt.on() or [],youtube),('fb',H.fb.on() or [],facebook)):
        if k not in on: continue
        try: x=f(k);track((old.get(n) or {}).get('vids'),x['vids'],now);d[n]=x
        except (urllib.error.HTTPError,ValueError,KeyError) as e: d['err']+=f'{n} {getattr(e,"code",type(e).__name__)} ';H.say('อ่านตัวเลขไม่ได้',H.CHN[k],n,getattr(e,'code',type(e).__name__))
        if n not in d and old.get(n): d[n]=old[n]
    if 'yt' not in d and 'fb' not in d: return False
    g=lambda n,a:(d.get(n) or {}).get(a);tot=lambda n:sum(v['v'] for v in (d.get(n) or {}).get('vids',[]))
    d['days']=[x for x in old.get('days') or [] if x.get('d')!=day][-89:]+[{'d':day,'ys':g('yt','subs') or 0,'yv':g('yt','views') or 0,'fs':g('fb','subs') or 0,'fv':tot('fb')}]
    H.patch('stats-'+k,d,exists=None);return True
def market(k,now,words):
    """คลิปที่คนดูเยอะใน 30 วันที่ผ่านมาของแนวเดียวกัน เฉพาะคลิปสั้นไม่เกิน 4 นาทีแบบเดียวกับเรา พร้อมขนาดช่อง ดูว่าช่องเล็กทำยอดได้ไหม"""
    y=H.yt;own=y.on() or []
    if not own: return False
    tok=y.token(own[0]);me={c.get('cid') for c in y.C.get('ch',{}).values()};F={}
    for w in words[:5]:
        r=y.api(tok,'search',part='snippet',type='video',videoDuration='short',order='viewCount',q=w,maxResults=25,regionCode='TH',relevanceLanguage='th',safeSearch='moderate',publishedAfter=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(now-30*86400)))
        for x in r.get('items',[]):
            i=x['id'].get('videoId')
            if i and re.search('[ก-๙]',x['snippet']['title']) and x['snippet']['channelId'] not in me: F.setdefault(i,w)
    V=[]
    for a in range(0,len(F),50): V+=y.api(tok,'videos',part='snippet,statistics,contentDetails',id=','.join(list(F)[a:a+50])).get('items',[])
    C={}
    ids=sorted({x['snippet']['channelId'] for x in V})
    for a in range(0,len(ids),50):
        for c in y.api(tok,'channels',part='statistics',id=','.join(ids[a:a+50])).get('items',[]): C[c['id']]=num(c['statistics'].get('subscriberCount'))
    L=[{'id':x['id'],'t':x['snippet']['title'][:110],'by':x['snippet']['channelTitle'][:50],'at':when(x['snippet']['publishedAt']),'dur':secs(x['contentDetails'].get('duration')),'v':num(x.get('statistics',{}).get('viewCount')),'subs':C.get(x['snippet']['channelId'],0),'kw':F[x['id']]} for x in V]
    n={};out=[]
    for x in sorted(L,key=lambda x:-x['v']):                      # ช่องเดียวไม่เกิน 3 คลิป จะได้เห็นหลายแบบ
        n[x['by']]=n.get(x['by'],0)+1
        if n[x['by']]<=3: out.append(x)
    H.patch('market-'+k,{'kind':'stat','ch':k,'t':int(now*1000),'list':out[:40],'kw':words[:5],'v':2,'err':''},exists=None);H.say('ดูแนวที่คนนิยมแล้ว',H.CHN[k],len(out[:40]));return True
def tick(now=None):
    global _seen
    now=now or time.time();chs=sorted({*(H.yt.on() or []),*(H.fb.on() or [])})
    if not chs: return
    a=one(ASK) or {};force=(a.get('t') or 0)>_seen and now*1000-(a.get('t') or 0)<6e5;_seen=max(_seen,a.get('t') or 0);w=a.get('kw') or {}
    for k in chs:
        if force or now-_n.get(k,0)>=EVERY:
            d=None if force else one('stats-'+k)
            if d and now-(d.get('t') or 0)/1000<EVERY: _n[k]=(d.get('t') or 0)/1000                       # เพิ่งเปิดโปรแกรมใหม่ ไม่ต้องอ่านซ้ำ
            else: _n[k]=now;collect(k,now)
        m='m'+k
        if k in KW and now-_n.get(m,0)>=(3600 if force else 6*3600):
            d=one('market-'+k);age=now-((d or {}).get('t') or 0)/1000;L=[str(x)[:60] for x in w.get(k) or [] if str(x).strip()] or KW[k];_n[m]=now
            if age>30*86400 and d and d.get('list'): H.patch('market-'+k,{'list':[]})
            if age>=20*3600 or d and (d.get('kw')!=L[:5] or d.get('v')!=2):
                try: market(k,now,L)
                except urllib.error.HTTPError as e: H.say('ค้นคลิปยอดนิยมไม่ได้',e.code,H.yt.why(e));H.patch('market-'+k,{'kind':'stat','ch':k,'err':'โควตาค้นหาวันนี้หมด' if e.code==403 else f'YouTube ตอบ {e.code}'},exists=None)
def loop():
    while not STOP.wait(STEP):
        try: tick()
        except (OSError,ValueError,H.Unlinked) as e: H.say('ตัวเก็บสถิติรอรอบหน้า',type(e).__name__,getattr(e,'code',''))
        except Exception as e: H.say('ตัวเก็บสถิติสะดุด ทำต่อ',type(e).__name__,e)
def stop(): STOP.set()
def start(hub):
    global H
    H=hub;threading.Thread(target=loop,daemon=True).start();H.say('เก็บสถิติช่องและดูแนวที่คนนิยมทุกวัน')
