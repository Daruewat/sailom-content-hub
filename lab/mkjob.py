"""ใบสั่งวาด: mkjob.py ep4 [ฉากที่ใช้ VE คั่นด้วยจุลภาค] -> /mnt/user-data/outputs/pcs/g3/job.json และไฟล์ฉากที่ต้องส่งลง gpu3d"""
import json,sys,shutil,os,glob
E=sys.argv[1];D=json.load(open(f'/tmp/g3/{E}c_dur.json'));O=json.load(open(f'/tmp/g3/{E}c.json'))['order'];ve=[x for x in (sys.argv[2] if len(sys.argv)>2 else '').split(',') if x]
WIDE=E.startswith('lr')   # ช่องกฎข้อสุดท้าย แนวนอน 12 ภาพต่อวินาที
if WIDE: J={'id':'kot-'+E,'mod':E,'w':1280,'h':720,'sp':14,'fps':12,'scenes':[{'k':k,'n':(D[k][0]+1)//2,'e':D[k][1][::2]} for k in O]}
else: J={'id':'pajaew-'+E,'mod':E,'w':1080,'h':1920,'sp':14,'fps':24,'ve':{k:round(D[k][3],2) for k in ve},'scenes':[{'k':k,'n':D[k][0],'e':D[k][1]} for k in O]}
G='/mnt/user-data/outputs/pcs/g3/';os.makedirs(G,exist_ok=True);json.dump(J,open(G+'job.json','w'));F=['t3.py','cast3.py','sc.py','rend.py','ep2.py','ep3.py','ferry.py','lr1.py']+[f'{E}.py']
F=list(dict.fromkeys(F+[os.path.basename(x) for x in glob.glob('/tmp/g3/ep[0-9]*.py') if os.path.basename(x)[2:-3].isdigit()]))
for f in F: shutil.copy('/tmp/g3/'+f,G+f)
n=sum(s['n'] for s in J['scenes']);print(n,'ภาพ',round(n/J['fps'],1),'วินาที ราว',round(n*(3.6 if WIDE else 6.8)/3600,1),'ชั่วโมง');P='C:\\Users\\darue\\Downloads\\SailomClip\\gpu3d\\'
print('1) ',json.dumps([dict(stagedPath=G+f,devicePath=P+f) for f in F]));print('2) ',json.dumps([dict(stagedPath=G+'job.json',devicePath=P+'job.json')]))
