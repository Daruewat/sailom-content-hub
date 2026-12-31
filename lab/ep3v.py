"""ร้านป้าแจ๋ว ตอนที่ 3: หมาเปิดร้านแข่งป้าแจ๋ว"""
import json,copy,sys
sys.path.insert(0,'/home/claude/sailom-content-hub/studio');import clone_cpu as c
v=json.load(open('/tmp/g3/v7.json'));B={k:x for k,x in v['a']['scenes'][1].items() if k not in('narration','style','cast','desc','read','take')};D={s['cast']:s['desc'] for s in v['a']['scenes'] if s.get('cast')}
T='ton';P='pa';M='mach'
L=[('a1',P,'หมา มันเปิดร้านแข่งกับฉัน!','shocked, outraged, natural'),
('a2',M,'ร้านไอ้ด่าง เปิดแล้วค่ะ ถูกกว่าร้านป้าแจ๋ว หนึ่งบาท','bright cheerful advertisement'),
('a3','lung','ประกาศ! ขอให้ทุกคน ช่วยอุดหนุนป้าแจ๋วด้วยนะ','loud, proud announcement, natural'),
('a4','lung','แต่ไข่ร้านหมา มันถูกกว่าจริงๆ นะ','quiet, guilty, confiding'),
('a5','yai','ขายอะไรก็ไม่รู้ แต่เจ้าของร้าน หล่อมากเลย','excited, giggling, natural'),
('a6','win','ไปร้านหมาไหมพี่ วันนี้ไปส่งฟรี','casual, friendly, natural'),
('a7',P,'ไอ้ต้น! มานี่เดี๋ยวนี้!','angry, shouting'),
('a8',T,'ผมยังไม่ได้เซ็นอะไรเลยนะป้า วันนี้','panicked, defensive, natural'),
('a9',P,'ไปเป็นสายลับให้ป้า แล้วหนี้ยี่สิบเก้าปี ป้ายกให้หมดเลย','secretive, persuasive, natural'),
('a10',T,'สายลับต้น พร้อมปฏิบัติการครับ','cool, overly serious, playful'),
('a11',P,'จำไว้นะ ห้ามให้ใครรู้เด็ดขาด','whispering, serious'),
('a12','lung','ประกาศ! นายต้น ได้เป็นสายลับแล้วนะ','loud, proud announcement, natural'),
('a13',T,'โธ่ลุง! ก็บอกว่าเป็นความลับไง','frustrated, shouting, natural'),
('b1',T,'สวัสดีครับ ผมมาสมัครงาน ผมไม่ใช่ต้นนะครับ','nervous, pretending, natural'),
('b2','waen','พี่ต้น ติดหนวดทำไมคะ','innocent, curious, natural'),
('b3',T,'ต้นไหน พี่ไม่รู้จัก','nervous, whispering, denying'),
('b4',M,'โฮ่ง แปลว่า เคยทำอะไรมาบ้างคะ','polite, clear'),
('b5',T,'เคยเป็นหนี้ครับ ยี่สิบเก้าปี ไม่เคยขาดเลยสักวัน','proud, sincere, natural'),
('b6',M,'รับเข้าทำงาน เงินเดือน เป็นกระดูกไก่ วันละสองชิ้นค่ะ','polite, clear, cheerful'),
('b7',T,'มีโอทีไหมครับ','hopeful, sincere, natural'),
('c1',T,'ป้า ผมแทรกซึมเข้ามาได้แล้ว','whispering into a phone, serious'),
('c2',P,'แล้วทำไมมีเสียงเคี้ยวอะไรกรุบๆ','suspicious, natural'),
('c3',T,'กระดูกมันอร่อยดีครับป้า','happy, mouth full, natural'),
('c4',P,'แล้วความลับของมัน คืออะไร!','impatient, shouting'),
('c5',T,'มันยิ้มให้ลูกค้าครับป้า','serious, whispering'),
('c6',P,'แค่ยิ้มเนี่ยนะ ฉันก็ยิ้มเป็นย่ะ','offended, confident'),
('c7','waen','ป้าคะ หนูไม่เอาขนมแล้วค่ะ','scared, trembling, small voice'),
('d1',T,'คืนนี้ต้องรู้ให้ได้ ว่ามันเอาของมาจากไหน','whispering, suspenseful'),
('d2',T,'เดี๋ยวนะ นั่นมัน ร้านป้าแจ๋วนี่นา','surprised, whispering'),
('d3',P,'เหมาไข่หมดร้านอีกแล้วเหรอคะ คุณลูกค้านี่ ใจดีจริงๆ','sweet, flattering, cheerful'),
('d4',T,'มันซื้อจากป้าห้าบาท แล้วเอามาขายสี่บาท','amazed, thinking, natural'),
('d5',T,'หมาอะไร ขาดทุนทุกฟอง','confused, deadpan, natural'),
('e1',P,'ไอ้ด่าง! แกทำแบบนี้ทำไม','hurt, demanding, natural'),
('e2',M,'ก็ป้าให้ข้าวด่างทุกวัน ด่างอยากให้ป้า ขายหมดทุกวันค่ะ','soft, warm, touching'),
('e3',P,'โธ่ ไอ้ด่างของป้า','touched, crying softly'),
('e4','lung','ประกาศ ตอนนี้ลุงร้องไห้แล้วนะ','crying, trembling announcement'),
('e5','yai','ร้องไห้กันทำไม ใครตายเหรอ','confused, natural'),
('e6',T,'ซึ้งมากเลยครับป้า แล้วหนี้ของผมล่ะ','crying, then hopeful, natural'),
('e7',P,'เออ ยกให้ก็ยกให้','soft, giving in, natural'),
('e8',T,'เย้! หมดหนี้แล้วโว้ย!','overjoyed, shouting'),
('e9',M,'โฮ่ง แปลว่า ยังไม่หมดค่ะ','polite, flat, clear'),
('e10',M,'สมุดเซ็นของป้าแจ๋ว ด่างซื้อต่อ มาหมดทุกเล่มแล้วค่ะ','polite, cheerful, clear'),
('e11',P,'อ้าว ก็มันให้ราคาดีนี่นา','innocent, casual, natural'),
('e12','win','งั้นหนี้ของพี่ ก็อยู่กับหมาด้วยดิ','worried, natural'),
('f1',T,'พี่ด่างครับ เอาไข่ฟองนึง เซ็นไว้ก่อน','very polite, pleading, soft'),
('f2',M,'เล่มที่สิบค่ะ','polite, flat, clear')]
if __name__=='__main__':
    N={'a1':('หญิง 1',P,'a c'),'x':0};O='/mnt/user-data/outputs/pcs/';R='/mnt/user-data/uploads/Downloads/SailomClip/cache/';I={}
    Mx=[x for x in L if x[1]!=P];Fx=[x for x in L if x[1]==P];G=[('a',Mx[:12]),('b',Mx[12:23]),('c',Mx[23:]),('d',Fx)]
    for q,l in G:
        fem=q=='d';j=json.load(open(O+('im-v7b.json' if fem else 'im-v7a.json')));o=j['ops'][0];o['id']='im-v8'+q;F=o['fields'];p=F['proj'];p['title']=F['title']=f'เสียงป้าแจ๋วตอน 3 ชุด {q} (ลบได้)'
        p['scenes']=[{**B,'narration':t,'style':s,'fine':24,**({'cast':w,'desc':D[w]} if w in D else {})} for _,w,t,s in l];F['note']='\n'.join(x[2] for x in l);F['clip']={**F['clip'],'t':2000+'abcd'.index(q)}
        json.dump(j,open(O+f'im-v8{q}.json','w'),ensure_ascii=False);I.update(zip([x[0] for x in l],c.ids(p['scenes'],R+('ref_249f474745.wav' if fem else 'ref_93769870ef.wav'))));print(q,len(l),p.get('who'),F['clip'])
    json.dump(I,open('/tmp/g3/ep3_ids.json','w'));print(len(L),len(I),sum(len(x[2]) for x in L))
