# ปรับเสียงโคลนให้เหมือนขึ้น: รันต่อจากข้อ 2 ใน Colab (ใช้ model, src จากเซลล์ก่อนหน้า)
import subprocess, re, difflib, logging, warnings
import numpy as np, torch, librosa, soundfile as sf
from IPython.display import Audio, display
warnings.filterwarnings("ignore"); logging.getLogger("transformers").setLevel(logging.ERROR)

TEMPO = globals().get("TEMPO", 0.92)   # ต่ำกว่า 1 = พูดช้าลง
MODE = globals().get("MODE", "1")
MODES = {"1": dict(prompt=True, steps=10), "2": dict(prompt=True, steps=25), "3": dict(prompt=False, steps=25)}
REF = "/content/ref_raw.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(globals().get("start", 0)), "-t", "20", "-i", src, "-vn", "-ac", "1", "-ar", "48000", REF], check=True)

if "asr" not in globals():
    print("กำลังโหลดตัวถอดเสียงและตัวเทียบเสียง...")
    from transformers import pipeline, AutoFeatureExtractor, WavLMForXVector
    asr = pipeline("automatic-speech-recognition", model="openai/whisper-large-v3-turbo", torch_dtype=torch.float16, device=0)
    sv_fe = AutoFeatureExtractor.from_pretrained("microsoft/wavlm-base-plus-sv")
    sv = WavLMForXVector.from_pretrained("microsoft/wavlm-base-plus-sv").cuda().eval()

def a16(p): return librosa.load(p, sr=16000, mono=True)[0]
def hear(p): return asr({"raw": a16(p), "sampling_rate": 16000}, generate_kwargs={"language": "thai", "task": "transcribe"})["text"].strip()
def emb(p):
    with torch.no_grad():
        e = sv(**{k: v.cuda() for k, v in sv_fe(a16(p), sampling_rate=16000, return_tensors="pt").items()}).embeddings[0]
    return torch.nn.functional.normalize(e.float(), dim=0)
def same_text(a, b):
    f = lambda t: re.sub(r"[^\u0e01-\u0e4e]", "", t)
    return difflib.SequenceMatcher(None, f(a), f(b)).ratio()

REF_TEXT = globals().get("REF_TEXT") or hear(REF)
ref_emb = emb(REF)
print("ต้นแบบพูดว่า:", REF_TEXT)

def take(text, out, mode, seed):
    m = MODES[mode]; torch.manual_seed(seed)
    kw = dict(prompt_wav_path=REF, prompt_text=REF_TEXT) if m["prompt"] else {}
    wav = model.generate(text=text, reference_wav_path=REF, cfg_value=2.0, inference_timesteps=m["steps"], **kw)
    sf.write(out + ".raw.wav", wav, model.tts_model.sample_rate)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + ".raw.wav", "-af", f"atempo={TEMPO}", out], check=True)
    return float(emb(out) @ ref_emb), same_text(hear(out), text)

def speak(text, out, seed=7, mode=None, takes=3):
    """อ่านหลายรอบ เลือกรอบที่เสียงใกล้ต้นแบบและอ่านครบที่สุด"""
    best = None
    for k in range(takes):
        p = f"{out}.t{k}.wav"; sim, ok = take(text, p, mode or MODE, seed + k)
        if best is None or sim + ok > best[0]: best = (sim + ok, p, sim, ok)
        if sim >= .93 and ok >= .93: break   # ผ่านเกณฑ์แล้วไม่ต้องอ่านซ้ำ
    subprocess.run(["cp", best[1], out], check=True)
    return best[2], best[3]

def compare():
    T = ["ตีหนึ่งแล้ว ผมเลือกขับทางลัดผ่านป่าเพื่อกลับบ้านให้ทัน", "ผมหันไปมองข้างทาง แล้วเธอก็ยืนอยู่ตรงนั้น ผมยาวปิดหน้า ไม่ขยับเลยสักนิด"]
    print("\nต้นแบบ"); display(Audio(REF)); res = []
    for m in MODES:
        ps = []
        for i, t in enumerate(T):
            p = f"/content/cmp{m}_{i}.wav"; s, ok = speak(t, p, mode=m, takes=2); ps.append((p, s, ok))
        res.append((m, ps))
    for m, ps in res:
        print(f"\n===== แบบที่ {m} ===== ความใกล้ต้นแบบ {np.mean([x[1] for x in ps]):.2f} อ่านครบ {np.mean([x[2] for x in ps]):.0%}")
        for p, _, _ in ps: display(Audio(p))
    print("\nTUNE_DONE")
if globals().get("COMPARE", True): compare()
