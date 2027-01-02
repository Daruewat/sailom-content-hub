import json
from lr1v import L
T={k:t for k,_,t,_ in L};O=[x[0] for x in L]+['z1']
P={k:[.25,.45] for k in O}
# จังหวะเงียบ: ก่อนและหลังประโยคสำคัญ
P.update(a01=[1.2,.5],a02=[.3,.7],a03=[.2,.4],a04=[.4,3.4],b01=[.8,.4],b07=[.4,.7],b10=[.3,.7],b11=[.2,.9],b13=[.9,.9],b15=[.3,1.2],c03=[.3,.7],c05=[.3,.9],c07=[.3,1.4],c09=[.6,1.3],d01=[.9,.6],d02=[1.0,.6],d04=[.4,.9],d05=[.5,.5],d08=[.7,1.4],d09=[.5,.9],d10=[.3,1.1],e02=[.4,.9],e03=[.8,1.3],e04=[.5,.8],e05=[.3,1.0],e06=[.3,1.0],e07=[.4,1.3],e08=[.6,1.4],e09=[.9,.9],e10=[.4,1.2],e11=[.9,1.1],e12=[.3,.8],e14=[.7,.9],e16=[.4,.8],e17=[.7,1.6],f01=[.8,.5],f03=[.6,.9],f04=[.3,1.1],f05=[.9,.8],f07=[.5,2.0],f09=[.3,.8],f10=[.4,.7],f11=[.5,.9],f12=[.5,.8],f13=[.5,1.5],g01=[.5,.6],g02=[.4,.8],g03=[1.2,1.8],g04=[.5,.7],g05=[.7,.9],g06=[1.0,2.2],g07=[.6,.9],g09=[.4,1.1],g11=[.5,1.6],h01=[.6,.8],h02=[.4,.8],h03=[.4,1.3],h04=[.3,.9],h05=[.5,1.0],h06=[.6,.9],h07=[1.3,1.6],h08=[.6,2.2],i01=[1.2,.7],i03=[.5,.8],i05=[.5,.7],i06=[.6,.8],i07=[.6,1.8],i08=[.5,.9],i09=[.5,2.0],i10=[1.0,.6],i11=[.5,1.2],i12=[.5,1.0],i13=[.5,1.6])
S={} # ตัดบรรทัดตามเว้นวรรคเมื่อยาวเกิน 34 ตัวอักษร
def lines(t):
    w=t.split(' ');o=[''];
    for x in w:
        if o[-1] and len(o[-1])+len(x)+1>34: o.append(x)
        else: o[-1]=(o[-1]+' '+x).strip()
    return o
cap={}
for k in T:
    q=S.get(k,lines(T[k]));n=sum(map(len,q));a=0;c=[]
    for i,x in enumerate(q): b=a+len(x)/n;c.append([round(a,3),round(b,3) if i<len(q)-1 else 1.03,x]);a=b
    cap[k]=c
fx=dict(a04=[['heartbeat',.2],['stinger',2.0]],b11=[['creak',.1]],c07=[['whoosh',-.9]],d02=[['bell',.1]],d09=[['pop',.2]],d10=[['creak',.2]],e03=[['stinger',.5]],e04=[['heartbeat',.1]],e08=[['creak',.3]],e09=[['drone',.1]],e12=[['heartbeat',.1]],g03=[['stinger',.9]],g06=[['stinger',.8]],g08=[['splash',.2]],g09=[['splash',.5]],f02=[['knock',.5]],f06=[['steps',.4]],f07=[['steps',.6]],i01=[['steps',.5]],i07=[['drone',.1]])
rng=lambda a,b:[k for k in O if a<=k<=b]
mu={**{k:'tense' for k in rng('a01','a04')+rng('c06','c07')+rng('d08','e10')+rng('g01','g06')+rng('i03','i07')},**{k:'tender' for k in rng('b14','b15')+rng('e14','f07')+rng('f11','f13')+rng('g07','i02')+rng('i08','i09')+rng('i12','i13')+['z1']}}
amb={k:'dawn' for k in ['b02','b03']+rng('i01','i09')};amb.update(g08='storm',g09='storm',g03='hush',g05='hush',g06='hush',h07='hush',h08='hush')
C=dict(voice='/tmp/g3/v7.json',order=O,mega=[],vol={k:.10 for k in O if k[0] in 'e'},pad=P,cap=cap,fx=fx,amb=amb,music=mu,mute={'z1':168},lift={k:1.34 if k in rng('f02','f07')+rng('i10','i13') else 1.2 for k in O if k not in ['b02','b03']+rng('i01','i09')},crf='21',title={'z1':['กฎข้อสุดท้าย','ตอน เรือเที่ยวสุดท้าย']},fade={'z1':1.6,'a04':.5,'i09':.9,'c09':.6},ids=json.load(open('lr1_ids.json')))
json.dump(C,open('lr1c.json','w'),ensure_ascii=False);print(len(O),'ฉาก พัก',round(sum(sum(P[k]) for k in T)+7,1),'วินาที',[x for k in cap for *_,x in cap[k] if len(x)>40])
