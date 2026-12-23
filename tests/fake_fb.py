import http.server,json,re,urllib.parse
S={'v':{},'sched':[],'bad':0,'perm':1,'n':0,'body':''}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def r(s,c,o): b=json.dumps(o).encode();s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def do_PUT(s): S.update(json.loads(s.rfile.read(int(s.headers['Content-Length']))));s.r(200,{})
    def do_GET(s):
        u=urllib.parse.urlparse(s.path);q=dict(urllib.parse.parse_qsl(u.query));p=u.path
        if p=='/_s': return s.r(200,S)
        if p=='/oauth/access_token': return s.r(200,{'access_token':'LONG'}) if q['client_secret']=='a'*32 else s.r(400,{'error':{'code':1,'message':'bad secret'}})
        if p=='/me/permissions': return s.r(200,{'data':[{'permission':x,'status':'granted'} for x in ('pages_show_list','pages_read_engagement','pages_manage_posts')[:3 if S['perm'] else 2]]})
        if p=='/me/accounts': return s.r(200,{'data':[{'id':'1','name':'เจ๋งเจอผี','access_token':'PAGE1','tasks':['CREATE_CONTENT']},{'id':'9','name':'ร้านอื่น','access_token':'PX','tasks':['CREATE_CONTENT']}]})
        if S['bad'] or q['access_token']!='PAGE1': return s.r(400,{'error':{'code':190,'message':'expired'}})
        if p=='/1/scheduled_posts': return s.r(200,{'data':S['sched']})
        if p=='/1/videos': return s.r(200,{'data':[]})
        v=S['v'].get(p[1:]);s.r(200,v) if v else s.r(200,{'id':p[1:]})
    def do_POST(s):
        b=s.rfile.read(int(s.headers['Content-Length']));assert s.path=='/1/videos' and s.headers['Authorization']=='Bearer PAGE1'
        S['n']+=1;S['body']=re.sub(rb'[^\x20-\x7e]+',b'.',b).decode();k=f'fb{S["n"]}';S['v'][k]={'id':k,'published':False,'scheduled_publish_time':int(re.search(rb'scheduled_publish_time"[^\d]*?utf-8\r\n\r\n(\d+)',b)[1])};s.r(200,{'id':k})
http.server.ThreadingHTTPServer(('127.0.0.1',9913),H).serve_forever()
