"""Sound effects and ambience synthesised in code (numpy only), so we own every sound.
All functions return mono float32 arrays at SR, peak around 0.5-0.9."""
import zlib
import numpy as np

SR = 48000

def _rng(name):
    return np.random.default_rng(zlib.crc32(name.encode()))

def _t(dur):
    return np.arange(int(dur * SR)) / SR

def _band(x, lo, hi):
    """FFT band-pass with soft edges (lo=0 -> low-pass)."""
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    m = np.ones_like(f)
    if lo > 0:
        m *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4)
    if hi:
        m *= 1 / (1 + (f / hi) ** 4)
    return np.fft.irfft(X * m, len(x)).astype(np.float32)

def _norm(x, peak=0.8):
    p = np.max(np.abs(x)) or 1
    return (x / p * peak).astype(np.float32)

def _env(n, a, d):
    """attack/decay envelope in seconds over n samples."""
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))

# ---------------- ambience loops ----------------
def crickets(dur, seed="crickets"):
    r, t = _rng(seed), _t(dur)
    out = np.zeros_like(t, dtype=np.float32)
    for k in range(4):                                       # a few crickets at different pitches
        f, amp, period = r.uniform(3800, 5200), r.uniform(0.25, 1), r.uniform(0.5, 0.9)
        tone = np.sin(2 * np.pi * f * t)
        gate = np.zeros_like(t)
        start = r.uniform(0, period)
        while start < dur:
            for p in range(3):                               # chirp = 3 quick pulses
                s = int((start + p * 0.035) * SR)
                n = int(0.018 * SR)
                if s + n < len(t):
                    gate[s:s + n] += np.hanning(n)
            start += period * r.uniform(0.85, 1.15)
        out += amp * tone * gate
    return _norm(out + 0.02 * _band(r.standard_normal(len(t)), 2000, 8000), 0.5)

def wind(dur, seed="wind"):
    r, t = _rng(seed), _t(dur)
    x = _band(r.standard_normal(len(t)), 80, 600)
    lfo = 0.55 + 0.45 * np.sin(2 * np.pi * 0.11 * t + 1.3) * np.sin(2 * np.pi * 0.047 * t)
    return _norm(x * lfo, 0.6)

def lapping(dur, seed="lap"):                                # น้ำกระเพื่อมเบาๆ
    r, t = _rng(seed), _t(dur); x = _band(r.standard_normal(len(t)), 200, 1400)
    return _norm(x * (.35 + .65 * np.abs(np.sin(2 * np.pi * .21 * t) * np.sin(2 * np.pi * .13 * t + 1)) ** 1.5), .6)

def birds(dur, seed="birds"):
    r = _rng(seed); out = np.zeros(int(dur * SR), np.float32); s = r.uniform(.5, 1.5)
    while s < dur - 1.2:
        f0 = r.uniform(2300, 3600); q = s
        for _ in range(int(r.integers(2, 5))):
            m = int(r.uniform(.07, .14) * SR); u = np.arange(m) / SR; f = f0 * (1 + r.uniform(-.12, .16) * np.sin(np.pi * u / u[-1])); i = int(q * SR)
            if i + m < len(out): out[i:i + m] += (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(m) * r.uniform(.4, 1)).astype(np.float32)
            q += r.uniform(.12, .22)
        s = q + r.uniform(1.2, 3.6)
    return _norm(out, .5)

def rumble(dur, seed="rumble"):                              # distant city/traffic
    r, t = _rng(seed), _t(dur)
    return _norm(_band(r.standard_normal(len(t)), 25, 180) * (0.8 + 0.2 * np.sin(2 * np.pi * 0.07 * t)), 0.6)

def roomtone(dur, seed="room"):
    r, t = _rng(seed), _t(dur)
    hum = 0.25 * np.sin(2 * np.pi * 50 * t) + 0.1 * np.sin(2 * np.pi * 100 * t)   # old fluorescent hum
    x = _band(r.standard_normal(len(t)), 40, 400) + hum
    tick = np.zeros_like(t)
    for s in np.arange(0.3, dur, 1.0):                       # wall clock
        i = int(s * SR); n = int(0.012 * SR)
        if i + n < len(t):
            tick[i:i + n] += np.sin(2 * np.pi * 2600 * np.arange(n) / SR) * np.exp(-np.arange(n) / (0.002 * SR)) * 6
    return _norm(x + tick, 0.6)

