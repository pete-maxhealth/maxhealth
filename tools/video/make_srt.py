"""Make a caption file (SRT) for a published clip from its own narration script, so YouTube need not auto-caption (it mishears: dark chocolate, pause, help). Usage: python3 tools/video/make_srt.py <clip>. Finds each spoken line in the clip audio by cross-correlation. Output: out_<clip>/c_<clip>.srt, upload in Studio > Subtitles > Upload manual > With timing (3 Dec 2026)."""
import sys, types, re, wave, subprocess, numpy as np
from scipy.signal import fftconvolve
sys.path.insert(0, '/home/claude/maxhealth/tools/video')
clip = sys.argv[1]; OUT = f'/home/claude/voice/clip/out_{clip}'
import clip_lib
cap = {}
clip_lib.run_clip = lambda name, lines, steps, url, **k: cap.update(lines=lines, steps=steps)
clip_lib.sheet = lambda *a, **k: None
import importlib.util
spec = importlib.util.spec_from_file_location('c', f'/home/claude/maxhealth/tools/video/c_{clip}.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
texts = []
class Any:
    def __getattr__(s, n): return Any()
    def __call__(s, *a, **k): return Any()
class Hh:
    page = Any(); root = ''
    def __getattr__(s, n): return lambda *a, **k: 0.5
    def speak(s, role, text): texts.append(text); return 0.5
h = Hh()
for st in cap['steps']:
    try: st(h)
    except Exception as e: print("STEPERR", st.__name__, repr(e)[:150])
print(len(cap['lines']), 'narr', len(texts), 'extras')
def load(p):
    with wave.open(p) as w: sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)
    return x, sr
vid = f'{OUT}/c_{clip}.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-i',vid,'-ac','1','-ar','16000','-f','wav','vid.wav'],check=True)
v, _ = load('vid.wav')
def rs(x, sr):
    return np.interp(np.arange(0, len(x), sr/16000), np.arange(len(x)), x)
def locate(p, after):
    x, sr = load(p); x = rs(x, sr); x = x/(np.abs(x).max()+1e-9)
    lo = int(after*16000); seg = v[lo:]
    if len(seg) <= len(x): return lo, len(x)/16000, 0.0
    c = fftconvolve(seg, x[::-1], mode='valid')
    cs = np.concatenate([[0], np.cumsum(seg.astype(np.float64)**2)]); e = np.sqrt(cs[len(x):] - cs[:-len(x)]) + 1e-6
    sc = c/e; sc[e < 0.3*np.median(e)] = -1; i = int(np.argmax(sc)); return lo + i, len(x)/16000, float(sc[i]/(np.linalg.norm(x)+1e-9))
cues = []
prev = 0
for i, t in enumerate(cap['lines']):
    s, d, q = locate(f'{OUT}/n{i}.wav', 0); cues.append((s/16000, d, t, q))
prev = 0
for i, t in enumerate(texts):
    s, d, q = locate(f'{OUT}/e{i}.wav', prev); prev = s/16000 + 0.2; cues.append((s/16000, d, t, q))
cues.sort(); [print(round(s,1), round(q,2)) for s,d,t,q in cues]
def ts(x): h_=int(x//3600); m_=int(x%3600//60); s_=x%60; return f'{h_:02d}:{m_:02d}:{int(s_):02d},{int(round((s_-int(s_))*1000)):03d}'
open(f'{OUT}/c_{clip}.srt','w').write('\n'.join(f'{k+1}\n{ts(s)} --> {ts(s+d)}\n{t}\n' for k,(s,d,t,q) in enumerate(cues)))

