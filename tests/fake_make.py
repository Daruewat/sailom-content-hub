import os,re,json,time
R=os.path.dirname(os.path.abspath(__file__))
def tools(): pass
def safe(t): return re.sub(r'[\\/:*?"<>|]+',' ',t).strip()
def make(x):
    if 'พัง' in x['P'].get('title',''): raise RuntimeError('ทดสอบพัง')
    if x['P'].get('foot'): json.dump(os.environ.get('FOOT_DIR'),open(os.path.join(R,'foot.txt'),'w'))
    print('กำลังพากย์')
    for i in range(1,5): print(f'พากย์แล้ว {i}/4');time.sleep(.6)
    for i in range(1,5): print(f'วาดภาพ {i}/4')
    os.makedirs(x['o'],exist_ok=True)
    from PIL import Image
    n=os.path.basename(x['o'])
    Image.new('RGB',(1280,720),'red').save(os.path.join(x['o'],n+' ปกแนวนอน.jpg'));open(os.path.join(x['o'],n+' แนวนอน.mp4'),'wb').write(bytes(range(256))*10)
    os.makedirs(os.path.join(R,'cache','work','v'),exist_ok=True);json.dump([3],open(os.path.join(R,'cache','work','v','weak.json'),'w'))
