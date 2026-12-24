import http.server,json,re,urllib.parse,sys
D={};L=[];TG=[];UP=[]
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def r(s,c,o):
        b=json.dumps(o).encode();s.send_response(c);s.send_header('Content-Length',str(len(b)));s.end_headers();s.wfile.write(b)
    def body(s): return s.rfile.read(int(s.headers.get('Content-Length',0)))
    def do_GET(s):
        if s.path=='/_dump': return s.r(200,{'D':D,'L':L})
        if s.path=='/_tg': return s.r(200,TG)
        assert s.headers['Authorization']=='Bearer ID';p=urllib.parse.urlparse(s.path).path.split('/items')[1]
        if not p: return s.r(200,{'documents':[{'name':'x/items/'+k,'fields':v} for k,v in D.items()]})
        k=p[1:];s.r(200,{'name':'x/items/'+k,'fields':D[k]}) if k in D else s.r(404,{})
    def do_PUT(s):
        if s.path=='/_up': UP.append({'update_id':len(UP)+1,'message':json.loads(s.body())});return s.r(200,{})
        k=s.path[1:];D[k]=json.loads(s.body());s.r(200,{})
    def do_POST(s):
        b=s.body()
        if s.path.startswith('/bot'):
            t,m=s.path[4:].split('/',1)
            if not t.startswith('123456:'): return s.r(401,{'ok':False})
            if m=='getMe': return s.r(200,{'result':{'username':'test_bot'}})
            if m=='getUpdates':
                o=json.loads(b).get('offset',0);r=[u for u in UP if u['update_id']>=o]
                if not r: import time;time.sleep(.3)
                return s.r(200,{'result':r})
            TG.append([m,json.loads(b) if m=='sendMessage' else b.decode('utf-8','replace')[:900]]);return s.r(200,{'result':{}})
        if '/token' in s.path:
            q=urllib.parse.parse_qs(b.decode());return s.r(200,{'id_token':'ID','refresh_token':'RT2','expires_in':'3600'}) if q['refresh_token'][0] in('RT1','RT2') else s.r(400,{})
        sq=json.loads(b)['structuredQuery'];sel=[f['fieldPath'] for f in sq.get('select',{}).get('fields',[])]
        if sel:
            real=s.r
            def cut(c,o):
                for x in o:
                    if 'document' in x:
                        g={}
                        for p in sel:
                            t,_,u=p.partition('.');v0=x['document']['fields'].get(t)
                            if v0 is None: continue
                            if not u: g[t]=v0
                            else:
                                q=v0.get('mapValue',{}).get('fields',{})
                                if u in q: g.setdefault(t,{'mapValue':{'fields':{}}})['mapValue']['fields'][u]=q[u]
                        x['document']={'name':x['document']['name'],'fields':g}
                real(c,o)
            s.r=cut
        w=json.loads(b)['structuredQuery']['where']['fieldFilter'];v=w['value'].get('stringValue')
        if w['field']['fieldPath']=='__name__': assert w['value']['referenceValue'].startswith('projects/');return s.r(200,[{'document':{'name':'x/items/'+k,'fields':f}} for k,f in sorted(D.items()) if k<'~'] or [{'readTime':'x'}])
        if w['field']['fieldPath'] in('kind','stage'): return s.r(200,[{'document':{'name':'x/items/'+k,'fields':f}} for k,f in list(D.items()) if f.get(w['field']['fieldPath'],{}).get('stringValue')==v] or [{'readTime':'x'}])
        if w['field']['fieldPath']=='yt.thumb': return s.r(200,[{'document':{'name':'x/items/'+k,'fields':f}} for k,f in list(D.items()) if f.get('yt',{}).get('mapValue',{}).get('fields',{}).get('thumb',{}).get('stringValue')==v] or [{'readTime':'x'}])
        s.r(200,[{'document':{'name':'x/items/'+k,'fields':f}} for k,f in D.items() if f.get('clip',{}).get('mapValue',{}).get('fields',{}).get('state',{}).get('stringValue')==v] or [{'readTime':'x'}])
    def do_DELETE(s): D.pop(urllib.parse.urlparse(s.path).path.split('/items/')[1],None);s.r(200,{})
    def do_PATCH(s):
        u=urllib.parse.urlparse(s.path);q=urllib.parse.parse_qs(u.query);k=u.path.split('/items/')[1];f=json.loads(s.body())['fields'];m=q.get('updateMask.fieldPaths');e=q.get('currentDocument.exists',[None])[0]
        if not m: L.append('NOMASK '+k)
        if e=='true' and k not in D or e=='false' and k in D: return s.r(404 if e=='true' else 409,{})
        d=D.setdefault(k,{});[d.__setitem__(x,f[x]) for x in m or []];L.append([k,json.dumps(f,ensure_ascii=False)[:160]]);s.r(200,{'name':'x/items/'+k,'fields':d})
http.server.ThreadingHTTPServer(('127.0.0.1',9911),H).serve_forever()
