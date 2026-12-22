// ตรรกะแจ้งเตือน (ไม่ต่อเน็ต) — รับ items + เวลาปัจจุบัน คืนข้อความที่ต้องส่งและ flag ที่ต้องบันทึก
const CHN={tuppa:'เรื่องผีไทย',en:'English cartoon',hl:'ห้องเล็กเป๊ะ',fish:'ตกปลา'};
const MIN=60000;
function atMs(at){const m=/^(\d{4})-(\d\d)-(\d\d)T(\d\d):(\d\d)/.exec(at||'');if(!m)return NaN;return Date.parse(`${m[1]}-${m[2]}-${m[3]}T${m[4]}:${m[5]}:00+07:00`)}
function ict(ms){return new Date(ms+7*3600000)}
function dayKey(ms){const d=ict(ms);return d.toISOString().slice(0,10)}
function hhmm(ms){return ict(ms).toISOString().slice(11,16)}
function isReady(it){return it.ready===true||(it.ready===undefined&&it.stage!=='draft')}
function label(it){return `${CHN[it.ch]||it.ch} · ${(Array.isArray(it.plats)&&it.plats.length?it.plats.filter(p=>!(it.posted&&it.posted[p])):[it.plat||'']).join(' + ')}\n${it.title||''}`}
function plan(items,now,state,url){
  const msgs=[],updates=[];state=state||{};
  Object.keys(items).forEach(id=>{const it=items[id];
    if(it.kind||it.stage==='posted'||!it.at)return;const t=atMs(it.at);if(isNaN(t))return;
    const warn=isReady(it)?'':'\n⚠️ ยังไม่ได้ทำคลิป';
    const f=it.notified||{};
    if(now>=t-30*MIN&&now<t&&!f.n30){msgs.push(`⏰ อีก ${Math.max(1,Math.round((t-now)/MIN))} นาทีถึงเวลาโพสต์\n${label(it)}${warn}`);updates.push([id,{n30:true}])}
    else if(now>=t&&now<t+60*MIN&&!f.n0){msgs.push(`📣 ถึงเวลาโพสต์แล้ว\n${label(it)}${warn}\nโพสต์เสร็จแล้วไปติ๊กในเว็บ: ${url}`);updates.push([id,{n0:true,n30:true}])}
    else if(now>=t+60*MIN&&now<t+24*60*MIN&&!f.late){msgs.push(`⚠️ เลยเวลามาแล้ว ยังไม่ได้ติ๊กว่าโพสต์\n${label(it)}${warn}\n${url}`);updates.push([id,{late:true,n0:true,n30:true}])}
  });
  // สรุปเช้า 08:00 (เวลาไทย) วันละครั้ง
  let digest=null;const k=dayKey(now);
  if(ict(now).getUTCHours()>=8&&state.lastDigest!==k){
    const today=Object.keys(items).map(i=>items[i]).filter(it=>!it.kind&&it.at&&it.stage!=='posted'&&dayKey(atMs(it.at))===k).sort((a,b)=>atMs(a.at)-atMs(b.at));
    digest=k;if(today.length)msgs.unshift('☀️ วันนี้ต้องโพสต์ '+today.length+' งาน\n'+today.map(it=>`${it.at.slice(11,16)}  ${CHN[it.ch]||it.ch} · ${it.title}${isReady(it)?'':'  ⚠️ยังไม่ทำคลิป'}`).join('\n')+'\n'+url);
  }
  return {msgs,updates,digest};
}
module.exports={plan,atMs};
