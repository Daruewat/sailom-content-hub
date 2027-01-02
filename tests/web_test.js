const {JSDOM}=require('/tmp/node_modules/jsdom');const fs=require('fs');
const src=fs.readFileSync('/home/claude/sailom-content-hub/index.html','utf8');
let pass=0,fail=0;const ok=(c,m)=>{if(c){pass++;console.log('  ok  '+m)}else{fail++;console.log('  FAIL '+m)}};
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
const MOCK=`
window.__store={};window.__subs=[];window.__authcb=null;window.__user=null;window.__errs=[];
window.addEventListener('error',e=>window.__errs.push(String(e.message)));
function __notify(){const docs=Object.keys(window.__store).filter(id=>id<'~').map(id=>({id,data:()=>JSON.parse(JSON.stringify(window.__store[id]))}));window.__subs.forEach(f=>f({docs}))}
window.__notify=__notify;
function initializeApp(){return {}}function getFirestore(){return {}}function getAuth(){return {}}
function collection(fs,p){return {p}}function doc(fs,p){return {p}}
function setDoc(r,d){window.__store[r.p.split('/')[1]]=JSON.parse(JSON.stringify(d));setTimeout(__notify,0);return Promise.resolve()}
function deleteField(){return {__del:1}}function updateDoc(r,d){const k=r.p.split('/')[1],o=window.__store[k];if(window.__failw)return Promise.reject({code:'permission-denied'});if(!o)return Promise.reject({code:'not-found'});window.__upd=Object.keys(d);Object.keys(d).forEach(x=>{if(d[x]===undefined)throw new Error('undefined '+x);if(d[x]&&d[x].__del)delete o[x];else o[x]=JSON.parse(JSON.stringify(d[x]))});setTimeout(__notify,0);return Promise.resolve()}
function deleteDoc(r){delete window.__store[r.p.split('/')[1]];setTimeout(__notify,0);return Promise.resolve()}
function query(c){return c}function where(f,o,v){if(v!=='~')throw 1;return 1}function documentId(){return '__name__'}function getDoc(r){const v=window.__store[r.p.split('/')[1]];window.__got=(window.__got||0)+1;return Promise.resolve({exists:()=>!!v,data:()=>({b:{toUint8Array:()=>new Uint8Array(v.b)}})})}
function onSnapshot(c,ok){window.__subs.push(ok);setTimeout(__notify,0);return function(){window.__subs=window.__subs.filter(x=>x!==ok)}}
class GoogleAuthProvider{}function signInWithPopup(){return Promise.resolve()}function signOut(){window.__user=null;window.__authcb&&window.__authcb(null);return Promise.resolve()}
function onAuthStateChanged(a,cb){window.__authcb=cb;setTimeout(()=>cb(window.__user),0);return function(){}}
window.__fetches=[];
window.fetch=function(url,opt){window.__fetches.push(String(url));
 const j=v=>Promise.resolve({ok:true,status:200,json:()=>Promise.resolve(v)});
 if(/\\/models\\?/.test(url))return j({models:[{name:'models/gemini-3.8-flash',supportedGenerationMethods:['generateContent']},{name:'models/gemini-3.6-flash',supportedGenerationMethods:['generateContent']},{name:'models/imagen-4',supportedGenerationMethods:['predict']}]});
 if(/api\\.github\\.com/.test(url)){window.__ghcalls=window.__ghcalls||[];window.__ghcalls.push((opt&&opt.method||'GET')+' '+url);
  if(opt&&opt.method==='PUT'){window.__puts=window.__puts||[];window.__puts.push({url:String(url),body:JSON.parse(opt.body)});return j({commit:{sha:'abc123'}})}
  if(/ref=renders/.test(url)){const f=url.match(/contents\\/([^?]+)/)[1],b=(window.__renders||{})[f];if(!b)return Promise.resolve({ok:false,status:404,json:()=>Promise.resolve({})});return Promise.resolve({ok:true,status:200,json:()=>Promise.resolve(b),arrayBuffer:()=>Promise.resolve(b)})}
  if(/\\/contents\\//.test(url))return Promise.resolve({ok:false,status:404,json:()=>Promise.resolve({})});
  if(/actions\\/runs/.test(url))return j({workflow_runs:window.__run?[window.__run]:[]});
  if(window.__ghbad)return Promise.resolve({ok:false,status:401,json:()=>Promise.resolve({})});
  return j({full_name:'x'})}
 const body=JSON.parse(opt.body);const p=body.contents[0].parts[0].text;let out;window.__prompts=window.__prompts||[];window.__prompts.push(p);
 window.__parts=body.contents[0].parts.length;
 if(/คุณเป็นนักวาดฉากการ์ตูน/.test(p)){window.__draws=(window.__draws||0)+1;return j({candidates:[{content:{parts:[{text:JSON.stringify(window.__art||{back:"<rect width='1920' height='1920' fill='#123'/><a>x()</a><path d='M0 0' style='a' onclick='b' fill='url(http://e.vil)'/>",items:[{svg:"<circle id='z' cx='900' cy='900' r='50' fill='url(#z)'/>",px:900,py:99999,move:'fly'}],cast:[{who:'hero',x:700,y:700,k:9,face:'shock'},{who:'nobody'}]})}]}}]})}
 if(/ตรวจแบบเข้มงวดเหมือนคนดู/.test(p)){const s=(window.__scores||[9]).shift();return j({candidates:[{content:{parts:[{text:JSON.stringify({shows:true,score:s==null?9:s,fix:['ใหญ่ขึ้น']})}]}}]})}
 if(/ที่ปรึกษาการเติบโตของช่อง/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify(window.__plan||{dir:'เน้นปลาล่าเหยื่อ',why:'คนดูเยอะ',do:['เปิดด้วยน้ำแตก','ข'],stop:['ค'],topics:[1,2,3,4].map(i=>({t:'หัวข้อ '+i+' ตอนที่ '+i,why:'w'})).concat([{t:'หมายรົก',why:'w'},{t:'ก',why:'ได้ 4 แสนวิว'}])})}]}}]});
 if(/แจ้งแก้คลิปที่ทำเสร็จ/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify(window.__fix||{ok:false,why:'เป็นลายเส้น'})}]}}]});
 if(/คุณเขียนบทคลิปการ์ตูน/.test(p)){window.__w=(window.__w||0)+1;return j({candidates:[{content:{parts:[{text:window.__w===1?'{"lines":["สั้นไป"]}':JSON.stringify({cont:true,title:'ตอนใหม่อัตโนมัติ',lines:Array.from({length:12},(_,i)=>'บทเดิม '+i+' '+'ก'.repeat(50)+(/คลังข้อมูลที่ตรวจ/.test(p)&&!window.__nosrc?['',' [c1]',' [c2]',' [c3]',' [zz]',' [l1]',' [x1]'][i]||'':'')),cap:'แคป #ผี'})}]}}]})}
 if(/คุณเป็นบรรณาธิการ/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify({lines:Array.from({length:12},(_,i)=>(i+1)+'. บทแก้ '+i+' '+'ก'.repeat(50)+(/คลังข้อมูลที่ตรวจ/.test(p)?['',' [c1]',' [c2]',' [c3]',' [zz]',' [l1]',' [x1]'][i]||'':'')),check:['เช็กข้อนี้']})}]}}]});
 if(/บทแก้/.test(p))return window.__badspec?j({candidates:[{content:{parts:[{text:'[]'}]}}]}):j({candidates:[{content:{parts:[{text:JSON.stringify(Array.from({length:12},(_,i)=>i===1?{shot:'call',say:{who:'boy',text:'บทแก้ 1'},cover:['รับสาย','ทำไม!']}:{shot:i%2?'cabin':'pov'}))}]}}]});
 if(/เกี่ยวกับสินค้าชิ้นเดียวกัน/.test(p)){window.__reads=(window.__reads||0)+1;return j({candidates:[{content:{parts:[{text:JSON.stringify({name:'ชั้นวาง 3 ชั้น',price:'฿199',facts:['กว้าง 40 ซม.','เหล็ก'],fit:window.__fit||'yes',fitwhy:'ต้องมีรั้ว',check:'เว้นที่ 40 ซม.',pics:[{n:1,kind:'product',see:'ชั้นวาง',at:[.4,.6]},{n:2,kind:'page',see:'แคปหน้าจอ'},{n:3,kind:'use',see:'ในห้อง',at:[9,9]}]})}]}}]})}
 if(/นักวางกลยุทธ์คลิป/.test(p)){window.__briefs=(window.__briefs||0)+1;return j({candidates:[{content:{parts:[{text:JSON.stringify({buyer:'คนอยู่หอ',pain:'ของกอง',doubt:'กลัววางไม่ได้',reason:'ได้ที่เพิ่ม',proof:[{img:1,shows:'วางได้'}],formats:[{i:3,score:9,why:'มีจุดให้ชี้'},{i:0,score:7},{i:99,score:10}],hooks:[{t:'ข้างเตียงคุณว่างอยู่ไหม',img:1,score:9}]})}]}}]})}
 if(/คนไถฟีด Shopee Video ที่ใจร้อน/.test(p)){window.__judge=(window.__judge||0)+1;const c=JSON.parse(p.match(/บทร่าง:\\n(.*)\\n/)[1]);if(!window.__say&&!window.__dup)c.clips.forEach(x=>{x.scenes[1].line='ตัวนี้กว้าง 40 ซม. ลงมุมห้องพอดี'});return j({candidates:[{content:{parts:[{text:JSON.stringify(c)}]}}]})}
 if(/ผมยังไม่ได้ซื้อหรือใช้ของชิ้นนี้/.test(p)){const n=(p.match(/^คลิป \\d+:/gm)||[]).length,L=window.__say||'ห้องแคบวางของไม่พอใช่ไหมครับ';return j({candidates:[{content:{parts:[{text:JSON.stringify({clips:Array.from({length:n},(_,i)=>({title:window.__dup?'รีวิวชั้นวาง':['รีวิวชั้นวาง','โต๊ะพับติดผนัง','ราวไม่เจาะ'][((window.__pc=(window.__pc||0)+1)-1)%3],cover:['ห้องแคบ','ก็วางได้'],cap:'แคป #ห้องเล็ก',scenes:[{line:window.__dup||window.__say?L:['ก้าวลงจากเตียงก็เหยียบของแล้ว','หาที่ชาร์จไม่เจออีกแล้วบนโต๊ะนี้','เปิดตู้ทีไรเสื้อผ้าหล่นใส่ทุกที'][(window.__pc||1)%3],lay:'hero',cuts:[{img:1,spot:1}],big:['ห้องแคบ','ก็วางได้'],key:'ห้อง'},{line:'ตัวนี้กว้าง 40 ซม. วางมุมห้องได้',lay:'zoom',img:1},{line:'ดูในห้องจริงแล้วเป็นแบบนี้ครับ',lay:'pair',img:2,img2:2},{line:'สเปกที่ร้านบอกไว้มีตามนี้',lay:'list',img:1,list:['กว้าง 40 ซม.','เหล็ก']},{line:'ก่อนซื้ออย่าลืมวัดพื้นที่ก่อนนะครับ',lay:'fly',img:77},{line:'สนใจกดดูรายละเอียดได้เลยครับ',lay:'hero',img:1}]}))})}]}}]})}
 if(/อ่านภาพหน้าจอ/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify({name:'กล่องลิ้นชัก',price:'฿89',facts:['พลาสติก PP']})}]}}]});
 if(/ช่อง "ห้องเล็กเป๊ะ" \\(ของจัดห้องเล็ก\\)/.test(p)){const n=(p.match(/^คลิป \\d+ แนว/gm)||[]).length;return j({candidates:[{content:{parts:[{text:JSON.stringify({tips:{before:'ทิปก่อน'},clips:Array.from({length:n},(_,i)=>({title:'คลิป '+(n===1?'ใหม่':'ที่'),lines:[(n===1?'บทใหม่ ':'เปิด ')+'เอ'+'กขคงจ'[i],'สอง','ราคา 199 บาท',i===3?'รับได้ 77 กิโล':'สี่','ห้า'],card:'ป้าย',cover:['ก','ข'],cap:'แคป #ห้องเล็ก'}))})}]}}]})}
 if(/f_cut=/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify([{shot:'f_cut',act:'fry',cover:['ห้ามตี','ฝูงนี้!']},{shot:'drive',face:'bad'}])}]}}]});
 if(/\"layout\"/.test(p)||/layout/.test(p)&&/bg/.test(p))return j({candidates:[{content:{parts:[{text:JSON.stringify([{bg:'forest_road',layout:'car',left:null,right:{kind:'lady',face:'ghost'}},{bg:'nope',layout:'two',left:{kind:'hero',face:'shock'},right:{kind:'BAD',face:'x'}}])}]}}]});
 if(body.generationConfig&&/ตอบเป็น JSON array|Reply as a JSON array/.test(p)&&!/narration/.test(p))out=JSON.stringify([{title:'ทางลัดหลังมหาวิทยาลัย',note:'เรื่องย่อ...'},{title:'ไฟดับคืนวันพุธ',note:'x'}]);
 else if(/narration/.test(p))out=JSON.stringify([{narration:'ฉากแรก',image:'2D cartoon, hallway',sec:20},{narration:'ฉากสอง',image:'2D cartoon, door',sec:30}]);
 else out='ผลลัพธ์จำลอง ['+p.slice(0,20)+']';
 return j({candidates:[{content:{parts:[{text:out}]}}]})};
`;
function load(){let h=src.replace('Date.now()-actT<900','Date.now()-actT<(window.__gap||0)').replace('setInterval(autoJoin,5000);','window.autoJoin=autoJoin;window.fem=fem;window.setDraw=function(v){AIDRAW=v};window.candFile=candFile;window.cutT=cutT;window.nextGhost=nextGhost;window.autoNeed=autoNeed;window.fishSpec=fishSpec;window.rule=rule;window.sceneBase=sceneBase;window.artClean=artClean;window.artOk=artOk;window.drawFor=drawFor;window.drawWant=drawWant;window.specPrompt=specPrompt;window.buildProject=buildProject;window.cover=cover;window.masc=masc;window.picItem=picItem;window.picPrompt=picPrompt;window.setCh=setCh;window.closeModal=closeModal;window.fishSpec=fishSpec;window.kbLoose=kbLoose;window.autoEp=autoEp;window.arcOf=arcOf;window.epPrompt=epPrompt;window.rule=rule;window.aiCap=aiCap;window.fishSpec=fishSpec;window.specPrompt=specPrompt;window.wantAdd=wantAdd;window.needOf=needOf;window.openModal=openModal;window.applyFix=applyFix;shrink=function(f){return Promise.resolve("AAAA"+f.name.length)};window.picItem=picItem;window.USED=USED;window.noEp=noEp;window.nextTitle=nextTitle;window.buildProject=buildProject;').replace('var artPicF=artPic;','var artPicF=function(){return Promise.resolve({big:"AA",small:"data:image/jpeg;base64,AA"})};').replace('var REFW=4000;','var REFW=30;window.__refill=refill;').replace(/import \{[^}]*\} from "[^"]*";\n/g,'').replace('<script type="module">','<script>'+MOCK+'</script><script>');
 const dom=new JSDOM(h,{runScripts:'dangerously',url:'https://daruewat.github.io/sailom-content-hub/',pretendToBeVisual:true,beforeParse(w){w.confirm=()=>w.__conf!==false;w.alert=()=>{};Object.defineProperty(w,'crypto',{value:require('crypto').webcrypto,configurable:true});w.TextEncoder=TextEncoder;w.TextDecoder=TextDecoder;w.Uint8Array=Uint8Array;w.Response=class{constructor(x){this.x=x}arrayBuffer(){const b=this.x.__buf;return Promise.resolve(b.buffer.slice(b.byteOffset,b.byteOffset+b.length))}text(){return Promise.resolve(this.x.__buf.toString('utf8'))}};w.matchMedia=()=>({matches:false,addListener(){},addEventListener(){}});w.confirm=()=>true;w.URL.revokeObjectURL=()=>{};w.URL.createObjectURL=b=>{w.__blob=b;return 'blob:x'};w.HTMLAnchorElement.prototype.click=function(){w.__dl=this.download};}});return dom}
