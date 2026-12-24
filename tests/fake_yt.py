import http.server,json,urllib.parse
S={'ch':{'id':'UCother','snippet':{'title':'JSL TV'},'contentDetails':{'relatedPlaylists':{'uploads':'UU1'}}},'v':{},'up':[],'fail':0,'th':[],'exch':[]}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def r(s,c,o,h={}):
        b=json.dumps(o).encode();s.send_response(c);[s.send_header(*x) for x in h.items()];s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def body(s): return s.rfile.read(int(s.headers.get('Content-Length',0)))
    def do_GET(s):
        u=urllib.parse.urlparse(s.path);q=dict(urllib.parse.parse_qsl(u.query))
        if u.path=='/_s': return s.r(200,S)
        assert s.headers['Authorization']=='Bearer AT'
        if u.path.endswith('/channels'): return s.r(200,{'items':[S['ch']]})
        if u.path.endswith('/playlistItems'): return s.r(200,{'items':[{'snippet':{'title':v['b']['snippet']['title'],'resourceId':{'videoId':k}}} for k,v in S['v'].items()]})
        if u.path.endswith('/videos'): v=S['v'].get(q['id']);return s.r(200,{'items':[{'status':v['b']['status'],'processingDetails':{'processingStatus':'succeeded'}}] if v else []})
    def do_PUT(s):
        b=s.body()
        if s.path=='/_s': S.update(json.loads(b));return s.r(200,{})
        k=f'vid{len(S["v"])+1}';S['v'][k]={'b':S['up'][-1],'n':len(b)};s.r(200,{'id':k})
    def do_POST(s):
        b=s.body()
        if s.path=='/token':
            q=dict(urllib.parse.parse_qsl(b.decode()));S['exch'].append(q)
            return s.r(200,{'access_token':'AT','refresh_token':'YTREFRESH','expires_in':3600,'scope':'https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly'}) if q.get('client_secret')=='S'*24 else s.r(401,{})
        if 'thumbnails' in s.path and S.get('nophone'): return s.r(403,{'error':{'errors':[{'reason':'forbidden'}]}})
        if 'thumbnails' in s.path: S['th'].append(len(b));return s.r(200,{})
        if S['fail']: return s.r(403,{'error':{'errors':[{'reason':'quotaExceeded'}]}})
        S['up'].append(json.loads(b));s.r(200,{},{'Location':'http://127.0.0.1:9912/put'})
http.server.ThreadingHTTPServer(('127.0.0.1',9912),H).serve_forever()