def cabin_engine(dur, seed="cab"):
    """เครื่องยนต์เก๋งฟังจากในรถ ครางต่ำสม่ำเสมอ"""
    r, t = _rng(seed), _t(dur)
    f = 41 + 1.6 * np.sin(2 * np.pi * 0.09 * t) + 0.8 * np.sin(2 * np.pi * 0.23 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(h * ph + h) / h ** 1.2 for h in range(1, 8))
    return _norm(_band(x, 30, 420) + 0.5 * _band(r.standard_normal(len(t)), 60, 500), 0.6)

AMBIENCE = {
    "car": [(cabin_engine, 0.26), (wind, 0.05)],                  # ในรถ/ตามรถ ขณะขับ
    "roadside": [(cabin_engine, 0.12), (crickets, 0.13), (wind, 0.10)],
    "forest": [(crickets, 0.18), (wind, 0.16)],                   # เครื่องดับ กลางป่า
    "silent": [(wind, 0.12)],
    "town": [(rumble, 0.24), (crickets, 0.08)],
    "lake": [(lapping, 0.16), (birds, 0.10), (wind, 0.05)],         # ริมน้ำกลางวัน
    "none": [],
}

def ambience(bg, dur):
    out = np.zeros(int(dur * SR), np.float32)
    for gen, g in AMBIENCE.get(bg, AMBIENCE["forest"]):
        out += g * gen(dur, seed=f"{bg}-{gen.__name__}")
    return out