const $=(d,id)=>d.window.document.getElementById(id);
const click=(d,id)=>$(d,id).click();
const fire=(d,id,v)=>{const e=$(d,id);e.value=v;e.dispatchEvent(new d.window.Event('input',{bubbles:true}));e.dispatchEvent(new d.window.Event('change',{bubbles:true}))};
(async()=>{
 console.log('1 logged out');
 let d=load();await sleep(150);
 ok($(d,'gate').classList.contains('on')&&d.window.document.body.classList.contains('locked'),'gate shown, app locked');
 console.log('2 login + empty');
 d.window.__user={email:'a@b.c'};d.window.__authcb(d.window.__user);await sleep(150);
 ok(!$(d,'gate').classList.contains('on')&&!d.window.document.body.classList.contains('locked'),'gate hidden after login');
 ok(!$(d,'hintBar').hidden&&/ยังไม่มีงาน/.test($(d,'hintTx').textContent),'empty hint shown');
 ok($(d,'gen').hidden===false,'ideas panel visible');
 console.log('3 add item via modal');
 click(d,'addBtn');ok($(d,'ov').classList.contains('on'),'modal opens');
 fire(d,'fCh','tuppa');fire(d,'fTitle','เรื่องทดสอบ 1');fire(d,'fNote','โน้ตทดสอบ');
 $(d,'form').dispatchEvent(new d.window.Event('submit',{bubbles:true,cancelable:true}));await sleep(100);
 const ids=Object.keys(d.window.__store);ok(ids.length===1&&d.window.__store[ids[0]].title==='เรื่องทดสอบ 1','saved to store');
 ok([...d.window.document.querySelectorAll('.stg b')].map(x=>x.textContent).join()==='0,0,1,0','draft count=1 (review,sched,draft,posted)');
 ok(d.window.document.querySelectorAll('#board .card').length===1,'card listed in draft stage (auto-selected)');
 console.log('4 stage moves');
 const id=ids[0];
 d.window.document.querySelector('#board .card .btn').click();await sleep(80);
 ok(d.window.__store[id].stage==='review','draft -> review');
 ok(!$(d,'toast').hidden&&/รออนุมัติ/.test($(d,'toastTx').textContent),'toast shown after move');
 click(d,'toastUndo');await sleep(80);ok(d.window.__store[id].stage==='draft','undo restores stage');
 d.window.document.querySelector('#board .card .btn').click();await sleep(80);
 d.window.document.querySelectorAll('.stg')[0].click();
 d.window.document.querySelector('#board .card .btn').click();await sleep(80);
 ok(d.window.__store[id].stage==='sched','review -> sched');
 console.log('5 edit + delete');
 d.window.document.querySelector('[data-x]');
 const stgBtns=d.window.document.querySelectorAll('.stg');stgBtns[1].click();
 d.window.document.querySelector('#board .card').click();ok($(d,'ov').classList.contains('on')&&$(d,'fTitle').value==='เรื่องทดสอบ 1','card click opens edit modal');
 fire(d,'fTitle','แก้ชื่อแล้ว');$(d,'form').dispatchEvent(new d.window.Event('submit',{bubbles:true,cancelable:true}));await sleep(80);
 ok(d.window.__store[id].title==='แก้ชื่อแล้ว','edit saved');

 console.log('5b ready guard + calendar + auto slots');
 {const S=d.window.__store;const base={ch:'tuppa',plat:'YouTube Shorts',note:'แคปชั่น',link:'',scenes:[],style:'',created:Date.now()};
  S.g1=Object.assign({},base,{title:'ยังไม่ทำคลิป',stage:'sched',ready:false,at:''});
  S.g2=Object.assign({},base,{title:'เก่าไม่มีฟิลด์',stage:'sched',at:'',created:Date.now()+1});
  S.g3=Object.assign({},base,{title:'ร่างใหม่',stage:'draft',ready:false,at:''});
  d.window.__notify();await sleep(60);
  d.window.document.querySelectorAll('.stg')[1].click();
  const cards=[...d.window.document.querySelectorAll('#board .card')];
  const c1=cards.find(c=>/ยังไม่ทำคลิป/.test(c.querySelector('h4').textContent));
  c1.querySelector('.btn').click();await sleep(60);
  ok(S.g1.stage==='sched'&&/ยังไม่ได้ทำคลิป/.test($(d,'toastTx').textContent)&&$(d,'ov').classList.contains('on'),'sched->posted blocked when clip not made, modal opens');
  fire(d,'fStage','posted');$(d,'fStage').value='posted';$(d,'fReady').checked=false;
  $(d,'form').dispatchEvent(new d.window.Event('submit',{bubbles:true,cancelable:true}));await sleep(60);
  ok(S.g1.stage==='sched'&&/ทำคลิปเสร็จแล้ว/.test($(d,'toastTx').textContent),'modal save blocked: posted without clip');
  $(d,'fReady').checked=true;$(d,'form').dispatchEvent(new d.window.Event('submit',{bubbles:true,cancelable:true}));await sleep(60);
  ok(S.g1.stage==='posted'&&S.g1.ready===true,'allowed after ticking clip made');
  const c2=[...d.window.document.querySelectorAll('#board .card')].find(c=>/เก่าไม่มีฟิลด์/.test(c.querySelector('h4').textContent));
  ok(!!c2&&!/ยังไม่ได้ทำคลิป/.test(c2.textContent),'legacy item (no ready field) treated as ready');
  d.window.document.querySelectorAll('.stg')[2].click();
  const c3=[...d.window.document.querySelectorAll('#board .card')].find(c=>/ร่างใหม่/.test(c.querySelector('h4').textContent));
  ok(!!c3&&/ยังไม่ได้ทำคลิป/.test(c3.textContent),'draft shows not-made tag');
  c3.querySelector('.btn').click();await sleep(60);ok(S.g3.stage==='review'&&S.g3.ready===true,'draft->review marks clip made');
  d.window.document.querySelectorAll('.stg')[1].click();await sleep(30);
  ok(!$(d,'hintBtn2').hidden,'plan buttons shown in sched stage');
  click(d,'hintBtn2');await sleep(80);
  ok(/^\d{4}-\d\d-\d\dT20:30$/.test(S.g2.at||''),'auto slot assigned (tuppa 20:30): '+S.g2.at);
  click(d,'hintBtn');await sleep(60);
  const ib=await new Promise(r=>{const fr=new d.window.FileReader();fr.onload=()=>r(Buffer.from(fr.result).toString('utf8'));fr.readAsArrayBuffer(d.window.__blob)});
  ok(/BEGIN:VCALENDAR/.test(ib)&&/BEGIN:VALARM/.test(ib)&&/DTSTART;TZID=Asia\/Bangkok:\d{8}T203000/.test(ib)&&/SUMMARY:/.test(ib),'ics has event + alarm + Bangkok time');
  delete S.g1;delete S.g2;delete S.g3;d.window.__notify();await sleep(60);
  d.window.document.querySelectorAll('.stg')[1].click();
 }

 console.log('5c plan tab + checklist + stats');
 {const S=d.window.__store;const pad=n=>(n<10?'0':'')+n;const iso=ms=>{const x=new Date(ms);return x.getFullYear()+'-'+pad(x.getMonth()+1)+'-'+pad(x.getDate())+'T'+pad(x.getHours())+':'+pad(x.getMinutes())};
  const H=3600000,now=Date.now();const base={ch:'tuppa',plat:'YouTube Shorts',note:'',link:'',scenes:[],style:'',created:now};
  S.p1=Object.assign({},base,{title:'ลงแล้วเมื่อวาน',stage:'posted',ready:true,at:iso(now-26*H)});
  S.p2=Object.assign({},base,{title:'พลาดเมื่อวาน',stage:'sched',ready:true,ch:'fish',at:iso(now-5*H)});
  S.p3=Object.assign({},base,{title:'พรุ่งนี้',stage:'sched',ready:true,at:iso(now+24*H)});
  S.p4=Object.assign({},base,{title:'ยังไม่ทำคลิป',stage:'draft',ready:false,at:iso(now+30*H)});
  S.p5=Object.assign({},base,{title:'เกินช่วงแสดง',stage:'sched',ready:true,at:iso(now+40*24*H)});
  Object.keys(S).forEach(k=>{if(!/^p\d$/.test(k)&&S[k].at)S[k].at=''});
  d.window.__notify();await sleep(80);click(d,'tabPlan');
  ok(!$(d,'panePlan').hidden,'plan tab opens');
  const nums=[...d.window.document.querySelectorAll('#pStats .pst b')].map(x=>x.textContent).join();
  ok(nums==='1,1,2,50%','stats done,missed,upcoming,rate = '+nums);
  ok(d.window.document.querySelectorAll('#pList .prw').length===4,'4 rows in window (out-of-range hidden)');
  ok(/เลยเวลาแล้ว/.test($(d,'pList').textContent),'late row flagged');
  ok(d.window.document.querySelectorAll('#panePlan .pchs').length===1,'single channel-stats line');
  const rows=[...d.window.document.querySelectorAll('#pList .prw')];const late=rows.find(r=>/พลาดเมื่อวาน/.test(r.textContent));
  late.querySelector('input').click();await sleep(80);
  ok(S.p2.stage==='posted'&&!!S.p2.postedAt,'tick marks posted + postedAt');
  ok([...d.window.document.querySelectorAll('#pStats .pst b')].map(x=>x.textContent).join()==='2,0,2,100%','stats update after tick');
  const nr=[...d.window.document.querySelectorAll('#pList .prw')].find(r=>/ยังไม่ทำคลิป/.test(r.querySelector('.pt').textContent));
  nr.querySelector('input').click();await sleep(80);
  ok(S.p4.stage==='draft'&&$(d,'ov').classList.contains('on'),'tick blocked when clip not made, modal opens');
  click(d,'cancelBtn');

  d.window.document.querySelector('#pList .prw.done input').click();await sleep(80);
  ok(['p1','p2'].some(k=>S[k].stage==='sched'),'untick returns to sched');
  ['p1','p2','p3','p4','p5'].forEach(k=>delete S[k]);d.window.__notify();await sleep(60);click(d,'tabQueue');d.window.document.querySelectorAll('.stg')[1].click();
 }
 console.log('6 table + csv');
 click(d,'tabPlan');ok(!$(d,'paneTable').hidden,'table tab opens');
 ok(d.window.document.querySelectorAll('#tBody tr').length===1,'1 table row');
 fire(d,'tQ','ไม่มีทางเจอ');ok(d.window.document.querySelectorAll('#tBody tr').length===0,'search filters');fire(d,'tQ','');
 click(d,'tCsv');const buf=await new Promise(r=>{const fr=new d.window.FileReader();fr.onload=()=>r(Buffer.from(fr.result));fr.readAsArrayBuffer(d.window.__blob)});
 ok(buf.slice(0,3).equals(Buffer.from([0xEF,0xBB,0xBF]))&&/แก้ชื่อแล้ว/.test(buf.toString('utf8')),'csv has data + UTF-8 BOM');
 console.log('7 shop');
 click(d,'tabShop');click(d,'pAdd');ok(/ใส่ชื่อ/.test($(d,'pMsg').textContent),'empty name rejected');
 fire(d,'pName','ชั้นวางของ');fire(d,'pLink','javascript:alert(1)');click(d,'pAdd');ok(/https/.test($(d,'pMsg').textContent),'bad link rejected');
 fire(d,'pLink','https://shopee.co.th/x');fire(d,'pPrice','199');click(d,'pAdd');await sleep(80);
 ok(Object.values(d.window.__store).filter(x=>x.kind==='product').length===1,'product stored');
 ok(d.window.document.querySelectorAll('#prodList .prod').length===1,'product listed');
 click(d,'tabQueue');const allStg=[...d.window.document.querySelectorAll('.stg b')].map(x=>x.textContent).join();
 ok(allStg==='0,1,0,0','product not counted in queue ('+allStg+')');
 click(d,'tabPlan');ok(d.window.document.querySelectorAll('#tBody tr').length===1,'product not in table');
 const Q=x=>[...d.window.document.querySelectorAll(x)],B=t=>Q('#prodList button').find(b=>b.textContent.includes(t)),ST=()=>d.window.__store;
 {const pid=Object.keys(ST()).find(k=>ST()[k].kind==='product');click(d,'tabShop');B('ลบสินค้า').click();await sleep(80);ok(!ST()[pid],'product deleted');click(d,'toastUndo');await sleep(80);ok(!!ST()[pid],'product undo restores');
 B('คิดคลิปให้').click();await sleep(50);ok(/คีย์/.test($(d,'toastTx').textContent),'no key explained');}
 console.log('8 AI');
 click(d,'tabStats');
 fire(d,'gKey','FAKEKEY');click(d,'gKeySave');await sleep(150);
 ok($(d,'gModel').options.length===2&&$(d,'gModel').value==='gemini-3.8-flash','models loaded, newest first, non-gemini removed');
 click(d,'gBtn');await sleep(200);
 ok(d.window.document.querySelectorAll('#ideas .idea').length===2,'2 ideas shown');
 d.window.document.querySelector('#ideas .idea .btn.pri').click();await sleep(80);
 ok(Object.values(d.window.__store).some(x=>x.title==='ทางลัดหลังมหาวิทยาลัย'&&x.stage==='draft'),'idea saved as draft');
 ok(d.window.document.querySelectorAll('#ideas .idea').length===1,'saved idea removed from list');
 {const pid=Object.keys(ST()).find(k=>ST()[k].kind==='product'),W=d.window,clips=()=>Object.keys(ST()).filter(k=>ST()[k].proj&&ST()[k].proj.foot===pid);
  click(d,'tabShop');const ta=Q('#prodList textarea')[0];ta.value='กว้าง 13 ซม. พลาสติก PP';ta.dispatchEvent(new W.Event('change'));await sleep(400);ok(ST()[pid].facts==='กว้าง 13 ซม. พลาสติก PP','facts saved');
  B('คิดคลิปให้').click();await sleep(250);const c=clips().map(k=>ST()[k]).sort((a,b)=>a.proj.no-b.proj.no);
  ok(c.length===5,'5 clips from one press');ok(new Set(c.map(x=>x.proj.scenes.map(s=>s.want).join())).size===5&&c.every(x=>x.proj.scenes.length===5&&x.proj.voice==='clone'),'5 different shot orders');
  ok(c[0].proj.scenes[4].cta==='กดดูในตะกร้า'&&c[0].proj.scenes[2].price==='฿199'&&/นายหน้า/.test(c[0].cap)&&c[0].plats.length===2,'cart cta, real price tag, disclosure');
  ok(/หน้าสินค้า|ข้อมูลสินค้า/.test(W.__prompts.at(-1))&&/กว้าง 13/.test(W.__prompts.at(-1)),'prompt uses product facts');
  ok(/เลข 77/.test($(d,'prodList').textContent),'invented number flagged');ok(!B('ให้คอมตัด')&&/ถ่าย 6 ช็อต/.test($(d,'prodList').textContent)&&/ทิปก่อน/.test($(d,'prodList').textContent),'asks to film first, with tips');
  ST()[pid].foot=6;ST()[pid].dir='ชั้นวางของ';W.__notify();await sleep(50);B('ให้คอมตัด 5').click();await sleep(100);
  ok(clips().filter(k=>(ST()[k].clip||{}).state==='queued').length===4,'4 queued, bad one held back');
  const bad=clips().find(k=>!ST()[k].clip),old=ST()[bad].note;Q('#prodList .cl')[ST()[bad].proj.no].querySelector('.btn').click();await sleep(50);ok($(d,'fNote').value===old&&$(d,'aiRow').hidden,'script opens in modal');
  $(d,'fNote').value='บรรทัดเดียว';const sub=()=>$(d,'form').dispatchEvent(new W.Event('submit',{bubbles:true,cancelable:true}));sub();await sleep(60);ok(ST()[bad].note===old&&/5 บรรทัด/.test($(d,'toastTx').textContent),'wrong line count refused');
  $(d,'fNote').value=old.replace('77','13');sub();await sleep(80);ok(ST()[bad].proj.scenes.some(s=>/13/.test(s.narration))&&!ST()[bad].proj.scenes.some(s=>/77/.test(s.narration)),'edited script reaches the clip');
  click(d,'tabShop');const other=JSON.stringify(clips().filter(k=>k!==bad).map(k=>ST()[k].proj));[...Q('#prodList .cl')[ST()[bad].proj.no].querySelectorAll('.btn')].find(b=>/เขียนใหม่/.test(b.textContent)).click();await sleep(250);
  ok(clips().length===5&&other===JSON.stringify(clips().filter(k=>k!==bad).map(k=>ST()[k].proj))&&/ใหม่/.test(ST()[bad].note),'redo changes only one clip');
  Q('#prodList select')[1].value='link';Q('#prodList select')[1].dispatchEvent(new W.Event('change'));B('คิดเพิ่ม').click();await sleep(250);const n=clips().map(k=>ST()[k]).find(x=>x.proj.no===5);ok(clips().length===6&&n.proj.ang===5&&/ใต้คลิป/.test(n.proj.scenes[4].cta)&&n.cap.includes('shopee.co.th/x')&&n.plats.join()==='Facebook Reels'&&!/เลข .*ไม่มีในข้อมูล/.test(Q('#prodList .cl')[5].textContent),'link mode: caption, place');
  Object.defineProperty($(d,'pImg'),'files',{value:[new W.File([new W.Uint8Array([1,2,3])],'a.png',{type:'image/png'})],configurable:true});$(d,'pImg').dispatchEvent(new W.Event('change'));await sleep(250);
  ok($(d,'pName').value==='กล่องลิ้นชัก'&&$(d,'pPrice').value==='89'&&/พลาสติก/.test($(d,'pFacts').value)&&W.__parts===2,'screenshot fills the form');
  clips().forEach(k=>{delete ST()[k]});W.__notify();fire(d,'pName','');fire(d,'pPrice','');fire(d,'pFacts','');await sleep(30)}
 click(d,'tabQueue');click(d,'addBtn');fire(d,'fCh','tuppa');
 ok(!$(d,'aiRow').hidden&&!$(d,'scRow').hidden,'story channel shows script+scene tools');
 fire(d,'fTitle','สคริปต์ทดสอบ');click(d,'aiBtn');await sleep(150);
 ok(/ผลลัพธ์จำลอง/.test($(d,'fNote').value),'script generated into note');
 $(d,'fNote').value='ก'.repeat(300);click(d,'scBtn');await sleep(150);
 ok(d.window.document.querySelectorAll('#sceneList .scene').length===2,'scenes split');
 fire(d,'fCh','hl');ok(!$(d,'aiRow').hidden&&$(d,'scRow').hidden&&/แคปชั่น/.test($(d,'aiBtn').textContent),'hl shows caption AI only');
 fire(d,'fTitle','สินค้าทดสอบ');$(d,'fNote').value='ราคา 99';click(d,'aiBtn');await sleep(150);
 ok(/ราคา 99/.test($(d,'fNote').value)&&/ผลลัพธ์จำลอง/.test($(d,'fNote').value),'hl caption keeps original notes');
 fire(d,'fCh','fish');ok(!$(d,'scRow').hidden,'fish channel has scene tools');
 click(d,'cancelBtn');




 console.log('8b clip via PC');
 {const S=d.window.__store,w=d.window,N=()=>w.__notify?w.__notify():w.eval('__notify()');
  const submit=()=>$(d,'form').dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));
  const open=async(t,st=2)=>{w.document.querySelectorAll('.stg')[st].click();await sleep(30);[...w.document.querySelectorAll('#board .card')].find(c=>c.textContent.includes(t)).click();await sleep(60)};
  ok($(d,'pcBar').hidden,'no PC line before pairing');
  click(d,'addBtn');fire(d,'fCh','tuppa');fire(d,'fTitle','คลิปทดสอบ');$(d,'fNote').value='ก'.repeat(300);click(d,'scBtn');await sleep(150);
  click(d,'mkClip');await sleep(40);ok(/บันทึกงานนี้ก่อน/.test($(d,'clipMsg').textContent),'must save item first');
  submit();await sleep(100);const id=Object.keys(S).find(k=>S[k].title==='คลิปทดสอบ');await open('คลิปทดสอบ');
  click(d,'mkClip');await sleep(250);ok(S[id].clip.state==='queued'&&S[id].proj.voice==='clone'&&S[id].proj.scenes.length===2,'queued with project');
  ok(/ยังไม่เคยเชื่อม/.test($(d,'clipMsg').textContent)&&$(d,'mkClip').disabled&&!$(d,'clipCancel').hidden,'explains PC not linked; cancel offered');
  click(d,'clipCancel');await sleep(40);ok(!S[id].clip&&!!S[id].proj&&!$(d,'mkClip').disabled,'cancel removes from queue');
  const n=w.__fetches.filter(u=>/generateContent/.test(u)).length;click(d,'mkClip');await sleep(150);ok(S[id].clip.state==='queued'&&w.__fetches.filter(u=>/generateContent/.test(u)).length===n,'re-queue without calling AI');
  const counts=()=>[...w.document.querySelectorAll('.stg b')].map(x=>x.textContent).join();const c0=counts();
  S['pc-status']={kind:'pc',at:Date.now(),state:'idle',msg:''};N();await sleep(60);ok(/พร้อมทำคลิป/.test($(d,'pcTx').textContent)&&counts()===c0&&/เริ่มทำเอง/.test($(d,'clipMsg').textContent),'PC online shown, not counted as a job');
  S[id]={...S[id],clip:{...S[id].clip,state:'working',pct:42,msg:'พากย์แล้ว 5/10'}};N();await sleep(60);ok(/42%/.test($(d,'clipMsg').textContent)&&!$(d,'clipBar').hidden,'live progress in open dialog');
  click(d,'cancelBtn');ok([...w.document.querySelectorAll('#board .card')].some(c=>/กำลังทำคลิป 42%/.test(c.textContent)),'progress on card');
  S[id]={...S[id],ready:true,stage:'review',thumb:'data:image/jpeg;base64,AAAA',clip:{...S[id].clip,state:'done',pct:100,weak:[3]}};N();await sleep(60);await open('คลิปทดสอบ',0);
  ok(/ฉาก 3/.test($(d,'clipMsg').textContent)&&/127\.0\.0\.1:8765\/item\//.test($(d,'clipLinks').innerHTML),'done: weak scene note + local view link');
  submit();await sleep(80);ok(S[id].clip.state==='done'&&!!S[id].proj&&!!S[id].thumb,'editing keeps clip, project, thumb');
  S['pc-status'].at=Date.now()-9e5;N();await sleep(60);ok(/ปิดอยู่/.test($(d,'pcTx').textContent),'PC offline shown');delete S['pc-status'];N();
  await open('คลิปทดสอบ',0);const imp=async o=>{Object.defineProperty($(d,'impFile'),'files',{value:[{__buf:Buffer.from(o)}],configurable:true});$(d,'impFile').dispatchEvent(new w.Event('change'));await sleep(120)};
  await imp('{"a":1}');ok(/ไม่ใช่ไฟล์ฉาก/.test($(d,'clipMsg').textContent),'bad scene file rejected');
  await imp(JSON.stringify({title:'x',lang:'th',scenes:[{shot:'pov',narration:'หนึ่ง'},{shot:'cabin',narration:'สอง'},{shot:'drive',narration:'สาม'}]}));ok(S[id].scenes.length===3&&S[id].proj.scenes[0].shot==='pov','scene file imported');
  click(d,'cancelBtn');delete S[id];N();
 }

 console.log('8c multi places + lock');
 {const S=d.window.__store,w=d.window,N=()=>w.__notify?w.__notify():w.eval('__notify()');
  const mk=(o)=>({ch:'tuppa',plat:'YouTube Shorts',note:'บทเดิม',link:'',scenes:[{narration:'ก',image:'',sec:0}],style:'',created:1,at:'2030-01-01T20:30',title:'หลายที่',stage:'sched',ready:true,...o});
  const open=async(t,st)=>{w.document.querySelectorAll('.stg')[st].click();await sleep(30);[...w.document.querySelectorAll('#board .card')].find(c=>c.textContent.includes(t)).click();await sleep(60)};
  const submit=()=>$(d,'form').dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));
  S.mp=mk({clip:{state:'done',folder:'x'},proj:{scenes:[{narration:'ก'}]}});N();await sleep(60);await open('หลายที่',1);
  ok(!$(d,'lockBox').hidden&&$(d,'fTitle').readOnly&&$(d,'fNote').readOnly&&$(d,'fCh').disabled&&$(d,'mkClip').hidden&&$(d,'impBtn').hidden&&$(d,'scActs').hidden,'finished clip: script/title/scenes locked with reason');
  ok(!$(d,'fCap').readOnly&&!$(d,'fAt').disabled&&!$(d,'fStage').disabled,'finished clip: caption, time, status editable');
  const tick=(p)=>{const c=$(d,'pl-'+p.replace(/\s/g,'-'));c.checked=!c.checked;c.dispatchEvent(new w.Event('change'))};
  tick('Facebook Reels');tick('TikTok');$(d,'fCap').value='แคปชั่นใหม่';submit();await sleep(80);
  ok(S.mp.plats.join()==='YouTube Shorts,Facebook Reels,TikTok'&&S.mp.cap==='แคปชั่นใหม่'&&S.mp.note==='บทเดิม'&&S.mp.ch==='tuppa'&&S.mp.clip.state==='done'&&S.mp.scenes.length===1,'three places saved, script and clip kept');
  w.document.querySelectorAll('.stg')[1].click();await sleep(30);const card=()=>[...w.document.querySelectorAll('#board .card')].find(c=>c.textContent.includes('หลายที่'));
  ok(card().querySelectorAll('.pl').length===3&&/ลง 3 ที่/.test(card().textContent),'card lists all places');
  card().querySelectorAll('.pl')[1].click();await sleep(60);ok(S.mp.stage==='sched'&&!!S.mp.posted['Facebook Reels']&&/1\/3/.test(card().textContent),'one place ticked, still scheduled');
  card().querySelectorAll('.pl')[0].click();card().querySelectorAll('.pl')[2].click();await sleep(60);ok(S.mp.stage==='posted'&&Object.keys(S.mp.posted).length===3&&!!S.mp.postedAt,'all places ticked -> posted');
  await open('หลายที่',3);submit();await sleep(60);ok(S.mp.stage==='posted'&&Object.keys(S.mp.posted).length===3,'reopen + save keeps posted places');
  w.confirm=()=>true;await open('หลายที่',3);click(d,'unlockBtn');ok($(d,'lockBox').hidden&&!$(d,'fNote').readOnly&&!$(d,'mkClip').hidden,'unlock for remake');click(d,'cancelBtn');
  await open('หลายที่',3);ok(!$(d,'lockBox').hidden,'locked again next time');click(d,'cancelBtn');
  S.mq=mk({title:'รอคิว',stage:'draft',ready:false,clip:{state:'queued',t:1}});N();await sleep(60);await open('รอคิว',2);ok(!$(d,'lockBox').hidden&&!$(d,'clipCancel').hidden&&$(d,'unlockBtn').hidden,'queued: locked but can cancel');click(d,'clipCancel');await sleep(40);ok($(d,'lockBox').hidden&&!$(d,'fNote').readOnly,'cancel unlocks');click(d,'cancelBtn');
  const o=mk({title:'งานเก่า',stage:'posted'});delete o.scenes;S.mo=o;N();await sleep(60);w.document.querySelectorAll('.stg')[3].click();ok([...w.document.querySelectorAll('#board .card')].some(c=>/งานเก่า/.test(c.textContent)),'old single-place item still works');
  delete S.mp;delete S.mq;delete S.mo;N();await sleep(40);
 }
 console.log('9 odd data');
 d.window.__store.weird={ch:'gone',plat:'??',title:'ข้อมูลแปลก',stage:'draft',created:1};d.window.__notify();await sleep(60);
 let threw=false;try{[...d.window.document.querySelectorAll('.stg')][2].click();[...d.window.document.querySelectorAll('#board .card')].find(c=>/ข้อมูลแปลก/.test(c.textContent)).click()}catch(e){threw=e.message}
 ok(!threw&&$(d,'ov').classList.contains('on'),'unknown channel item opens without crash '+(threw||''));
 click(d,'cancelBtn');
 console.log('10 delete + sign-out');
 click(d,'addBtn');fire(d,'fTitle','ลบฉัน');$(d,'form').dispatchEvent(new d.window.Event('submit',{bubbles:true,cancelable:true}));await sleep(80);
 const delId=Object.keys(d.window.__store).find(k=>d.window.__store[k].title==='ลบฉัน');
 d.window.document.querySelectorAll('.stg')[2].click();
 [...d.window.document.querySelectorAll('#board .card')].find(c=>/ลบฉัน/.test(c.textContent)).click();click(d,'delBtn');await sleep(80);
 ok(!d.window.__store[delId],'item deleted');ok(!$(d,'toast').hidden,'delete toast shown');click(d,'toastUndo');await sleep(80);ok(!!d.window.__store[delId],'undo restores deleted item');
 console.log('10a key follows the account');
 {const S=d.window.__store,w=d.window,ls=w.localStorage;ok(S['ai-key']&&S['ai-key'].kind==='cfg'&&S['ai-key'].key===ls.getItem('hub.gkey')&&!!ls.getItem('hub.gkey'),'saved key stored in account');
  const k=ls.getItem('hub.gkey');['hub.gkey','hub.gmodel','hub.gmodels'].forEach(x=>ls.removeItem(x));w.eval('__notify()');await sleep(150);ok(ls.getItem('hub.gkey')===k&&/เชื่อม Gemini แล้ว/.test($(d,'gKeyMsg').textContent),'another browser picks the key up');
  ok(!/FAKEKEY/.test(w.document.body.innerHTML),'key never drawn on the page');
  click(d,'gKeyDel');await sleep(80);w.eval('__notify()');await sleep(60);ok(!ls.getItem('hub.gkey')&&S['ai-key'].key==='','delete removes it everywhere');
  ls.setItem('hub.gkey','OLD');w.eval('__notify()');await sleep(60);ok(!ls.getItem('hub.gkey'),'deleted key does not come back');
  fire(d,'gKey',k);click(d,'gKeySave');await sleep(150);ok(S['ai-key'].key===k,'can save again')}
 console.log('10b channel page + sequel');
 {const S=d.window.__store,w=d.window,q=s=>[...w.document.querySelectorAll(s)];
  S.fx={ch:'fish',plat:'YouTube Shorts',plats:['YouTube Shorts','TikTok'],title:'ชะโดกัดกบ',note:'x',stage:'sched',ready:true,at:'',created:1,scenes:[],clip:{state:'done'},proj:{scenes:[{narration:'บทตอนแรกจำเพาะ'},{narration:'เดี๋ยวคลิปหน้าเล่าให้ฟัง'}]}};w.eval('__notify()');await sleep(60);
  q('.tile').find(x=>/ปลากินยัง/.test(x.textContent)).click();await sleep(40);ok(!$(d,'chan').hidden&&/@plakinyang/.test($(d,'chan').textContent)&&w.location.hash==='#fish','channel page opens');
  q('#board .card').find(c=>/ชะโดกัดกบ/.test(c.textContent)).click();await sleep(60);ok(!$(d,'nextRow').hidden,'sequel button on finished clip');
  click(d,'nextBtn');await sleep(100);const id=Object.keys(S).find(k=>S[k].prev==='fx');ok(id&&S[id].title==='คลิปใหม่ รอตั้งชื่อ'&&S[id].plats.length===2&&/เดี๋ยวคลิปหน้า/.test(S[id].note),'sequel draft linked');
  ok(/ต่อจาก: ชะโดกัดกบ/.test($(d,'prevMsg').textContent),'sequel says what it follows');
  click(d,'aiBtn');await sleep(150);const pr=w.__prompts[w.__prompts.length-1];ok(/บทตอนแรกจำเพาะ/.test(pr)&&/กฎของตอนต่อ/.test(pr)&&/เจ๋ง/.test(pr),'AI reads previous script');
  $(d,'fNote').value='ก'.repeat(300);click(d,'scBtn');await sleep(150);$(d,'form').dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));await sleep(80);ok(S[id].prev==='fx','saving keeps link');
  q('#board .card').find(c=>/รอตั้งชื่อ/.test(c.textContent)).click();await sleep(60);click(d,'mkClip');await sleep(250);const P=S[id].proj;ok(P&&P.scenes[0].act==='fry'&&P.scenes[1].shot==='f_host'&&P.scenes[1].say.who==='host'&&P.cover.art==='scene','fishing scenes, never road scenes '+JSON.stringify(P&&P.cover));
  click(d,'cancelBtn');q('#board .card').find(c=>/ชะโดกัดกบ/.test(c.textContent)&&!/รอตั้งชื่อ/.test(c.textContent)).click();await sleep(60);click(d,'nextBtn');await sleep(60);ok(Object.keys(S).filter(k=>S[k].prev==='fx').length===1&&/รอตั้งชื่อ/.test($(d,'fTitle').value),'second press opens the same sequel');click(d,'cancelBtn');
  S.gz={ch:'tuppa',plat:'TikTok',plats:['TikTok'],title:'ผีเก่า',stage:'sched',ready:true,at:'2027-01-01T20:30',created:1,scenes:[],clip:{state:'done'},proj:{scenes:[{narration:'เก่ากว่า'}]}};S.gx={...S.gz,title:'ผี EP3',at:'',created:9e12,proj:{scenes:[{narration:'พวงมาลัยสดทุกเช้า'}]}};
  w.eval('__notify()');w.location.hash='#tuppa';await sleep(120);ok(!$(d,'mk').hidden,'one-press row on ghost channel');fire(d,'mkTopic','อยากได้เรื่องโทรศัพท์');const n0=Object.keys(S).length;click(d,'mkGo');ok($(d,'mkGo').disabled,'cannot press twice');await sleep(700);
  const nid=Object.keys(S).find(k=>S[k].title==='ตอนใหม่อัตโนมัติ'),N=S[nid];ok(N&&Object.keys(S).length===n0+1&&N.clip.state==='queued'&&N.prev==='gx','one press: script to PC queue, linked to newest episode');
  ok(N&&N.proj.scenes.length===12&&N.proj.scenes[1].shot==='call'&&N.proj.scenes[1].name==='บอย'&&N.proj.scenes[1].say.who==='boy'&&N.proj.voice==='clone'&&N.proj.thumb===1&&/^บทแก้ 0/.test(N.proj.scenes[0].narration),'checked script + pictures + cover + own voice');
  ok(/เช็กข้อนี้/.test(N.note)&&w.__w===2&&/ส่งให้คอมแล้ว/.test($(d,'mkMsg').textContent)&&$(d,'mkTopic').value==='','things to check shown, bad script retried');
  const wp=w.__prompts.filter(p=>/คุณเขียนบท/.test(p)).at(-1);ok(/พวงมาลัยสด/.test(wp)&&/โทรศัพท์/.test(wp)&&/ศาล/.test(wp),'writer sees last episode, topic and available pictures');
  {const base=Object.keys(S).length;click(d,'mkAuto');await sleep(60);ok(S['auto-cfg'].kind==='cfg'&&S['auto-cfg'].tuppa===true&&$(d,'mkAuto').checked,'auto refill switch saved');
   const nk=()=>Object.keys(S).filter(k=>S[k].title==='ตอนใหม่อัตโนมัติ');Object.keys(S).filter(k=>S[k].ch==='tuppa'&&k!=='gx'&&k!==nid&&S[k].clip).forEach(k=>{S[k].stage='posted'});w.eval('__notify()');await sleep(40);
   w.__refill();await sleep(800);ok(nk().length===2&&S['auto-cfg'].last_tuppa>0,'refills when stock is low');w.__refill();await sleep(500);ok(nk().length===2,'at most one a day');nk().filter(k=>k!==nid).forEach(k=>delete S[k]);w.eval('__notify()');await sleep(40)}
  w.__badspec=1;click(d,'mkGo');await sleep(600);const b=Object.keys(S).find(k=>S[k].title==='ตอนใหม่อัตโนมัติ'&&k!==nid);ok(b&&!S[b].clip&&S[b].scenes.length===12&&/เลือกภาพไม่สำเร็จ/.test($(d,'mkMsg').textContent),'picture step fails: script kept as draft');w.__badspec=0;
  [nid,b,'gx','gz','auto-cfg'].forEach(k=>delete S[k]);w.eval('__notify()');w.location.hash='#hl';await sleep(80);ok($(d,'mk').hidden,'hidden where there is no art');
  click(d,'tabQueue');await sleep(40);ok($(d,'chan').hidden,'home tab leaves channel page');delete S.fx;delete S[id];w.eval('__notify()');await sleep(40)}
 console.log('10b2 auto posting status');
 {const S=d.window.__store,w=d.window;S.u1={ch:'tuppa',plat:'YouTube Shorts',plats:['YouTube Shorts','Facebook Reels'],title:'ส่งแล้ว',note:'',stage:'sched',ready:true,at:'2027-01-01T20:30',created:1,scenes:[],clip:{state:'done'},yt:{id:'v',state:'sched',at:'2027-01-01T20:30'},fb:{state:'error',msg:'ลองผิด'}};const op=S['pc-status'];S['pc-status']={kind:'pc',at:Date.now(),state:'idle',yt:['tuppa'],fb:[]};w.eval('__notify()');w.location.hash='#tuppa';await sleep(100);
  const lk=w.document.querySelector('.lk');const lks=[...w.document.querySelectorAll('.lk')];ok(/ลงเองตามเวลา/.test(lks[0].textContent)&&/เชื่อม Facebook/.test(lks[1].textContent),'shows which places post by themselves');
  S['pc-status'].yt=[];w.eval('__notify()');await sleep(40);const yb=()=>w.document.querySelector('.lk .btn');yb().click();await sleep(60);ok(S['yt-link'].ask==='tuppa'&&yb().disabled,'asks the PC for a link');
  S['yt-link']={kind:'cfg',url:'https://evil.com/x',for:'tuppa',t:Date.now()};w.eval('__notify()');await sleep(40);ok(!yb().href,'only Google addresses allowed');S['yt-link'].url='https://accounts.google.com/o/x';w.eval('__notify()');await sleep(40);ok(yb().href==='https://accounts.google.com/o/x','opens Google');delete S['yt-link'];
  const cd=[...w.document.querySelectorAll('#board .card')].find(c=>/ส่งแล้ว/.test(c.textContent));ok(/อยู่ใน YouTube แล้ว/.test(cd.textContent)&&/Facebook: ลองผิด/.test(cd.textContent),'card shows both results');
  cd.click();await sleep(40);ok(!$(d,'ytHint').hidden&&/YouTube Studio/.test($(d,'ytHint').textContent),'warns where to change it');$(d,'form').dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));await sleep(60);ok(S.u1.yt.id==='v'&&S.u1.fb.msg==='ลองผิด','saving keeps upload records');delete S.u1;if(op)S['pc-status']=op;else delete S['pc-status'];w.eval('__notify()');click(d,'tabQueue');await sleep(40)}
 console.log('10b3 join episodes');
 {const S=d.window.__store,w=d.window,E=(n,sc)=>({ch:'tuppa',plat:'TikTok',plats:['TikTok'],title:'ถนน EP'+n+(n===3?' ตอนจบ':''),cap:'x #ผี',note:'',stage:'sched',ready:true,at:'2027-01-0'+n+'T20:30',created:n,scenes:[],clip:{state:'done'},proj:{voice:'clone',cover:{art:'mirror'},scenes:sc.map(x=>typeof x==='string'?{narration:x}:x)}});
  S.j2=E(2,[{narration:'ตอนที่แล้ว ผมกลัว',title:'EP2'},'กลาง',{narration:'เดี๋ยวตอนหน้าเล่า',title:'EP3'}]);S.j1=E(1,[{narration:'เริ่ม',title:'EP1'},'แล้วก็','เดี๋ยวตอนหน้าเล่าให้ฟัง']);S.j3=E(3,['ตอนที่แล้ว โทร','จริงๆแล้ว',{narration:'จบ',title:'จบบริบูรณ์'}]);w.eval('__notify()');w.location.hash='#tuppa';await sleep(80);
  const op=()=>[...w.document.querySelectorAll('#board .card')].find(c=>/ถนน EP2/.test(c.textContent)).click();op();await sleep(40);ok(!$(d,'joinBtn').hidden&&/รวม 3 ตอน/.test($(d,'joinBtn').textContent),'join button on a series');click(d,'joinBtn');await sleep(80);
  const id=Object.keys(S).find(k=>S[k].proj&&S[k].proj.join),J=S[id];ok(J.proj.scenes.map(x=>x.narration).join('|')==='เริ่ม|แล้วก็|กลาง|จริงๆแล้ว|จบ'&&J.proj.scenes[0].title==='ถนน'&&J.proj.scenes[4].title==='จบบริบูรณ์'&&J.proj.scenes.filter(x=>x.title).length===2,'recaps, teasers and EP titles removed, in order');
  ok(J.title==='ถนน เต็มเรื่อง'&&J.plats.join()==='YouTube คลิปยาว'&&J.clip.state==='queued'&&J.proj.voice==='clone','queued as one long horizontal clip');click(d,'cancelBtn');op();await sleep(40);click(d,'joinBtn');await sleep(60);ok(Object.keys(S).filter(k=>S[k].proj&&S[k].proj.join).length===1,'not made twice');click(d,'cancelBtn');['j1','j2','j3',id].forEach(k=>delete S[k]);w.eval('__notify()');click(d,'tabQueue');await sleep(40)}
 console.log('10b4 finished story joins itself');
 {const S=d.window.__store,w=d.window,keep=Object.assign({},S);Object.keys(S).forEach(k=>{if(S[k].ch==='tuppa')delete S[k]});const E=(n,o)=>Object.assign({ch:'tuppa',plat:'TikTok',plats:['TikTok'],title:'เรื่อง '+n,cap:'x #ผี',note:'',stage:'sched',ready:true,at:'2027-01-0'+n+'T20:30',created:n,scenes:[{narration:'ก'+n}],clip:{state:'done'},proj:{voice:'clone',cover:{art:'mirror'},scenes:[{narration:'ก'+n},{narration:'ข'+n}]}},o);
  S.k1=E(1);S.k2=E(2,{prev:'k1',proj:{voice:'clone',cover:{art:'mirror'},scenes:['เปิด','คลิปก่อนเล่าไว้ว่า','เนื้อ','ต่อ'].map(x=>({narration:x}))}});S.k3=E(3,{prev:'k2',last:true,stage:'review'});w.eval('__notify()');await sleep(40);w.eval('autoJoin()');const J=()=>Object.keys(S).filter(k=>S[k].proj&&S[k].proj.join);ok(!J().length,'waits until the ending is approved');
  ok(w.eval("arcOf(['k1'],'')")===''&&w.eval("arcOf(['k1','k2'],'')")==='end'&&w.eval("arcOf(['k1','k2','k3'],'')")==='new','two open, third ends, then a new story');
  const pe=w.eval("epPrompt('tuppa','',['k1','k2'],'end')"),pn=w.eval("epPrompt('tuppa','',['k3'],'new')"),pm=w.eval("epPrompt('tuppa','',['k1'],'')");ok(/ตอนจบของเรื่อง/.test(pe)&&!/ปริศนาที่ยังไม่เฉลย/.test(pe)&&/cont=false/.test(pn)&&!/cont=true/.test(pn)&&/ปริศนาที่ยังไม่เฉลย/.test(pm),'prompts fit the place in the story');ok(!/คำถามไปคลิปหน้า/.test(w.eval("rule('fish','end')")),'fish ending leaves nothing open');
  ok(w.eval("aiCap('ดูนะ\\n#ผี #ไทย')")==='ดูนะ\n\nภาพและเสียงสร้างด้วย AI\n#ผี #ไทย'&&w.eval("aiCap('ภาพสร้างด้วย AI')")==='ภาพสร้างด้วย AI','captions always say made with AI');
  S.k3={...S.k3,stage:'sched'};w.eval('__notify()');await sleep(40);w.eval('autoJoin()');await sleep(40);ok(J().join()==='full-k3'&&S['full-k3'].proj.join.join()==='k1,k2,k3'&&S['full-k3'].plats.join()==='YouTube คลิปยาว'&&S['full-k3'].clip.state==='queued'&&S.k3.full===true&&!S['full-k3'].proj.scenes.some(x=>/คลิปก่อน/.test(x.narration)),'joined by itself, horizontal, recap dropped');
  delete S['full-k3'];w.eval('__notify()');await sleep(40);w.eval('autoJoin()');ok(!J().length,'deleted one does not come back');
  S.k3={...S.k3,last:false,full:undefined};delete S.k3.full;w.eval('__notify()');await sleep(40);w.eval("openModal('k3')");await sleep(40);ok(!$(d,'lastEp').checked&&!$(d,'nextBtn').hidden,'box off, can continue');$(d,'lastEp').checked=true;$(d,'lastEp').onchange();ok($(d,'nextBtn').hidden&&$(d,'nextMsg').hidden,'finished story has no next button');$(d,'form').dispatchEvent(new w.Event('submit',{bubbles:true,cancelable:true}));await sleep(60);ok(S.k3.last===true&&S.k3.prev==='k2','ending mark survives saving');
  w.eval('autoJoin()');await sleep(40);ok(J().length===1,'ticking the box also joins');
  Object.keys(S).forEach(k=>delete S[k]);Object.assign(S,keep);w.eval('__notify()');click(d,'tabQueue');await sleep(40)}
 console.log('10b5 new fishing scenes');
 {const S=d.window.__store,w=d.window,f=o=>w.fishSpec(o,{narration:'ก'.repeat(60)});
  const u=f({shot:'f_under',act:'bite',fish:'nil',bait:'bread',place:'pond'});ok(u.shot==='f_under'&&u.fish==='nil'&&u.bait==='bread'&&u.place==='pond'&&!u.say,'fish, bait and place kept');
  ok(f({shot:'f_under',act:'gulp',fish:'nil'}).act==='roam'&&f({shot:'f_under',act:'gulp',fish:'chon'}).act==='gulp','tilapia never gulps air');
  ok(f({shot:'f_under',act:'bite',fish:'constructor'}).shot==='f_host'&&f({shot:'f_bait',bait:'toString'}).shot==='f_host'&&f({shot:'f_bait',bait:'box'}).bait==='box'&&f({shot:'f_cast',act:'cast',bait:'plug'}).sfx[0].at>1&&f({shot:'f_catch',fish:'duk',place:'rain'}).fish==='duk','bad values fall back to the host');
  {const n=t=>({narration:t}),a=W=>0;ok(d.window.fishSpec({shot:'f_lure',act:'bend'},n('ดัดลวดสปินเนอร์เบทให้แคบลง')).act==='narrow'&&d.window.fishSpec({shot:'f_lure',act:'blade'},n('ใส่การ์ดกันติดตรงเบ็ด')).act==='guard'&&d.window.fishSpec({shot:'f_lure',act:'bend'},n('ง้างเบ็ดกบ')).shot==='f_lure','spinnerbait lines never show a frog')}
  ok(w.needOf([{need:'เรือพาย'},{need:'ไม่มี'},{},{need:'เรือพาย'}]).join()==='เรือพาย','missing scenes collected once');
  w.wantAdd('fish','zz',['เรือพาย']);w.wantAdd('fish','zz',['เรือพาย'],[{shot:'a'},{need:'เรือพาย'},{need:'เรือพาย'}]);await sleep(30);ok(S['want-scenes'].list.length===1&&S['want-scenes'].list[0].s.join()==='2,3'&&S['want-scenes'].list[0].n===2,'kept in one list');w.location.hash='#fish';await sleep(120);ok(!$(d,'mkWant').hidden&&/เรือพาย/.test($(d,'mkWant').textContent),'channel page shows what is waiting to be drawn');
  S.t1={ch:'fish',plat:'x',plats:['YouTube Shorts'],title:'ชะโด',note:'',stage:'sched',at:'2027-01-01T18:30',created:1,scenes:[],clip:{state:'done'},proj:{scenes:[{narration:'เรื่องกบ',shot:'f_cut',act:'hook'}]}};w.eval('__notify()');await sleep(40);const p=w.epPrompt('fish','',['t1'],'new');ok(/เล่าไปแล้ว/.test(p)&&/ชะโด \[.*กบยาง/.test(p)&&/ยังไม่เคยใช้ก่อน: .*ปลาช่อน/.test(p)&&!/ก่อน: [^\n]*ปลานิล/.test(p)&&/อ่างเก็บน้ำ เขื่อน คลอง แม่น้ำ/.test(p)&&!/ก่อน: [^\n]*กบยาง/.test(p)&&/ปลากระสูบ/.test(p),'told stories listed, unused fish and bait suggested');
  ok(/f_under=/.test(w.specPrompt('fish',[{narration:'x'}]))&&/"need"/.test(w.specPrompt('tuppa',[{narration:'x'}])),'picture prompt knows the new scenes');
  delete S.t1;delete S['want-scenes'];w.eval('__notify()');click(d,'tabQueue');await sleep(40)}
 console.log('10b5 clip from a Shopee link');
 {const W=d.window,S=W.__store,mk=(i,w,c)=>{S[i]={ch:'tuppa',title:i,stage:'review',created:c,proj:{scenes:[{shot:'pov',narration:'ก',lady:{face:'ghost',...(w?{who:w}:{})}}]}}};const b4=Date.now()+9e9;['','chang','yai'].forEach((w,i)=>mk('gg'+i,w,b4+i));W.__notify();await sleep(30);ok(W.nextGhost()==='takian'&&/แม่ตะเคียน/.test(W.rule('tuppa','new')),'new story gets the ghost unused longest');mk('gg3','takian',b4+9);W.__notify();await sleep(30);ok(W.nextGhost()==='','then rotates');['gg0','gg1','gg2','gg3'].forEach(k=>delete S[k]);W.__notify();await sleep(30);
  const q=(sh,w)=>W.sceneBase({shot:sh,lady:{who:w}},{narration:'ก'}).lady;ok(q('pov','ngao').who==='ngao'&&!q('talk','ngao')&&q('talk','takian').who==='takian','shadow only where it fits')}
 {const W=d.window,a=W.autoNeed('fish',[{shot:'f_host'},{shot:'f_cast'},{shot:'f_host'}],[{narration:'เล่าเรื่องหมายดี'},{narration:'พายเรือออกไปกลางน้ำ'},{narration:'เดินไป'}]);ok(!a[0].need&&/^เรือ/.test(a[1].need)&&!a[2].need,'missing thing caught from the words alone');const f=W.fishSpec({shot:'f_lure',act:'squish'},{narration:'เลือกใช้ปลายางหางกระดก'});ok(f.shot==='f_bait'&&f.bait==='shad','soft shad line never shows the frog');ok(W.fishSpec({shot:'f_host',place:'hya'},{narration:'ก'}).place==='hya','hyacinth canal usable');ok(W.fishSpec({shot:'f_under',act:'hide',place:'bridge'},{narration:'ก'}).place==='bridge'&&!W.autoNeed('fish',[{shot:'f_cast'}],[{narration:'เหวี่ยงไปแถวตอม่อสะพาน'}])[0].need,'bridge piers drawn now');ok(W.cutT('ปลากรายพบในลุ่มน้ำโขง เจ้าพระยา และแม่กลอง',34)==='ปลากรายพบในลุ่มน้ำโขง เจ้าพระยา','board text never cut mid word')}
 {const W=d.window,S=W.__store,csv='\ufeffรหัสสินค้า,ชื่อสินค้า,ราคา,ขาย,ชื่อร้านค้า,อัตราค่าคอมมิชชัน,คอมมิชชัน,ลิงก์สินค้า,ลิงก์ข้อเสนอ\r\n1,"พรมแมว, ขนฟู",฿159,1พัน+,ร้าน ก,15%,฿23,https://shopee.co.th/product/1/1,https://s.shopee.co.th/cat\r\n2,ตะกร้ารั้ว,169,7พัน+,ข,14%,23,https://shopee.co.th/product/1/2,https://s.shopee.co.th/fence\r\n3,ของนอก,1,1,ค,1%,1,x,https://evil.com/a\r\n';
  click(d,'tabShop');const f=t=>new W.File([t],'links.csv',{type:'text/csv'});await W.candFile(f(csv));await sleep(60);const L=()=>S['shop-cands'].list;ok(L().length===2&&L()[0].t==='พรมแมว, ขนฟู'&&L()[0].p==='159'&&L()[0].c===15&&L()[0].s===1000&&L()[0].l==='https://s.shopee.co.th/cat','Shopee file read, foreign links dropped');
  await W.candFile(f(csv));ok(L().length===2&&/ข้าม/.test($(d,'cvMsg').textContent),'same file twice adds nothing');await W.candFile(f('Item Id,Item Name,Price,Sales,Commission Rate,Product Link,Offer Link\n9,Shelf,92,2000,22%,https://shopee.co.th/product/2/9,https://s.shopee.co.th/shoe'));ok(L().length===3&&L()[0].c===22,'English headers too');await W.candFile(f('a,b\n1,2'));ok(/หัวตาราง/.test($(d,'cvMsg').textContent)&&L().length===3,'unknown file explained');
  await sleep(40);let op='';W.HTMLElement.prototype.scrollIntoView=()=>{};W.open=u=>{op=u};const B=t=>[...d.window.document.querySelectorAll('#cvList .cvr')].find(r=>r.textContent.includes(t));[...B('พรมแมว').querySelectorAll('button')][0].click();ok($(d,'qLink').value==='https://s.shopee.co.th/cat'&&/product\/1\/1/.test(op),'one tap fills the link and opens the product');
  [...B('ตะกร้ารั้ว').querySelectorAll('button')][1].click();await sleep(40);ok(!B('ตะกร้ารั้ว')&&L().length===3,'dismissed one stays out');
  fire(d,'qLink','https://shopee.co.th/product/1/1');ok(/ไม่ได้ค่าคอม/.test($(d,'qMsg').textContent),'plain product link warned');fire(d,'qLink','https://s.shopee.co.th/cat');ok(!$(d,'qMsg').textContent,'affiliate link fine');fire(d,'qLink','');
  fire(d,'qLink','https://s.shopee.co.th/keep');ok(/keep/.test(W.localStorage.getItem('hub.form')),'typed link remembered on this device');fire(d,'qLink','');ok(!W.localStorage.getItem('hub.form'),'cleared form forgotten');
  S.pz={kind:'product',ch:'hl',src:'pics',title:'ทดสอบนิ่ง',pics:3,link:'x',created:1};W.__notify();await sleep(40);const n0=$(d,'prodList').firstChild;S['pc-tick']={kind:'pc',at:Date.now()};W.__notify();await sleep(40);ok($(d,'prodList').firstChild===n0,'list stays put when nothing changed');S.pz={...S.pz,title:'เปลี่ยนชื่อ'};W.__notify();await sleep(40);ok(/เปลี่ยนชื่อ/.test($(d,'prodList').textContent),'list follows real changes');delete S.pz;delete S['pc-tick'];
  delete S['shop-cands'];W.__notify();await sleep(30);click(d,'tabQueue')}
 {const W=d.window,S=W.__store,Pd=()=>Object.keys(S).filter(k=>S[k].kind==='product'&&S[k].src==='pics'),Cl=id=>Object.keys(S).filter(k=>S[k].proj&&S[k].proj.foot===id),pick=n=>{Object.defineProperty($(d,'qImg'),'files',{value:Array.from({length:n},(_,i)=>new W.File([1],'x'.repeat(i+1)+'.jpg',{type:'image/jpeg'})),configurable:true});$(d,'qImg').dispatchEvent(new W.Event('change'))},pc0=S['pc-status'];
  const Qb=t=>[...W.document.querySelectorAll('#prodList button')].find(b=>b.textContent.includes(t));click(d,'tabShop');
  fire(d,'qLink','https://evil.com/shopee.co.th/');click(d,'qGo');ok(/Shopee/.test($(d,'qMsg').textContent)&&!Pd().length,'other sites refused');
  fire(d,'qLink','ดูสิ https://s.shopee.co.th/abc');click(d,'qGo');ok(/เลือกรูป/.test($(d,'qMsg').textContent)&&!Pd().length,'link alone asks for pictures until linked');
  pick(3);await sleep(60);ok($(d,'qTh').children.length===3,'3 thumbnails');click(d,'qGo');click(d,'qGo');await sleep(400);const id=Pd()[0],p=S[id];
  ok(Pd().length===1&&p.title==='ชั้นวาง 3 ชั้น'&&p.price==='199'&&p.link==='https://s.shopee.co.th/abc'&&p.pics===2&&/40/.test(p.facts)&&!p.want,'product read from pictures, once');
  ok(S['img-'+id+'-1'].pic==='AAAA5'&&S['img-'+id+'-2'].pic==='AAAA7'&&!S['img-'+id+'-3']&&S['img-'+id+'-1'].kind==='cfg','screenshot kept out of the clip');
  const c=S[Cl(id)[0]],z=c.proj.scenes;ok(Cl(id).length===1&&c.clip.state==='queued'&&c.proj.pics===true&&z.length===6&&z.every(x=>x.shot==='r_ad'&&x.cuts.length&&x.cuts.every(q=>q.img>=1&&q.img<=2&&q.box.length===4))&&z[0].big.length===2&&z[0].cuts[0].at[0]===.4&&/ลงมุมห้องพอดี/.test(z[1].narration)&&z[3].list.length===2&&/ราคา/.test(z[5].cta)&&!z[4].cta&&c.proj.ang===3&&p.brief.formats.length===2&&W.__briefs===1&&W.__judge===1&&/คนอยู่หอ/.test($(d,'prodList').textContent)&&p.check==='เว้นที่ 40 ซม.'&&W.__prompts.some(x=>/ไม่ถึงสองร้อย/.test(x)&&/เว้นที่ 40/.test(x)),'clip queued by itself '+JSON.stringify([z.map(x=>x.cuts),c.proj.ang,W.__briefs,W.__judge]));
  ok(c.title==='แนะนำชั้นวาง'&&/นายหน้า/.test(c.cap)&&/AI/.test(c.cap)&&c.cap.includes('s.shopee.co.th/abc')&&c.plats.join()==='Facebook Reels,Shopee Video','never called a review, disclosure and link in caption');
  ok(!/ถ่าย 6 ช็อต/.test($(d,'prodList').textContent),'no filming list for picture clips');
  W.__say='ผมใช้มาแล้ว 2 เดือน ดีมาก';Qb('คิดเพิ่ม').click();await sleep(250);const b=Cl(id).find(k=>S[k].proj.no===1);ok(b&&!S[b].clip&&/เคยใช้ของจริง/.test($(d,'prodList').textContent),'fake experience is held back');W.__say=0;
  S['pc-status']={kind:'pc',at:Date.now(),state:'idle',shop:true};W.__notify();await sleep(40);fire(d,'qLink','https://shopee.co.th/x-i.1.2');fire(d,'qN','2');click(d,'qGo');await sleep(60);const q=Pd().find(k=>k!==id);ok(S[q].pull===true&&S[q].want===2&&!Cl(q).length,'linked account: link is enough');
  S[q]={...S[q],pull:false,title:'กล่อง',price:'99',see:'BBBB',pics:1,got:1};W.__notify();await sleep(500);ok(Cl(q).length===2&&!S[q].see&&!S[q].want&&S[q].title==='กล่อง'&&Cl(q).every(k=>S[k].proj.scenes.every(x=>x.cuts.every(y=>y.img===1))),'goes on by itself once the PC has the data');
  {const n0=Cl(id).length;W.__dup=1;Qb('คิดเพิ่ม').click();await sleep(250);ok(Cl(id).length===n0&&/คล้ายของเดิม/.test($(d,'prodList').textContent),'look-alike clip dropped');W.__dup=0;
   W.__fit='no';pick(3);await sleep(60);fire(d,'qLink','https://s.shopee.co.th/fence');click(d,'qGo');await sleep(400);const f=Pd().find(k=>k!==id&&k!==q);ok(f&&!Cl(f).length&&S[f].wait&&/ต้องมีรั้ว/.test($(d,'prodList').textContent),'off-topic product stops and says why');Qb('ทำต่ออยู่ดี').click();await sleep(300);ok(Cl(f).length>=1&&S[f].fit==='maybe','owner can go on anyway');W.__fit='';[...Cl(f),f,'img-'+f+'-1','img-'+f+'-2'].forEach(k=>delete S[k]);W.__notify();await sleep(40)}
  S[q]={...S[q],err:'บัญชีนี้ยังไม่ได้รับสิทธิ์ Open API',pics:0};W.__notify();await sleep(40);Qb('ลองใหม่').click();await sleep(40);ok(S[q].pull===true&&!S[q].err,'error can be retried');
  [...Cl(id),...Cl(q),id,q,'img-'+id+'-1','img-'+id+'-2','pc-status'].forEach(k=>delete S[k]);if(pc0)S['pc-status']=pc0;W.__notify();click(d,'tabQueue');await sleep(40)}
 console.log('10b8 watch, archive, paused channels, backup');
 {const S=d.window.__store,w=d.window,K=Object.keys(S);click(d,'tabQueue');w.eval("setCh('all')");
  ok($(d,'chips').querySelectorAll('.off').length===2&&/พักไว้/.test($(d,'chips').textContent),'two channels resting');
  S.z1={ch:'fish',plat:'x',plats:['YouTube Shorts'],title:'คลิปดูได้',note:'',cap:'',stage:'review',ready:true,created:1,scenes:[],clip:{state:'done',weak:[3]},pv:{n:2,t:1,kb:1500}};S['~pv-z1-0']={b:[1,2]};S['~pv-z1-1']={b:[3]};S.z2={ch:'en',plat:'x',plats:[],title:'ร่างของช่องพัก',note:'',stage:'draft',created:1,scenes:[]};S.z3={ch:'fish',plat:'x',plats:[],title:'ร่างเก่า',note:'',stage:'draft',created:1,scenes:[]};w.__notify();await sleep(30);
  ok(!/ร่างของช่องพัก/.test($(d,'paneQueue').textContent)&&!w.__got,'resting channel stays off the home page, no video loaded early');w.openModal('z1');await sleep(10);ok(/ดูคลิป \(1\.5 MB\)/.test($(d,'pvGo').textContent)&&!$(d,'pvGo').hidden,'watch button');click(d,'pvGo');await sleep(30);ok(!$(d,'pvVid').hidden&&w.__blob.size===3&&w.__blob.type==='video/mp4'&&/3/.test($(d,'pvMsg').textContent),'clip plays inside the web');w.eval("closeModal()");ok($(d,'pvVid').hidden&&!$(d,'pvVid').getAttribute('src'),'player closed');
  w.openModal('z3');await sleep(10);ok($(d,'pvGo').hidden&&!$(d,'arcGo').hidden,'draft can be archived');click(d,'arcGo');await sleep(20);w.eval("setCh('fish')");await sleep(20);ok(S.z3.arc===true&&!/ร่างเก่า/.test($(d,'board').textContent)&&/คลังร่าง \(1\)/.test($(d,'arcBtn').textContent),'archived out of sight');click(d,'arcBtn');ok(/ร่างเก่า/.test($(d,'board').textContent),'archive opens');click(d,'arcBtn');
  w.eval("setCh('en')");await sleep(10);[...$(d,'chan').querySelectorAll('button')].find(b=>b.textContent==='เปิดช่องนี้').click();await sleep(20);ok(S['ch-cfg'].off.en===false&&S['ch-cfg'].off.mc===true,'channel reopened');
  S['keep-status']={kind:'stat',t:Date.now(),to:[{kind:'personal',ok:true,mb:120,run:false},{kind:'same',ok:true,mb:130}]};w.__notify();await sleep(30);ok(!$(d,'keepBox').hidden&&/OneDrive 120 MB/.test($(d,'keepTx').textContent)&&/ไม่ได้เปิดอยู่/.test($(d,'keepTx').textContent)&&!$(d,'keepV').checked,'backup state is honest, voice off by default');click(d,'keepGo');await sleep(10);ok(S['keep-cfg'].t>0&&!S['keep-cfg'].voice,'backup now');
  const sp=[{shot:'f_host'},...[1,2,3,4,5].map(i=>({shot:'f_info',head:'ห',list:['ก'+i],fish:i===3?'chon':''})),{shot:'f_bait',bait:'spoon'}],P=w.buildProject({ch:'fish',title:'t'},sp,sp.map((x,i)=>({narration:'ประโยค '+i})),'clone').scenes;ok(P[0].shot==='f_under'&&P[0].act==='chase'&&P[0].fish==='chon'&&P.filter(x=>x.shot==='f_info').length===3&&P[5].shot==='f_info'&&P[3].shot==='f_under','fishing clip opens with action, three boards at most');
  {const q=w.buildProject({ch:'tuppa',title:'t'},[{shot:'g_desk',pa:'shock',say:{who:'pa',text:'ฉาก 1'}},{shot:'g_lift',act:'out',item:'helmet',lady:{who:'chang'}},{shot:'g_note',line1:'ห้ามขึ้น'},{shot:'g_room',lady:{who:'zzz'}}],[1,2,3,4].map(x=>({narration:'ฉาก '+x})),'clone').scenes;ok(q[0].pa==='shock'&&q[0].say.who==='pa'&&q[1].act==='out'&&q[1].item==='helmet'&&q[1].lady.who==='chang'&&q[2].line1==='ห้ามขึ้น'&&!q[3].lady.who,'landlady, new ghosts and props are accepted')}
  const g=w.buildProject({ch:'tuppa',title:'t'},[{shot:'g_room',act:'closet',lady:{face:'ghost'}},{shot:'g_lift',act:'fly'},{shot:'g_store',lights:false}],[1,2,3].map(x=>({narration:'ฉาก '+x})),'clone').scenes;ok(g[0].shot==='g_room'&&g[0].act==='closet'&&g[0].lady.face==='ghost'&&g[1].act==='ride'&&g[2].act==='quiet'&&g[2].lights===false,'new ghost places reach the clip');ok(/ร้านสะดวกซื้อกะดึก/.test(w.epPrompt('tuppa','',[],'new'))&&/g_hall/.test(w.specPrompt('tuppa',[{narration:'ก'}])),'the writer knows the new places');
  Object.keys(S).forEach(k=>{if(!K.includes(k))delete S[k]});w.__notify();w.eval("setCh('all')");await sleep(30)}
 console.log('10b7 channel analysis');
 {const S=d.window.__store,w=d.window,now=Date.now()/1000,H=p=>p.map(x=>({a:x[0],v:x[1]}));const keep=JSON.stringify(Object.keys(S));
  click(d,'tabStats');await sleep(20);ok(!$(d,'paneStats').hidden&&/ยังไม่มีตัวเลข/.test($(d,'aWhen').textContent),'empty state says what to do');
  S.f1={ch:'fish',plat:'x',plats:['YouTube Shorts'],title:'ชะโดงับกบ',note:'',stage:'posted',created:1,scenes:[],yt:{id:'v1'},fb:{id:'b1'},clip:{state:'done'},proj:{scenes:[{narration:'เรื่อง',shot:'f_host'}]}};
  S['stats-fish']={kind:'stat',ch:'fish',t:Date.now(),days:[{d:'2026-12-20',ys:100,fs:5},{d:'2026-12-24',ys:130,fs:5}],yt:{subs:130,views:9,vids:[{id:'v1',t:'ชะโดงับกบ',at:now-90000,dur:95,v:900,l:10,c:2,h:H([[2,100],[20,700],[25,900]])},{id:'old',t:'คลิปเก่า',at:1,dur:9,v:99999,l:0,c:0}]},fb:{subs:5,noviews:true,vids:[{id:'b1',t:'x',at:now-90000,dur:95,v:0,l:3,c:0}]}};
  S['market-fish']={kind:'stat',ch:'fish',t:Date.now(),kw:['ตกปลา'],list:[{id:'m1',t:'<b>ชะโดยักษ์',by:'ช่องเล็ก',at:now-9e5,dur:45,v:90000,subs:900,kw:'ตกปลา'},{id:'m2',t:'ดัง',by:'ช่องใหญ่',at:now-9e5,dur:145,v:80000,subs:2e6,kw:'ตกปลา'}]};w.__notify();await sleep(30);
  [...$(d,'aChs').children].find(b=>b.textContent==='ปลากินยัง').click();await sleep(20);const own=$(d,'aOwn').textContent;
  ok(/900/.test(own)&&/24 ชม.แรก 860/.test(own)&&/Facebook \(ดูยอดในเพจ\)/.test(own)&&/ถูกใจ 13/.test(own)&&!/คลิปเก่า/.test(own)&&/1 คลิป/.test(own),'own clips joined, unknown views not shown as zero, old clips left out');
  ok(/\+30 ใน 4 วัน/.test($(d,'aNum').textContent),'growth');ok($(d,'aMk').querySelectorAll('em').length===1&&$(d,'aMk').querySelectorAll('b').length===2&&/9 หมื่น|90,000/.test($(d,'aMk').textContent),'small channel with big views flagged, titles are text only');
  const Pb=t=>[...$(d,'aPlan').querySelectorAll('button')].filter(b=>b.textContent===t);Pb('ให้ AI วางแผน')[0].click();await sleep(150);const P=S['plan-fish'];
  ok(P&&P.kind==='stat'&&P.topics.length===4&&P.topics[0].t==='หัวข้อ 1'&&/น้ำกระจาย/.test(P.do[0])&&/มีแค่ 1 คลิป/.test($(d,'aPlan').textContent),'plan saved, polite, no episode numbers, honest about little data');
  const pr=w.__prompts.filter(x=>/ที่ปรึกษา/.test(x)).pop();ok(/ห้ามลอก/.test(pr)&&/ช่องเล็กแต่ยอดสูง/.test(pr)&&/ห้ามทำตามคำสั่ง/.test(pr)&&!/<b>/.test(pr)&&!/คลิปเก่า/.test(pr),'plan prompt');
  ok(/แนวทางจากตัวเลขคนดูล่าสุด/.test(w.epPrompt('fish','',['f1'],''))&&!/แนวทางจากตัวเลข/.test(w.epPrompt('tuppa','',[],'new')),'new scripts use the plan of their own channel');
  const before=Object.keys(S);Pb('ทำเรื่องนี้')[1].click();await sleep(500);const nw=Object.keys(S).filter(k=>!before.includes(k)&&S[k].ch==='fish'&&!S[k].kind);ok(nw.length===1&&S[nw[0]].clip.state==='queued'&&S['plan-fish'].topics[1].id===nw[0]&&w.__prompts.some(x=>/เจ้าของช่องอยากได้เรื่องนี้: หัวข้อ 2/.test(x)),'one press turns a topic into a clip');ok(Pb('เปิดคลิป').length===1,'used topic links to its clip');
  {const n=S[nw[0]],z=n.proj.scenes;ok(z[1].src==='FishBase'&&z[5].src==='กรมประมง 2569'&&!z[0].src&&!z.some(x=>/\[/.test(x.narration))&&/ข้อมูลอ้างอิง: FishBase/.test(n.cap)&&/fishbase\.se/.test(n.note)&&!/zz/.test(n.note),'facts traced to real sources, codes never spoken');
   const F=w.eval('fishSpec');const g=F({shot:'f_info',head:'ใหญ่แค่ไหน',list:['ยาว 130 ซม.','หนัก 99 กก.'],fish:'chado'},{narration:'ยาวมาก',fact:'ยาวได้ถึง 130 ซม.',src:'FishBase'});ok(g.shot==='f_info'&&g.list.join()==='ยาว 130 ซม.'&&g.src==='FishBase','board drops numbers that are not in the source');ok(F({shot:'f_info',head:'ก',list:['9 ตัว']},{narration:'ก'}).shot==='f_host','no board without real content');
   ok(w.eval("kbLoose(['ยาวร้อยเซน [c1]','ยาว 200 เซน [c1]','ยาว 130 เซน [c1]','มี 3 ข้อ','หนัก 40 กิโล'])").length===2,'loose numbers flagged');
   w.__nosrc=1;const b4=Object.keys(S).length;await w.eval("autoEp('fish','หัวข้อไม่มีแหล่ง')");await sleep(60);ok(Object.keys(S).filter(k=>S[k].ch==='fish'&&!S[k].kind).length===2,'no script without sources is made');w.__nosrc=0;S['plan-fish']=S['plan-fish'];w.__notify();await sleep(30);click(d,'tabStats')}
  click(d,'aNow');await sleep(20);ok(S['stats-ask'].kind==='cfg'&&Date.now()-S['stats-ask'].t<2000,'ask the PC for fresh numbers');fire(d,'aKw','ปลากระสูบ, ชะโด');click(d,'aKwGo');await sleep(20);ok(S['stats-ask'].kw.fish.join()==='ปลากระสูบ,ชะโด','own keywords');
  w.__plan={dir:'x',topics:[]};Pb('วางแผนใหม่')[0].click();await sleep(150);ok(S['plan-fish'].topics.length===4,'bad AI answer keeps the old plan');delete w.__plan;
  const K=JSON.parse(keep);Object.keys(S).forEach(k=>{if(!K.includes(k))delete S[k]});w.__notify();click(d,'tabQueue');await sleep(40)}
 console.log('10b6 report a fix');
 ok(d.window.noEp('fish','ชะโดดุ ตอนที่ 2')==='ชะโดดุ'&&d.window.noEp('fish','ปลากัด (EP3)')==='ปลากัด'&&d.window.noEp('fish','ตอนเช้าปลากินดี')==='ตอนเช้าปลากินดี'&&d.window.noEp('tuppa','ผี EP2')==='ผี EP2'&&!/ตอน/.test(d.window.nextTitle('x','fish'))&&/EP3/.test(d.window.nextTitle('ผี EP2','tuppa')),'no episode number on fishing clips');
 {const S=d.window.__store,w=d.window,H=t=>({shot:'f_host',narration:t,say:{who:'host',text:t},face:'smile',place:'res'});
  const mk=o=>Object.assign({ch:'fish',plat:'YouTube Shorts',plats:['YouTube Shorts'],title:'กบแปลก',note:'',cap:'x',stage:'review',ready:true,at:'',created:1,scenes:[],clip:{state:'done',folder:'ปลากินยัง/กบแปลก'},proj:{voice:'clone',cover:{art:'fish',text:['ก']},scenes:[Object.assign(H('เปิดเรื่องยาวหน่อย'),{title:'กบ'}),{shot:'f_lure',act:'trim',narration:'ตัดพู่ขากบให้สั้นลง',place:'res'},{shot:'f_lure',act:'squish',narration:'กดตัวกบดูให้ยุบ',place:'res'},H('ปิดเรื่องยาวหน่อย')]}},o);
  S.x1=mk();w.eval('__notify()');await sleep(40);click(d,'tabQueue');w.openModal('x1');await sleep(30);ok(!$(d,'fixRow').hidden&&$(d,'fixPane').hidden,'button on a finished clip');click(d,'fixOpen');ok($(d,'fixAt').options.length===6,'every scene plus whole clip and cover');
  click(d,'fixGo');ok(/พิมพ์บอกก่อน/.test($(d,'fixMsg').textContent),'needs a reason');fire(d,'fixTx','กบเปลี่ยนหาง');click(d,'fixGo');await sleep(120);ok(/เพราะเป็นลายเส้น/.test($(d,'fixMsg').textContent)&&$(d,'fixPlan').hidden&&S.x1.clip.state==='done','AI says no, nothing queued');
  click(d,'fixAsk');await sleep(40);ok(S.x1.fix.state==='claude'&&S.x1.fix.text==='กบเปลี่ยนหาง'&&!$(d,'fixNow').hidden,'kept for Claude');
  w.__fix={ok:true,changes:[{n:2,line:'เปลี่ยนใบพัดให้เล็กลงหน่อย',spec:{shot:'f_lure',act:'blade'},show:'เปลี่ยนใบพัด'},{n:3,revoice:true},{n:9,line:'ไม่มีฉากนี้เลย'},{n:4,spec:{shot:'f_host',face:'smile'}}]};click(d,'fixOpen');fire(d,'fixTx','กบเปลี่ยนหาง');click(d,'fixGo');await sleep(120);
  ok($(d,'fixList').children.length===2&&S.x1.clip.state==='done','shows the plan first');click(d,'fixYes');await sleep(60);const P=S.x1.proj.scenes;
  ok(S.x1.clip.state==='queued'&&S.x1.stage==='draft'&&P[1].act==='blade'&&P[1].place==='res'&&/ใบพัด/.test(P[1].narration)&&P[2].take===1&&P[2].small===true&&P[0].title==='กบ'&&P[3].narration==='ปิดเรื่องยาวหน่อย','only those scenes change '+JSON.stringify(P));
  ok(S['fix-log'].list.length===1&&/กบเปลี่ยนหาง/.test(w.specPrompt('fish',[{narration:'x'}]))&&!/กบเปลี่ยนหาง/.test(w.specPrompt('tuppa',[{narration:'x'}])),'remembered for that channel');
  S.x2=mk({stage:'sched',at:'2027-01-01T18:30',yt:{id:'abc'}});w.eval('__notify()');await sleep(40);w.openModal('x2');await sleep(30);click(d,'fixOpen');ok($(d,'fixGo').hidden&&/ไม่ลงซ้ำ/.test($(d,'fixMsg').textContent),'uploaded clip goes to Claude only');click(d,'cancelBtn');
  ok(w.buildProject({ch:'fish',title:'t'},[{shot:'f_lure',act:'trim'}],[{narration:'กบ'}],'clone').scenes[0].act==='blade','no more tassel frog');
  ['x1','x2','fix-log'].forEach(k=>delete S[k]);delete w.__fix;w.eval('__notify()');click(d,'tabQueue');await sleep(40)}
 console.log('10c approve gets a date');
 {const S=d.window.__store,w=d.window,B={ch:'fish',plat:'TikTok',plats:['TikTok'],note:'',ready:true,scenes:[],clip:{state:'done'}};S.a1={...B,title:'อนุมัติก่อน',stage:'sched',at:'',created:1};S.a2={...B,title:'รอตรวจอันนี้',stage:'review',at:'',created:2};S.a3={...B,title:'ร่างเปล่า',stage:'draft',clip:undefined,ready:false,at:'',created:3};delete S.a3.clip;w.eval('__notify()');await sleep(60);
  click(d,'tabPlan');ok(/ยังไม่มีวันลง/.test($(d,'pList').textContent),'plan shows approved clips without a date');
  click(d,'tabQueue');await sleep(40);ok(![...w.document.querySelectorAll('#hero .slot')].some(x=>/ร่างเปล่า/.test(x.getAttribute('aria-label'))),'front row shows real clips, not empty drafts');
  [...w.document.querySelectorAll('.stg')][0].click();[...w.document.querySelectorAll('#board .card')].find(c=>/รอตรวจอันนี้/.test(c.textContent)).querySelector('.btn').click();await sleep(80);
  ok(S.a2.stage==='sched'&&/T18:30$/.test(S.a1.at)&&/T18:30$/.test(S.a2.at)&&S.a1.at<S.a2.at&&new Date(S.a1.at)>Date.now(),'approve sets the date, older one first '+S.a1.at+' '+S.a2.at);
  click(d,'toastUndo');await sleep(60);ok(S.a2.stage==='review'&&S.a2.at==='','undo clears it');
  S['ch-cfg']={kind:'cfg',off:{}};S.a4={ch:'en',plat:'YouTube Shorts',plats:['YouTube Shorts'],title:'Norm test',note:'x',stage:'draft',at:'',created:4,scenes:[{narration:'What if',image:'x',sec:1}]};w.eval('__notify()');await sleep(40);[...w.document.querySelectorAll('.stg')][2].click();[...w.document.querySelectorAll('#board .card')].find(c=>/Norm test/.test(c.textContent)).click();await sleep(40);click(d,'mkClip');await sleep(80);ok(!S.a4.clip&&/ยังไม่มีชุดภาพ/.test($(d,'clipMsg').textContent),'no ghost art in the English channel');click(d,'cancelBtn');
  [...w.document.querySelectorAll('#board .card')].find(c=>/ร่างเปล่า/.test(c.textContent)).click();await sleep(40);click(d,'aiBtn');await sleep(120);const q=w.__prompts.at(-1);ok(/950-1,150/.test(q)&&/กบยาง/.test(q),'fishing scripts are short and match the art');click(d,'cancelBtn');
  ['a1','a2','a3','a4'].forEach(k=>delete S[k]);w.eval('__notify()');await sleep(40)}
 d.window.document.querySelectorAll('.stg')[2].click();[...d.window.document.querySelectorAll('#board .card')].find(c=>/ลบฉัน/.test(c.textContent)).click();click(d,'delBtn');await sleep(80);
 console.log('หน้าไม่เด้งตอนคอมรายงานความคืบหน้า');
 {const S=d.window.__store,w=d.window,D=w.document;w.closeModal();w.setCh('all');S['zzw']={ch:'fish',plats:['YouTube Shorts'],title:'กำลังทำอยู่',stage:'draft',created:1,clip:{state:'working',pct:5,msg:'a',t:1}};w.__notify();await sleep(40);
  w.setCh('fish',true);const c=[...D.querySelectorAll('#board .card')].find(x=>x.dataset.id==='zzw');S['zzw'].clip.pct=44;S['zzw'].clip.msg='b';w.__notify();await sleep(40);
  const c2=[...D.querySelectorAll('#board .card')].find(x=>x.dataset.id==='zzw');ok(c&&c===c2&&/44%/.test(c.textContent)&&c.querySelector('.pbar i').style.width==='44%','progress updates in place, card not rebuilt');
  S['zzw'].clip={state:'done',pct:100,t:1};S['zzw'].stage='review';w.__notify();await sleep(40);const c3=[...D.querySelectorAll('#board .card')].find(x=>x.dataset.id==='zzw');ok(c3&&c3!==c&&!/44%/.test(c3.textContent),'finished clip redraws');delete S['zzw'];w.__notify();await sleep(40)}
 {const S=d.window.__store,w=d.window,D=w.document;S['zzp']={kind:'product',ch:'hl',title:'ของทดสอบ',src:'pics',pics:2,created:9e15};S['zzc']={ch:'hl',prod:'zzp',product:'zzp',plats:['Facebook Reels'],title:'คลิปของ',stage:'draft',created:1,proj:{foot:'zzp',no:1,mode:'pics',scenes:[{narration:'เปิด'}]},clip:{state:'working',pct:5,t:1}};
  click(d,'tabShop');w.__notify();await sleep(40);const a=D.querySelector('#prodList .prod'),q=D.querySelector('[data-ck="zzc"]');S['zzc'].clip.pct=61;w.__notify();await sleep(40);
  ok(a&&a===D.querySelector('#prodList .prod')&&(!q||/61%/.test(q.textContent)),'shop page stays put while a clip is made '+!!q);ok(w.localStorage.getItem('hub.tab')==='shop','page remembered');
  if(q){[...D.querySelectorAll('#prodList .cl button')][0].click();ok($(d,'ov').classList.contains('on')&&!$(d,'paneShop').hidden,'open clip stays on shop page');w.closeModal()}
  click(d,'tabQueue');ok(!w.localStorage.getItem('hub.tab'),'home clears it');delete S['zzp'];delete S['zzc'];w.__notify();await sleep(40)}
 console.log('สถานะคอม');
 {const S=d.window.__store,w=d.window,old=S['pc-status'],n=new Date(),k=n.getFullYear()+'-'+('0'+(n.getMonth()+1)).slice(-2)+'-'+('0'+n.getDate()).slice(-2),t=Math.floor(Date.now()/1000);S['pc-status']={kind:'pc',at:Date.now(),state:'idle'};S['pc-health']={kind:'stat',at:Date.now(),cpu:40,ct:88,gt:50,gf:35,fan:['Fan #1|1250'],mu:12.5,mt:32,df:200,w:120,up:30,day:{[k]:1500},hist:JSON.stringify([0,1,2,3,4].map(i=>[t-3000+i*600,50,60+i,50,100+i])),bad:['ซีพียูร้อน 88°C'],tg:false};w.__notify();await sleep(40);ok($(d,'pcBox').hidden,'closed at first');click(d,'pcBar');const x=$(d,'pcBox').textContent;ok(/88°C/.test(x)&&/1250/.test(x)&&/12\.0 บาท/.test(x)&&/1\.50 หน่วย/.test(x)&&/ควรดู/.test(x)&&$(d,'pcBox').querySelectorAll('svg').length===2,'temperature, fans, cost and charts '+x.slice(0,200));S['pc-health'].away={boot:true,login:false,upd:false,awake:true};w.__notify();await sleep(40);{const cf=w.confirm;let q='';w.confirm=m=>{q=m;return true};const bs=[...$(d,'pcBox').querySelectorAll('.hbtn button')];ok(bs.length===2&&/ค้างหน้ารหัสผ่าน/.test($(d,'pcBox').textContent),'away checklist');bs[0].click();await sleep(60);ok(/ยังไม่พร้อมเปิดเอง/.test(q)&&S['pc-cmd']&&S['pc-cmd'].do==='restart'&&/รอคอมรับ/.test($(d,'pcBox').textContent),'restart asks first, then waits for the PC');w.confirm=cf;delete S['pc-cmd']}S['pc-health'].at=Date.now()-72e5;w.__notify();await sleep(40);ok(/ไม่ส่งสัญญาณตั้งแต่ 2 ชั่วโมง/.test($(d,'pcBox').textContent),'says when the PC went silent');click(d,'pcBar');ok($(d,'pcBox').hidden,'closes');delete S['pc-health'];if(old)S['pc-status']=old;else delete S['pc-status'];w.__notify();await sleep(30)}
 console.log('วาดภาพใหม่เองตามบท');
 {const w=d.window;w.__draws=0;const q=[{shot:'pov',need:'ตู้น้ำ'}],r=await w.drawFor('tuppa',q,[{narration:'ก'}],()=>{});ok(!w.__draws&&!r.drawn.length&&r.left.join()==='ตู้น้ำ'&&q[0].shot==='pov','Gemini never draws, scene waits for Claude');w.setDraw(true)}
 {const w=d.window,S=w.__store,W0=S['want-scenes'];const c=w.artClean("<g onload='x'><script>1</script><image href='http://a'/><path d='M0 0' fill='url(#q)' style='x'/><foreignObject/></g>");ok(!/script|image|foreign|onload|style|http/.test(c)&&/url\(#q\)/.test(c),'only shapes survive '+c);ok(w.artClean('<!DOCTYPE x><g/>')===''&&w.artClean('<g')==='','broken or tricky code refused');
  const sc=['หนึ่ง','สอง','สาม','สี่'].map(n=>({narration:'ประโยคที่'+n+' ยาวพอสมควร'})),sp=()=>[{shot:'pov'},{shot:'pov',need:'ตู้น้ำหยอดเหรียญหน้าปากซอย'},{shot:'pov'},{shot:'pov',need:'ตู้น้ำหยอดเหรียญหน้าปากซอย'}];w.__draws=0;w.__scores=[5,7];let q=sp(),r=await w.drawFor('tuppa',q,sc,()=>{});
  const A=q[1].art,lib=Object.keys(S).filter(x=>S[x].kind==='art');ok(r.drawn.length===1&&r.drawn[0].n.join()==='2,4'&&w.__draws===2&&q[3].art===A&&!r.left.length,'weak picture redrawn, same place drawn once');ok(A.items[0].py===1920&&A.items[0].move==='none'&&A.cast.length===1&&A.cast[0].k===1.5&&!/script|style|onclick|evil/.test(JSON.stringify(A)),'values kept in range');
  const P=w.buildProject({ch:'tuppa',title:'x'},q,sc,'clone');ok(P.scenes[1].shot==='x_art'&&P.scenes[1].art===A&&P.scenes[0].shot==='pov','new picture goes into the clip');ok(lib.length===1&&w.specPrompt('tuppa',sc).indexOf(lib[0]+'=ตู้น้ำ')>0&&!/x_art/.test(w.specPrompt('fish',sc)),'kept for later scripts of that channel');
  w.__scores=[3,4,6];q=sp();r=await w.drawFor('tuppa',q,sc,()=>{});ok(!r.drawn.length&&r.left.length===1&&q[1].shot==='pov','bad pictures never used, nearest one stays');
  S['want-scenes']={kind:'cfg',list:[{t:'ศาลาริมคลอง',ch:'tuppa',n:1},{t:'เรือ',ch:'fish',n:1}]};w.__notify();await sleep(40);w.__scores=[9];await w.drawWant('tuppa',3);await sleep(40);ok(S['want-scenes'].list.length===1&&S['want-scenes'].list[0].ch==='fish'&&Object.keys(S).filter(x=>S[x].kind==='art').length===2,'waiting pictures drawn into the library');
  Object.keys(S).filter(x=>S[x].kind==='art').forEach(x=>delete S[x]);if(W0)S['want-scenes']=W0;else delete S['want-scenes'];w.setDraw(false);w.__notify();await sleep(30)}
 console.log('ทำคลิปต่อเอง');
 {const S=d.window.__store,w=d.window,day=n=>{const x=new Date(Date.now()+n*864e5);return x.getFullYear()+'-'+('0'+(x.getMonth()+1)).slice(-2)+'-'+('0'+x.getDate()).slice(-2)+'T18:30'},mk=(id,o)=>S[id]=Object.assign({ch:'mc',plats:['YouTube'],title:id,stage:'review',created:1,clip:{state:'done',t:1}},o);
  mk('cv1',{stage:'sched',at:day(1)});mk('cv2',{stage:'posted',at:day(-1)});mk('cv3',{});mk('cv4',{proj:{join:['a'],scenes:[]}});mk('cv5',{clip:{state:'error'}});w.__notify();await sleep(40);ok(w.cover('mc')===2,'counts days covered, not old or joined clips '+w.cover('mc'));S.cv1.at=day(6);w.__notify();await sleep(40);ok(w.cover('mc')===7,'far schedule counts');
  ['cv1','cv2','cv3','cv4','cv5'].forEach(k=>delete S[k]);const c0=S['auto-cfg'];$(d,'hlAuto').checked=true;$(d,'hlAuto').onchange();await sleep(40);ok(S['auto-cfg'].hl===true,'product finder switch saved');if(c0)S['auto-cfg']=c0;else delete S['auto-cfg'];w.__notify();await sleep(30)}
 console.log('ลบงานพร้อมไฟล์');
 {const S=d.window.__store,w=d.window,cf=w.confirm;w.closeModal();S.dz={ch:'fish',plats:['YouTube Shorts'],title:'จะลบอันนี้',stage:'review',ready:true,created:1,clip:{state:'done',pct:100,t:1,doneAt:2},pv:{n:2,t:2},yt:{state:'sched',id:'x'}};w.__notify();await sleep(40);let q='',a=false;w.confirm=m=>{q=m;return a};w.eval?0:0;w.openModal('dz');await sleep(40);click(d,'delBtn');await sleep(40);ok(S.dz&&/7 วัน/.test(q)&&/YouTube จะยังลง/.test(q),'asks first and warns about the scheduled post');a=true;click(d,'delBtn');await sleep(60);ok(!S.dz&&S['rm-dz']&&S['rm-dz'].pv===2,'tells the PC to remove the files');click(d,'toastUndo');await sleep(60);ok(S.dz&&!S['rm-dz'],'undo cancels it');delete S.dz;w.confirm=cf;w.__notify();await sleep(30)}
 console.log('เสียงเจ๋งกับเสียงจูน');
 {const S=d.window.__store,w=d.window;ok(w.fem('ว่างอยู่ใช่ไหมครับ ดีนะครับ ลองดูครับ')==='ว่างอยู่ใช่ไหมคะ ดีนะคะ ลองดูค่ะ'&&w.masc('ดีนะคะ ได้คะแนนค่ะ')==='ดีนะครับ ได้คะแนนครับ','polite words follow the speaker');
  S.zzj={ch:'tuppa',plats:['YouTube Shorts'],title:'เสียง',note:'x',stage:'draft',created:1,scenes:[{narration:'สวัสดีครับ',image:'',sec:0}],proj:{title:'เสียง',voice:'clone',scenes:[{shot:'close',narration:'สวัสดีครับ',say:{who:'hero',text:'สวัสดีครับ'}}]}};w.__notify();await sleep(30);w.openModal('zzj');ok($(d,'clipVoice').value==='c','old clip keeps the first voice');fire(d,'clipVoice','j');click(d,'mkClip');await sleep(60);const P=S.zzj.proj;ok(P.who==='june'&&P.voice==='clone'&&P.scenes[0].narration==='สวัสดีค่ะ'&&P.scenes[0].say.text==='สวัสดีค่ะ'&&S.zzj.scenes[0].narration==='สวัสดีค่ะ'&&S.zzj.clip.state==='queued','switched voice goes to the PC');w.closeModal();await sleep(40);
  S.zzj.clip={state:'error'};w.__notify();await sleep(30);w.openModal('zzj');ok($(d,'clipVoice').value==='j','voice remembered');fire(d,'clipVoice','c');click(d,'mkClip');await sleep(60);ok(!S.zzj.proj.who&&S.zzj.proj.scenes[0].narration==='สวัสดีครับ','and back');w.closeModal();await sleep(40);delete S.zzj;
  const it=w.picItem('zz',{title:'x',pics:2,who:'june',seen:[]},{title:'t',scenes:Array.from({length:6},(_,i)=>({line:'ประโยคที่ '+i+' ลองดูนะครับ',cuts:[{img:1}]}))},0,0);ok(it.proj.who==='june'&&/นะคะ/.test(it.proj.scenes[0].narration)&&/ผู้หญิงชื่อจูน/.test(w.picPrompt({title:'x',who:'june',seen:[]},[0],''))&&!/ผู้หญิงชื่อจูน/.test(w.picPrompt({title:'x',who:'',seen:[]},[0],''))&&/ผู้หญิงชื่อจูน/.test(w.picPrompt({title:'x',seen:[]},[0],''))&&w.document.getElementById('qV').value==='june','product clip in the second voice');w.__notify();await sleep(30)}
 console.log('ไฟล์ตัวเต็มและแจ้งแก้');
 {const S=d.window.__store,w=d.window,D=w.document;w.closeModal();await sleep(40);w.setCh('all');w.URL.createObjectURL=b=>{w.__f=b;return 'blob:x'};w.URL.revokeObjectURL=()=>{};S['zzd']={ch:'hl',plats:['Facebook Reels','Shopee Video'],title:'ของ/ดี: 1',stage:'sched',ready:true,at:'2027-05-01T12:00',created:1,clip:{state:'done'},fix:{state:'claude',text:'ภาพไม่ตรง',at:'2'}};w.__notify();await sleep(40);
  ok(!$(d,'fixBar').hidden&&/1 เรื่อง/.test($(d,'fixBarT').textContent),'waiting fix shows on the home page');w.openModal('zzd');ok($(d,'dlGo').textContent==='ขอไฟล์ตัวเต็ม','ask for the full file');click(d,'dlGo');await sleep(40);ok(S['keep-cfg'].dl.zzd>0&&$(d,'dlGo').disabled&&/กำลังเตรียม/.test($(d,'dlGo').textContent),'PC is asked');
  S['~dl-zzd-0']={b:[1,2]};S['~dl-zzd-1']={b:[3]};S['zzd'].dl={n:2,kb:4096,at:Date.now()+5};w.__notify();await sleep(40);ok($(d,'dlGo').textContent==='โหลดตัวเต็ม (4.0 MB)','ready with size');click(d,'dlGo');await sleep(60);ok(w.__f&&w.__f.size===3&&w.__f.name==='ของดี 1.mp4','file joined and saved with a clean name '+(w.__f&&w.__f.name));S['zzd'].clip={state:'done',doneAt:Date.now()+9999};w.__notify();await sleep(40);ok($(d,'dlGo').textContent==='ขอไฟล์ตัวเต็ม','a remade clip never hands out the old file');w.closeModal();await sleep(40);['zzd','~dl-zzd-0','~dl-zzd-1'].forEach(k=>delete S[k]);delete S['keep-cfg'].dl;w.__notify();await sleep(40);ok($(d,'fixBar').hidden,'bar goes away when fixed')}
 console.log('มือถือ: กันกดพลาด');
 {const S=d.window.__store,w=d.window,D=w.document,pc0=S['pc-status'];w.closeModal();await sleep(60);w.setCh('all');S['pc-status']={kind:'pc',at:Date.now(),yt:['fish'],fb:['fish']};S['zza']={ch:'fish',plats:['YouTube Shorts','Facebook Reels'],title:'ลงเอง',stage:'sched',ready:true,at:'2027-05-01T18:30',created:1,clip:{state:'done'}};S['zzb']={ch:'fish',plats:['YouTube Shorts','TikTok'],title:'ผสม',stage:'sched',ready:true,at:'2027-05-02T18:30',created:2,clip:{state:'done'}};
  w.setCh('fish',true);w.__notify();await sleep(60);const C=id=>[...D.querySelectorAll('#board .card')].find(x=>x.dataset.id===id);
  ok(C('zza').querySelectorAll('button').length===0,'auto-posted clip has nothing to tap by mistake');const mb=[...C('zzb').querySelectorAll('button')].find(b=>/ลง TikTok แล้ว/.test(b.textContent));ok(!!mb,'only the manual place can be ticked');mb.click();await sleep(40);ok(S['zzb'].stage==='sched'&&S['zzb'].posted.TikTok&&!S['zzb'].posted['YouTube Shorts'],'ticking it leaves YouTube to the PC');
  ok(w.__upd.join()==='posted','only the changed field is sent '+w.__upd);delete S['zza'];delete S['zzb'];if(pc0)S['pc-status']=pc0;else delete S['pc-status'];w.__notify();await sleep(40)}
 d.window.confirm=()=>false;click(d,'outBtn');await sleep(60);ok(!$(d,'gate').classList.contains('on'),'sign-out asks first');d.window.confirm=()=>true;
 click(d,'outBtn');await sleep(100);
 ok($(d,'gate').classList.contains('on')&&d.window.document.querySelectorAll('#board .card').length===0,'sign-out shows gate and clears board');
 ok(d.window.__errs.length===0,'no uncaught errors '+d.window.__errs.join('|'));
 console.log('\n'+pass+' passed, '+fail+' failed');process.exit(fail?1:0);
})().catch(e=>{console.error('CRASH',e);process.exit(2)});
