// อ่านข้อความจาก stdin ส่งคืน JSON array ของคำ (ตัดคำไทยด้วย Intl.Segmenter)
let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{
  const seg=new Intl.Segmenter('th',{granularity:'word'});
  console.log(JSON.stringify([...seg.segment(s)].map(x=>x.segment)));
});