def beat(dur, seed="beat"):
    """จังหวะเบาๆ คลอคลิปสินค้า แต่งเองทั้งหมด ไม่มีลิขสิทธิ์คนอื่น (วนครบพอดีทุก 23 วิ)"""
    n = int(dur * SR); out = np.zeros(n + SR * 2, np.float32); r = _rng("beat"); q = 23.0 / 40
    def add(x, at, g):
        i = int(at * SR)
        if i < n: out[i:i + len(x)] += g * x[:len(out) - i]
    t = _t(.28); kick = (np.sin(2 * np.pi * np.cumsum(48 + 95 * np.exp(-t / .028)) / SR) * np.exp(-t / .10)).astype(np.float32)
    t = _t(.2); clap = _norm(_band(r.standard_normal(len(t)), 900, 5200) * (np.exp(-t / .045) + .5 * np.exp(-np.abs(t - .012) / .004)), .8)
    t = _t(.06); hat = _norm(_band(r.standard_normal(len(t)), 6500, 13000) * np.exp(-t / .014), .7); t = _t(1.3)
    def key(f): return ((np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) * np.exp(-t / .12) + .12 * np.sin(6 * np.pi * f * t) * np.exp(-t / .06)) * np.exp(-t / .42) * np.minimum(1, t / .004)).astype(np.float32)
    CH = ((174.6, 220.0, 261.6, 329.6), (164.8, 196.0, 246.9, 293.7), (146.8, 174.6, 220.0, 261.6), (130.8, 164.8, 196.0, 246.9), (174.6, 220.0, 261.6, 329.6)); b = 0
    while b * q < dur:
        k = b % 40; c = CH[(k // 8) % 5]
        if k % 2 == 0: add(kick, b * q, .95)
        if k % 4 == 3: add(kick, (b + .5) * q, .6)
        if k % 2 == 1: add(clap, b * q, .34)
        add(hat, b * q, .10); add(hat, (b + .5) * q, .17)
        if k % 4 == 0: [add(key(f), b * q + j * .012, .20) for j, f in enumerate(c)]
        if k % 4 == 2: [add(key(f * 2), (b + .5) * q + j * .01, .10) for j, f in enumerate(c[1:3])]
        if k % 8 in (0, 5): t2 = _t(.5); add((np.sin(2 * np.pi * c[0] / 2 * t2) * np.exp(-t2 / .25) * np.minimum(1, t2 / .006)).astype(np.float32), b * q, .42)
        b += 1
    return _norm(out[:n], .8)
AMBIENCE["beat"] = [(beat, .17)]
# ---------------- one-shot effects ----------------
def pop():
    t = _t(.12); return _norm(np.sin(2 * np.pi * np.cumsum(420 + 900 * np.exp(-t / .02)) / SR) * np.exp(-t / .028) * np.minimum(1, t / .002), .7)
def swish():
    r = _rng("swish"); t = _t(.26); return _norm(_band(r.standard_normal(len(t)), 700, 6500) * np.exp(-((t - .08) / .05) ** 2), .7)
def splash():
    r = _rng("splash"); n = int(1.3 * SR); t = np.arange(n) / SR; x = r.standard_normal(n)
    y = _band(x, 300, 5200) * np.exp(-t / .16) + .55 * _band(x, 90, 700) * np.exp(-t / .10) * 2.2
    for _ in range(34):                                      # หยดน้ำตกกลับ
        s = int(r.uniform(.15, .95) * SR); m = int(.05 * SR); f = r.uniform(600, 1700); u = np.arange(m) / SR
        if s + m < n: y[s:s + m] += r.uniform(.05, .22) * np.sin(2 * np.pi * (f * u + 5000 * u * u)) * np.exp(-u / .014)
    return _norm(y * np.minimum(1, t / .004), .9)
def snip():
    r = _rng("snip"); n = int(.22 * SR); t = np.arange(n) / SR; x = _band(r.standard_normal(n), 2500, 9000)
    return _norm(x * (.4 * np.exp(-((t - .05) / .03) ** 2) + np.exp(-np.maximum(0, t - .11) / .012) * (t > .11)), .8)

def knock():
    out = np.zeros(int(1.0 * SR), np.float32)
    r = _rng("knock")
    for k, s in enumerate((0.0, 0.22, 0.44)):
        n = int(0.25 * SR); t = np.arange(n) / SR
        body = np.sin(2 * np.pi * (110 + 8 * k) * t) * np.exp(-t / 0.05)
        tap = _band(r.standard_normal(n), 200, 2500) * np.exp(-t / 0.008)
        i = int(s * SR)
        out[i:i + n] += body + 0.6 * tap
    return _norm(out, 0.9)

def creak():
    """Old door hinge: a stick-slip pulse train at a wandering rate through wood resonances."""
    dur = 1.6; n = int(dur * SR); t = np.arange(n) / SR
    rate = 35 + 60 * np.sin(np.pi * t / dur) ** 2 + 10 * np.sin(2 * np.pi * 3 * t)
    phase = np.cumsum(rate / SR)
    pulses = (np.diff(np.floor(phase), prepend=0) > 0).astype(np.float32)
    k = np.arange(int(0.02 * SR)) / SR
    res = np.exp(-k / 0.004) * (np.sin(2 * np.pi * 620 * k) + 0.6 * np.sin(2 * np.pi * 1350 * k) + 0.3 * np.sin(2 * np.pi * 2300 * k))
    x = np.convolve(pulses, res)[:n]
    return _norm(x * np.sin(np.pi * t / dur) ** 0.5, 0.7)

def footsteps(count=4):
    out = np.zeros(int((count * 0.5 + 0.4) * SR), np.float32)
    r = _rng("steps")
    for k in range(count):
        n = int(0.3 * SR); t = np.arange(n) / SR
        st = np.sin(2 * np.pi * 70 * t) * np.exp(-t / 0.06) + 0.3 * _band(r.standard_normal(n), 100, 900) * np.exp(-t / 0.03)
        i = int(k * 0.5 * SR)
        out[i:i + n] += st * (1 - 0.15 * k)
    return _norm(out, 0.8)

def phone_buzz():
    out = np.zeros(int(1.6 * SR), np.float32)
    for s in (0.0, 0.7):
        n = int(0.45 * SR); t = np.arange(n) / SR
        buzz = np.sign(np.sin(2 * np.pi * 165 * t)) * (0.6 + 0.4 * np.sin(2 * np.pi * 30 * t))
        i = int(s * SR)
        out[i:i + n] += _band(buzz, 80, 1200) * np.hanning(n) ** 0.3
    return _norm(out, 0.7)

def ding():
    """App notification: two bright bell tones."""
    out = np.zeros(int(1.2 * SR), np.float32)
    for s, f in ((0.0, 1046.5), (0.12, 1568.0)):
        n = int(1.0 * SR); t = np.arange(n) / SR
        bell = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t)) * np.exp(-t / 0.25)
        i = int(s * SR)
        out[i:i + n] += bell[: len(out) - i]
    return _norm(out, 0.6)

def engine():
    """Small motorbike: rev up then ride off into the distance."""
    dur = 3.2; t = _t(dur)
    f0 = 38 + 22 * np.clip(t / 0.7, 0, 1) - 10 * np.clip((t - 1.2) / 2.0, 0, 1)   # rev, then doppler-ish drop
    ph = 2 * np.pi * np.cumsum(f0) / SR
    x = sum(np.sin(h * ph) / h for h in range(1, 12)) * (1 + 0.5 * np.sin(ph / 2))
    x = _band(x, 30, 1800)
    vol = np.clip(t / 0.15, 0, 1) * np.where(t < 1.2, 1, np.exp(-(t - 1.2) / 0.8))
    return _norm(x * vol, 0.7)

