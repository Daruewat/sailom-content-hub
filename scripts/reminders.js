// รันโดย GitHub Actions ทุก 5 นาที: อ่านงานจาก Firestore แล้วส่งเทเลแกรม
const {plan}=require('./plan');
const URL_='https://daruewat.github.io/sailom-content-hub/';
async function tg(text){
  const r=await fetch(`https://api.telegram.org/bot${process.env.TG_TOKEN}/sendMessage`,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({chat_id:process.env.TG_CHAT,text,disable_web_page_preview:true})});
  if(!r.ok)throw new Error('telegram '+r.status+' '+(await r.text()).slice(0,200));
}
(async()=>{
  for(const k of ['TG_TOKEN','TG_CHAT'])if(!process.env[k]){console.error('ยังไม่ได้ตั้ง secret '+k);process.exit(1)}
  if(process.env.TEST==='true'){await tg('✅ เทเลแกรมเชื่อมกับ Content Hub แล้ว\nจากนี้จะแจ้งเตือนก่อนถึงเวลาโพสต์ 30 นาที ตอนถึงเวลา และสรุปงานวันนี้ตอน 08:00');console.log('sent test');return}
  if(!process.env.FIREBASE_SA){console.error('ยังไม่ได้ตั้ง secret FIREBASE_SA');process.exit(1)}
  const admin=require('firebase-admin');
  admin.initializeApp({credential:admin.credential.cert(JSON.parse(process.env.FIREBASE_SA))});
  const db=admin.firestore();
  const snap=await db.collection('items').get();const items={};snap.forEach(d=>items[d.id]=d.data());
  const sref=db.collection('bot').doc('state');const state=(await sref.get()).data()||{};
  const {msgs,updates,digest}=plan(items,Date.now(),state,URL_);
  for(const m of msgs)await tg(m);
  for(const [id,f] of updates){const cur=items[id].notified||{};await db.collection('items').doc(id).set({notified:Object.assign({},cur,f)},{merge:true})}
  if(digest)await sref.set({lastDigest:digest},{merge:true});
  console.log('items',Object.keys(items).length,'sent',msgs.length);
})().catch(e=>{console.error(e.message);process.exit(1)});
