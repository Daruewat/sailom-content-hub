"""เช็กเสียง: heard.py ep4 -> คะแนนต่อประโยค ประโยคที่ยังไม่อัด และรายชื่อไฟล์ wav ที่ต้องดึงจากคอม"""
import json,sys
E=sys.argv[1];B=json.load(open('/mnt/user-data/uploads/Downloads/SailomClip/cache/voice/best.json'));I=json.load(open(f'/tmp/g3/{E}_ids.json'))
miss=[k for k,v in I.items() if v not in B];print('ยังไม่มีเสียง',miss);print('คะแนนต่ำกว่า .75',{k:B[v] for k,v in I.items() if v in B and B[v][0]<.75})
print(json.dumps([f'C:\\Users\\darue\\Downloads\\SailomClip\\cache\\voice\\{v}.r{B[v][2]}.wav' for v in I.values() if v in B]))