def whoosh():
    r = _rng("whoosh"); dur = 1.2; t = _t(dur)
    x = _band(r.standard_normal(len(t)), 300, 3000)
    return _norm(x * np.sin(np.pi * t / dur) ** 3, 0.7)

def stinger():
    """Horror hit: low boom + dissonant swell that dies away."""
    dur = 2.6; t = _t(dur)
    boom = np.sin(2 * np.pi * (60 * np.exp(-t * 1.5) + 32) * t) * np.exp(-t / 0.6)
    cluster = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate((311, 329.6, 349.2, 466.2, 493.9)))
    cluster = cluster * np.minimum(1, t / 0.05) * np.exp(-t / 0.9) * 0.25
    r = _rng("stinger")
    hiss = _band(r.standard_normal(len(t)), 2000, 9000) * np.exp(-t / 0.3) * 0.2
    return _norm(boom + cluster + hiss, 0.85)

def heartbeat(beats=4):
    bpm = 84; out = np.zeros(int((beats * 60 / bpm + 0.5) * SR), np.float32)
    for k in range(beats):
        for off, a in ((0, 1.0), (0.18, 0.7)):                    # lub-dub
            n = int(0.25 * SR); tt = np.arange(n) / SR
            th = np.sin(2 * np.pi * 52 * tt) * np.exp(-tt / 0.07) * a
            i = int((k * 60 / bpm + off) * SR)
            out[i:i + n] += th[: len(out) - i]
    return _norm(out, 0.9)

def drone(dur=6.0):
    """Eerie pad to sit under creepy lines."""
    t = _t(dur)
    x = sum(np.sin(2 * np.pi * f * t + 0.7 * np.sin(2 * np.pi * 0.2 * t + f)) for f in (55, 58.3, 82.4, 110.6, 164.8))
    x = x * (0.7 + 0.3 * np.sin(2 * np.pi * 0.25 * t))
    fade = np.minimum(1, t / 1.0) * np.minimum(1, (dur - t) / 1.0)
    return _norm(x * fade, 0.6)

def bonk():
    """Cartoon deadpan beat: a short descending 'boop'."""
    dur = 0.45; t = _t(dur)
    f = 520 * np.exp(-t * 3)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.15)
    return _norm(x, 0.6)

def bell():
    """Old bicycle bell, two rings, a little distant (high partials rolled off)."""
    out = np.zeros(int(1.6 * SR), np.float32)
    for s in (0.0, 0.32):
        n = int(1.2 * SR); t = np.arange(n) / SR
        trill = 0.75 + 0.25 * np.sin(2 * np.pi * 26 * t)                    # the clapper rattle
        tone = sum(a * np.sin(2 * np.pi * f * t) for f, a in ((2350, 1), (3120, 0.6), (4580, 0.35), (5900, 0.2)))
        x = tone * trill * np.exp(-t / 0.35)
        i = int(s * SR)
        out[i:i + n] += x[: len(out) - i]
    return _norm(_band(out, 600, 5000), 0.6)

def dog_howl():
    """หมาหอนไกลๆ สองตัว"""
    dur = 4.6; t = _t(dur); out = np.zeros(len(t), np.float32)
    for s, f0, L, a in ((0.0, 430, 2.6, 1.0), (1.5, 520, 2.9, 0.6)):
        n = int(L * SR); u = np.arange(n) / n
        f = f0 * (0.72 + 0.42 * np.sin(np.pi * np.minimum(1, u * 1.25)) ** 0.7) * (1 + 0.008 * np.sin(2 * np.pi * 5.2 * u * L))
        ph = 2 * np.pi * np.cumsum(f) / SR
        v = np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.16 * np.sin(3 * ph)
        i = int(s * SR); v = v * np.sin(np.pi * u) ** 0.6 * a; out[i:i + n] += v[: len(out) - i]
    d = out.copy()
    for ms, g in ((90, .35), (190, .25), (330, .16)):              # เสียงก้องในป่า
        k = int(ms / 1000 * SR); d[k:] += out[:-k] * g
    return _norm(_band(d, 250, 1700), 0.6)

