# หาจุดบนหน้า 468+10 จุดทุกเฟรมของเทค ด้วย MediaPipe ในเบราว์เซอร์
import asyncio,base64,json,sys,subprocess,glob,os,http.server,threading,functools
os.makedirs('/tmp/fm/package/f',exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/py/t.mp4','-q:v','2','/tmp/fm/package/f/%04d.jpg'],check=True)
n=len(glob.glob('/tmp/fm/package/f/*.jpg'))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8931),functools.partial(H,directory='/tmp/fm/package'));threading.Thread(target=srv.serve_forever,daemon=True).start()
open('/tmp/fm/package/i.html','w').write('<script src="face_mesh.js"></script><canvas id=c></canvas>')
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page();g.on('console',lambda m:print('C',m.text[:150]) if 'rror' in m.text else None);g.goto('http://127.0.0.1:8931/i.html')
    g.evaluate('''async()=>{window.R=null;const f=new FaceMesh({locateFile:x=>x});f.setOptions({maxNumFaces:1,refineLandmarks:true,minDetectionConfidence:.5,minTrackingConfidence:.5});f.onResults(r=>{window.R=r.multiFaceLandmarks&&r.multiFaceLandmarks[0]});await f.initialize();window.F=f;window.go=async u=>{const i=new Image();i.src=u;await i.decode();window.R=null;await F.send({image:i});return R?R.map(p=>[p.x,p.y,p.z]):null}}''')
    out=[g.evaluate('u=>go(u)',f'f/{i:04d}.jpg') for i in range(1,n+1)];b.close()
json.dump(out,open('/tmp/fm/lm.json','w'));print(n,sum(o is not None for o in out),len(out[200]) if out[200] else 0)
