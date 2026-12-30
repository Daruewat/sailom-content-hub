import json,copy,sys
sys.path.insert(0,'/home/claude/sailom-content-hub/studio');import clone_cpu as c
v=json.load(open('/tmp/g3/v6.json'));B={k:x for k,x in v['a']['scenes'][6].items() if k not in('narration','style','cast','desc')};D={}
for s in v['a']['scenes']:
    if s.get('cast'): D[s['cast']]=s['desc']
D['mach']='A Thai woman, clear bright announcement machine voice, polite, female'
L=[('e1','lung','ประกาศ! ร้านป้าแจ๋ว รับสแกนจ่ายแล้ว ใครค้างอยู่ หมดข้ออ้างแล้วนะ','loud, proud announcement, natural'),
('e2','','ป้า สแกนแล้วนะ ห้าบาท','casual, sneaky, natural conversation'),
('e4','','ติ๊ง! เงินเข้าแล้ว ห้าบาท','imitating a machine, flat, playful'),
('e6','','เงินเข้าแล้ว ค่ะ','high falsetto, imitating a woman, playful'),
('e7','yai','สแกนกรรมเหรอ ยายเอาด้วย','excited, curious, natural'),
('e8','win','พี่โอนแล้วนะป้า ดูสลิปดิ','confident, casual, natural'),
('e10','waen','ป้าคะ ป้ายนี้ มันบัญชีไอ้ด่างค่ะ','innocent, curious, natural'),
('e11','mach','เงินเข้า ไอ้ด่าง ห้าพันบาทค่ะ','clear, cheerful announcement'),
('e13','','พี่ด่างครับ น้องขอยืมห้าร้อย','very polite, begging, soft')]
J=[('e3','','ไหน ลำโพงมันยังไม่ร้องเลย','suspicious, natural conversation'),('e5','','เครื่องป้า มันเสียงผู้หญิงย่ะ','deadpan, sarcastic, natural'),('e9','','นี่มันสลิปค่าข้าวมันไก่!','annoyed, loud, natural'),('e12','','ไอ้ด่าง!','shocked, shouting')]
def mk(t,LL,base):
    p=copy.deepcopy(base);p['title']=t;p['scenes']=[{**B,'narration':x,'style':st,'fine':24,**({'cast':ca,'desc':D[ca]} if ca else {})} for _,ca,x,st in LL];return p
A=mk('เสียงป้าแจ๋วตอน 2 ชาย (ลบได้)',L,v['a']);Q=mk('เสียงป้าแจ๋วตอน 2 หญิง (ลบได้)',J,v['b'])
json.dump(dict(a=A,b=Q,ka=[x[0] for x in L],kb=[x[0] for x in J]),open('/tmp/g3/v7.json','w'),ensure_ascii=False)
O='/mnt/user-data/outputs/pcs/'
for q,p in(('a',A),('b',Q)):
    j=json.load(open(O+f'im-v6{q}.json'));o=j['ops'][0];o['id']='im-v7'+q;F=o['fields'];F['title']=p['title'];F['note']='\n'.join(s['narration'] for s in p['scenes']);F['proj']=p;json.dump(j,open(O+f'im-v7{q}.json','w'),ensure_ascii=False)
R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';print(dict(zip([x[0] for x in L],c.ids(A['scenes'],R+'ref_93769870ef.wav'))),dict(zip([x[0] for x in J],c.ids(Q['scenes'],R+'ref_249f474745.wav'))),Q.get('who'))