def tokay():
    """ตุ๊กแก ร้องสามครั้ง"""
    out = np.zeros(int(3.6 * SR), np.float32); r = _rng("tokay")
    for k in range(3):
        for off, f0, f1, L in ((0.0, 900, 620, 0.13), (0.26, 560, 330, 0.34)):
            n = int(L * SR); u = np.arange(n) / n
            ph = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * u) / SR
            v = (np.sin(ph) + 0.5 * np.sin(2 * ph) + 0.3 * np.sin(3 * ph)) * (0.7 + 0.3 * np.sign(np.sin(2 * np.pi * 62 * u * L)))
            i = int((k * 1.1 + off) * SR); out[i:i + n] += v * np.sin(np.pi * u) ** 0.5 * (1 - .15 * k)
    return _norm(_band(out + 0.0 * r.standard_normal(len(out)), 250, 3000), 0.6)

def engine_die():
    """เครื่องกระตุกแล้วดับ"""
    dur = 1.9; t = _t(dur); f = np.interp(t, [0, .5, 1.3, dur], [42, 36, 13, 6])
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(h * ph) / h for h in range(1, 10)) * (1 + .7 * np.sign(np.sin(2 * np.pi * 7 * t)))
    return _norm(_band(x, 25, 700) * np.interp(t, [0, 1.2, 1.7, dur], [1, .8, 0, 0]), 0.8)

def starter():
    """บิดกุญแจสตาร์ท แชะๆ ไม่ติด สองรอบ"""
    out = np.zeros(int(3.4 * SR), np.float32); r = _rng("starter")
    for s, L in ((0.0, 1.2), (1.7, 1.4)):
        n = int(L * SR); t = np.arange(n) / SR; rate = np.interp(t, [0, L], [8.5, 5.5]); ph = np.cumsum(rate) / SR
        puls = np.abs(np.sin(np.pi * ph)) ** 1.5
        w = np.sin(2 * np.pi * np.cumsum(150 + 70 * puls) / SR) + .5 * np.sin(2 * np.pi * np.cumsum(410 + 190 * puls) / SR) + .5 * _band(r.standard_normal(n), 300, 2400)
        i = int(s * SR); out[i:i + n] += w * (.35 + .65 * puls) * np.minimum(1, (L - t) / .08)
    return _norm(_band(out, 90, 2600), 0.7)

def brake():
    dur = .9; t = _t(dur); r = _rng("brake")
    x = _band(r.standard_normal(len(t)), 900, 2600) + 1.2 * np.sin(2 * np.pi * np.cumsum(1250 - 250 * t + 30 * np.sin(2 * np.pi * 38 * t)) / SR)
    return _norm(x * np.minimum(1, t / .05) * np.minimum(1, (dur - t) / .25), 0.6)

def accelerate():
    dur = 2.6; t = _t(dur); ph = 2 * np.pi * np.cumsum(np.interp(t, [0, 1.6, dur], [40, 92, 78])) / SR
    x = sum(np.sin(h * ph) / h for h in range(1, 10))
    return _norm(_band(x, 35, 1100) * np.minimum(1, t / .2) * np.minimum(1, (dur - t) / .8), 0.7)

def horn():
    """แตรรถเก๋ง ปี๊นๆ สามที"""
    out = np.zeros(int(2.0 * SR), np.float32)
    for k in range(3):
        n = int(.3 * SR); t = np.arange(n) / SR
        x = sum(np.tanh(2.5 * np.sin(2 * np.pi * f * t)) for f in (415, 523)) * np.minimum(1, t / .012) * np.minimum(1, (.3 - t) / .03)
        i = int(k * .55 * SR); out[i:i + n] += x
    d = out.copy(); k = int(.16 * SR); d[k:] += out[:-k] * .14      # ก้องในป่า
    return _norm(_band(d, 300, 3200), 0.6)

def engine_start():
    """สตาร์ทติด: แชะสั้นๆ แล้วเครื่องคราง"""
    t = _t(2.8); cr = starter()[:int(.55 * SR)]; f = np.interp(t, [0, .5, .9, 1.5, 2.8], [18, 22, 74, 44, 42])
    ph = 2 * np.pi * np.cumsum(f) / SR; x = _band(sum(np.sin(h * ph) / h for h in range(1, 10)), 30, 1000) * np.interp(t, [0, .5, .8, 1.5, 2.8], [0, 0, 1, .7, 0])
    x = _norm(x, .8); x[:len(cr)] += cr * .8
    return _norm(x, .8)

