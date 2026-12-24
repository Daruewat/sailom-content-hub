"""ตัวเก็บสถิติ: ทุกอย่างเป็นของจำลอง ไม่ต่อเน็ต"""
import io,json,os,sys,time,types,urllib.error
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','studio'));import stats
BAD=[];DB={};CALLS=[];NOW=time.time();iso=lambda h:time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(NOW-h*3600))
def ok(c,m): print('PASS' if c else 'FAIL',m);c or BAD.append(m)
err=lambda c:urllib.error.HTTPError('u',c,'x',{},io.BytesIO(b'{"error":{"errors":[{"reason":"quotaExceeded"}]}}'))
class U(Exception): pass
def api(m,p,b=None):
    i=p.split('/items/')[1]
    if i not in DB: raise err(404)
    return (i,DB[i])
def flat(v,deep=False):                                            # Firestore ไม่รับรายการซ้อนรายการ
    if isinstance(v,list): assert not deep,'nested array';[flat(x,True) for x in v]
    elif isinstance(v,dict): [flat(x) for x in v.values()]
def patch(i,f,exists=True): flat(f);DB.setdefault(i,{}).update(json.loads(json.dumps(f)))
S={'v':100,'search':1,'fbviews':1}
def ytapi(tok,path,**q):
    CALLS.append(path)
    if path=='channels': return {'items':[{'id':i,'statistics':{'subscriberCount':'500','viewCount':'9'}} for i in q.get('id','me').split(',')]}
    if path=='playlistItems': return {'items':[{'snippet':{'resourceId':{'videoId':x}}} for x in('a','b')]}
    if path=='search':
        if not S['search']: raise err(403)
        return {'items':[{'id':{'videoId':q['q']+str(n)},'snippet':{'title':t,'channelId':c}} for n,(t,c) in enumerate([('ตกปลาชะโดยักษ์','c1'),('English only','c2'),('คลิปเราเอง','ME')])]}
    if q['id']=='a,b': return {'items':[{'id':'a','snippet':{'title':'ก','publishedAt':iso(5)},'statistics':{'viewCount':str(S['v']),'likeCount':'3'},'contentDetails':{'duration':'PT1M35S'},'status':{'privacyStatus':'public'}},{'id':'b','snippet':{'title':'ลับ','publishedAt':iso(5)},'status':{'privacyStatus':'private'}}]}
    return {'items':[{'id':i,'snippet':{'title':'ตกปลาชะโดยักษ์','channelTitle':'ช่อง'+i,'channelId':'c1','publishedAt':iso(100)},'statistics':{'viewCount':'90000'},'contentDetails':{'duration':'PT45S'}} for i in q['id'].split(',')]}
def fbget(p,t,**q):
    if p.endswith('/videos'):
        if not S['fbviews'] and 'views' in q['fields'].split(','): raise ValueError('100 no field')
        return {'data':[{'id':'f1','title':'ก','created_time':iso(4),'length':95.2,**({'views':40} if S['fbviews'] else {}),'likes':{'summary':{'total_count':2}}},{'id':'f2','created_time':iso(1),'published':False}]}
    return {'followers_count':7}
stats.H=types.SimpleNamespace(api=api,doc=lambda d:d,patch=patch,say=lambda *a:None,CHN={'fish':'ปลากินยัง','hl':'ห้อง'},Unlinked=U,yt=types.SimpleNamespace(on=lambda:['fish'],token=lambda k:'T',api=ytapi,C={'ch':{'fish':{'cid':'ME','up':'UU'}}},why=lambda e:''),fb=types.SimpleNamespace(on=lambda:['fish','hl'],C={'fish':{'id':'1'},'hl':{'id':'2'}},call=lambda k,f:f('t'),get=fbget))
stats.tick(NOW);d=DB['stats-fish'];ok(d['kind']=='stat' and d['yt']['subs']==500 and [v['id'] for v in d['yt']['vids']]==['a'] and d['yt']['vids'][0]['dur']==95 and d['fb']['vids'][0]['v']==40 and len(d['fb']['vids'])==1,'own numbers, public clips only')
ok('yt' not in DB['stats-hl'] and DB['stats-hl']['fb']['subs']==7,'Facebook-only channel');m=DB['market-fish'];ok(m['list'] and all(x['t']=='ตกปลาชะโดยักษ์' for x in m['list']) and not any('2' in x['id'][-1] for x in m['list']) and m['list'][0]['subs']==500,'market: Thai titles, never our own clip')
n=len(CALLS);stats.tick(NOW+600);ok(len(CALLS)==n,'no extra calls between rounds');S['v']=300;stats.tick(NOW+3*3600+1);h=DB['stats-fish']['yt']['vids'][0]['h'];ok([x['v'] for x in h]==[100,300] and h[1]['a']-h[0]['a']>=2,'views tracked by age');ok(CALLS.count('search')==7,'market once a day ('+str(CALLS.count('search'))+')')
stats._n.clear();n=len(CALLS);stats.tick(NOW+3*3600+60);ok(len(CALLS)==n,'restart does not read again')
S['fbviews']=0;DB['stats-ask']={'t':(NOW+3*3600+100)*1000,'kw':{'fish':['ปลากระสูบ']}};stats._n['mfish']=0;stats.tick(NOW+3*3600+120);ok(DB['stats-fish']['fb']['noviews'] is True and DB['stats-fish']['yt']['vids'] and DB['market-fish']['kw']==['ปลากระสูบ'],'asked for now, own keywords, missing Facebook views is not zero')
S['search']=0;stats._n.clear();stats.tick(NOW+40*3600);ok('โควตา' in DB['market-fish']['err'] and DB['market-fish']['list'],'quota explained, old list kept');ok(len(DB['stats-fish']['days'])>=2,'daily totals')
stats._n.clear();stats.tick(NOW+32*86400);ok(DB['market-fish']['list']==[],'other channels data dropped after 30 days')
if BAD: print('FAILED',BAD);sys.exit(1)
print('stats OK')
