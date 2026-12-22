# ทำคลิปเต็มด้วยเสียงที่ตั้งไว้ในข้อ 2: เก็บเสียงแต่ละประโยคไว้ ถ้าแก้บทจะพากย์ใหม่เฉพาะฉากที่เปลี่ยน
import glob, json, os, subprocess, zipfile, hashlib, shutil, time
subprocess.run(["git", "-C", "/content/hub", "pull", "-q"], check=False)
COMPARE = False
exec(open("/content/hub/colab/tune.py", encoding="utf-8").read())
ps = sorted(glob.glob("/content/hub/studio/projects/*.json"))
if globals().get("CLIP"): p = f"/content/hub/studio/projects/{CLIP}.json"
else:
    for i, x in enumerate(ps, 1):
        d = json.load(open(x, encoding="utf-8")); print(i, "-", d.get("title") or os.path.basename(x))
    p = ps[int(input("พิมพ์เลขคลิปที่จะทำ แล้วกด Enter: ")) - 1]
name = os.path.basename(p)[:-5]; voice = f"/content/voice_{name}"; out = f"/content/out_{name}"; cache = "/content/voice_cache"
os.makedirs(voice, exist_ok=True); os.makedirs(cache, exist_ok=True); t0 = time.time()
refid = hashlib.md5(open(REF, "rb").read()).hexdigest()
scenes = json.load(open(p, encoding="utf-8"))["scenes"]; weak = []
for i, s in enumerate(scenes):
    c = f"{cache}/" + hashlib.md5(json.dumps([refid, MODE, TEMPO, s["narration"], s.get("take", 0)]).encode()).hexdigest() + ".wav"
    if not os.path.exists(c):
        sim, ok = speak(s["narration"], "/content/_v.wav", seed=7 + 10 * s.get("take", 0)); shutil.copy("/content/_v.wav", c)
        if ok < .9: weak.append((i + 1, round(ok, 2), hear(c)))
    shutil.copy(c, f"{voice}/s{i}.wav"); print(f"พากย์ฉาก {i+1}/{len(scenes)}")
print(f"เสียงเสร็จใน {time.time()-t0:.0f} วินาที กำลังเรนเดอร์ภาพ...")
if weak: print("ฉากที่อาจอ่านเพี้ยน:", weak)
subprocess.run(["python3", "/content/hub/studio/render.py", p, out], env={**os.environ, "AUDIO_DIR": voice}, check=True)
z = f"/content/{name}.zip"
with zipfile.ZipFile(z, "w") as f:
    for x in glob.glob(out + "/*"): f.write(x, os.path.basename(x))
from google.colab import files
files.download(z); print(f"MAKE_DONE {time.time()-t0:.0f}s ไฟล์อยู่ในโฟลเดอร์ดาวน์โหลด")