EFFECTS = {   # name -> (generator, gain)
    "pop": (pop, 0.34), "swish": (swish, 0.26), "knock": (knock, 0.75), "creak": (creak, 0.55), "steps": (footsteps, 0.5),
    "phone": (phone_buzz, 0.55), "ding": (ding, 0.45), "engine": (engine, 0.5),
    "whoosh": (whoosh, 0.45), "stinger": (stinger, 0.6), "heartbeat": (heartbeat, 0.7),
    "drone": (drone, 0.2), "dog": (dog_howl, 0.30), "tokay": (tokay, 0.24), "enginedie": (engine_die, 0.6), "starter": (starter, 0.42),
    "horn": (horn, 0.32), "enginestart": (engine_start, 0.5), "brake": (brake, 0.35), "accel": (accelerate, 0.42), "bonk": (bonk, 0.45), "bell": (bell, 0.4), "splash": (splash, 0.5), "snip": (snip, 0.4),
}
_cache = {}

def effect(name, dur=None):
    if name == "drone" and dur:
        key = (name, round(dur, 1))
        if key not in _cache:
            _cache[key] = drone(max(2.0, dur)) * EFFECTS["drone"][1]
        return _cache[key]
    if name not in EFFECTS:
        raise SystemExit(f"unknown sfx {name!r}; choose from: {', '.join(EFFECTS)}")
    if name not in _cache:
        gen, g = EFFECTS[name]
        _cache[name] = gen() * g
    return _cache[name]

DEFAULT_AMB = {"drive": "car", "pov": "car", "cabin": "car", "mirror": "silent", "pass": "roadside", "shrine": "roadside", "talk": "forest", "close": "silent", "photo": "town", "book": "town", "call": "town", "f_cut": "lake", "f_lure": "lake", "f_host": "lake", "f_catch": "lake", "f_under": "lake", "f_bait": "lake", "f_spin": "lake", "f_cast": "lake", "r_clip": "none", "r_pic": "none", "r_room": "none", "r_ad": "beat", "g_room": "silent", "g_hall": "silent", "g_lift": "silent", "g_store": "silent", "g_desk": "silent", "g_panel": "silent", "g_note": "silent", "g_stair": "silent", "g_bath": "silent", "g_hosp": "silent", "g_temple": "forest", "g_glass": "silent"}

def mix(voice, scenes):
    """voice = float32 ทั้งคลิป; scenes = [(t0, dur, scene)] -> เสียงบรรยากาศ + เอฟเฟกต์ ลดลงอัตโนมัติตอนคนพูด"""
    n = len(voice); bed = np.zeros(n, np.float32); fx = np.zeros(n, np.float32); fade = int(.25 * SR); loops = {}
    for t0, dur, sc in scenes:
        name = sc.get("amb") or DEFAULT_AMB.get(sc.get("shot")) or ("town" if sc.get("bg") == "shop" else "forest")
        if sc.get("lights") is False and "amb" not in sc and not str(sc.get("shot")).startswith("g_"): name = "forest"
        if name not in loops:
            L = ambience(name, 24.0); k = SR; a = L[:-k].copy(); u = np.linspace(0, 1, k, dtype=np.float32); a[:k] = a[:k] * u + L[-k:] * (1 - u); loops[name] = a  # วนไม่สะดุด
        i0 = int(t0 * SR); i1 = min(n, int((t0 + dur) * SR) + fade); idx = np.arange(i0, i1)
        g = np.ones(len(idx), np.float32); m = min(fade, len(g)); g[:m] = np.linspace(0, 1, m) if i0 else 1; g[-m:] *= np.linspace(1, 0, m)
        bed[i0:i1] += loops[name][idx % len(loops[name])] * g
        for e in sc.get("sfx", []):
            nm, at = (e, 0.0) if isinstance(e, str) else (e.get("name"), float(e.get("at", 0)))
            if nm not in EFFECTS: continue
            x = effect(nm, dur if nm == "drone" else None); i = int((t0 + max(0, at)) * SR); x = x[:max(0, n - i)]; fx[i:i + len(x)] += x
    win = int(.12 * SR); c = np.concatenate([[0], np.cumsum(np.abs(voice), dtype=np.float64)]); a = np.arange(n)
    env = (c[np.minimum(n, a + win)] - c[np.maximum(0, a - win)]) / (2 * win); talk = np.clip(env / .03, 0, 1).astype(np.float32)
    y = voice + bed * (1 - .45 * talk) + fx * (1 - .5 * talk)
    return (np.tanh(y * 1.1) / np.tanh(1.1)).astype(np.float32)
