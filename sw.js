/* รับของที่แชร์จากแอปอื่นในมือถือ (รูปกับลิงก์สินค้า) พักไว้ในเครื่องนี้แล้วเปิดหน้าสินค้า ไม่แตะคำขออื่นและไม่เก็บหน้าเว็บไว้ใช้ซ้ำ */
self.addEventListener('install',function(){self.skipWaiting()});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
self.addEventListener('fetch',function(e){
  var u=new URL(e.request.url),home=self.registration.scope;
  if(e.request.method!=='POST'||u.href.split('?')[0]!==home+'share')return;
  e.respondWith((async function(){
    try{
      var f=await e.request.formData(),c=await caches.open('share'),t=Date.now(),n=0;
      var tx=['title','text','url'].map(function(k){return String(f.get(k)||'')}).join(' ').trim().slice(0,2000);
      if(tx)await c.put(home+'share-item/'+t+'-text',new Response(tx,{headers:{'content-type':'text/plain;charset=utf-8'}}));
      var L=f.getAll('pics');
      for(var i=0;i<L.length&&n<9;i++)if(L[i]&&/^image\/(png|jpeg|webp)$/.test(L[i].type)&&L[i].size<25e6){await c.put(home+'share-item/'+t+'-pic'+n,new Response(L[i],{headers:{'content-type':L[i].type}}));n++}
    }catch(x){}
    return Response.redirect(home+'?shared=1',303)})())});
