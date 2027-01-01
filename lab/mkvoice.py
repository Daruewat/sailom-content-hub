"""ใบสั่งอัดเสียง: mkvoice.py ep4 -> อ่าน L (และ DESC ตัวละครใหม่ ถ้ามี) จาก ep4v.py เขียน /mnt/user-data/outputs/pcs/im-ep4-*.json และ /tmp/g3/ep4_ids.json
ต้องมี ref_93769870ef.wav กับ ref_249f474745.wav ดึงจากคอมก่อน (ห้ามเอาขึ้น repo)"""
import json,sys,copy,importlib
sys.path[:0]=['/tmp/g3','/home/claude/sailom-content-hub/studio'];import clone_cpu as c
E=sys.argv[1];m=importlib.import_module(E+'v');L=m.L;v=json.load(open('/tmp/g3/v7.json'));TP=json.load(open('/tmp/g3/voice_tpl.json'))
B={k:x for k,x in v['a']['scenes'][1].items() if k not in('narration','style','cast','desc','read','take')};D={s['cast']:s['desc'] for s in v['a']['scenes'] if s.get('cast')};D.update(getattr(m,'DESC',{}))
for k,w,t,s in L: assert w in('ton','pa') or w in D,('ไม่รู้จักเสียง',w)
O='/mnt/user-data/outputs/pcs/';R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';I={};out=[]
def job(q,l,fem):
    o=copy.deepcopy(TP['f' if fem else 'm']);o['id']=f'im-{E}-{q}';F=o['fields'];p=F['proj'];p['title']=F['title']=f'เสียง{getattr(m,"CH","ป้าแจ๋ว")} {E} ชุด {q} (ลบได้)'
    p['scenes']=[{**B,'narration':t,'style':s,'fine':24,**({'cast':w,'desc':D[w]} if w in D else {}),**({'take':m.TAKE[k]} if k in getattr(m,'TAKE',{}) else {})} for k,w,t,s in l]
    F['note']='\n'.join(x[2] for x in l);F['arc']=True;F['clip']={**F['clip'],'state':'queued','t':2000+len(out)}
    json.dump({'ops':[o]},open(O+o['id']+'.json','w'),ensure_ascii=False);I.update(zip([x[0] for x in l],c.ids(p['scenes'],R+('ref_249f474745.wav' if fem else 'ref_93769870ef.wav'))));out.append(o['id'])
M=[x for x in L if x[1]!='pa'];P=[x for x in L if x[1]=='pa']
for n in range(0,len(M),12): job('m'+str(n//12),M[n:n+12],False)
for n in range(0,len(P),12): job('f'+str(n//12),P[n:n+12],True)
json.dump(I,open(f'/tmp/g3/{E}_ids.json','w'));print(len(L),'ประโยค',out);print(json.dumps([dict(stagedPath=O+i+'.json',devicePath='C:\\Users\\darue\\Downloads\\SailomClip\\inbox\\v2\\'+i+'.json') for i in out]))
