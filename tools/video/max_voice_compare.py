#!/usr/bin/env python3
"""Ranks Max's recorded takes against the approved Frank_d sample: pace (syllables a second) and tone brightness (spectral centroid).
Usage: python3 tools/video/max_voice_compare.py frank_d.wav take1_clean.wav take2_clean.wav ...   (file names like cant_t2_clean.wav or 8hex-cant_clean.wav; the line is read from the name)
Closest first. Lower 'off' is closer. It cannot judge accent; that is still by ear."""
import os, re, sys, math, wave, array, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'max_voice_make.py'), encoding='utf-8').read(); ns = {'os': os, 're': re, 'shutil': shutil, 'subprocess': subprocess, 'math': math, 'wave': wave, 'array': array}
exec(re.search(r"^NAME = .*$", src, re.M).group(0), ns); exec(re.search(r"^LINES = \{.*?^\}", src, re.M | re.S).group(0), ns); exec(src[src.index('RATE = float'):src.index('TAKES = ')], ns)
def tone(path):
    import numpy as np
    with wave.open(path, 'rb') as w: sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels(); a = np.frombuffer(w.readframes(n), dtype='<i2').astype(float)
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    sp = np.abs(np.fft.rfft(a * np.hanning(len(a)))); f = np.fft.rfftfreq(len(a), 1 / sr); return float((f * sp).sum() / sp.sum())
def key(p):
    b = re.sub(r'^[0-9a-f]{8}-', '', os.path.basename(p)); m = re.match(r'([a-z0-9]+?)(?:_t\d+)?_clean\.wav$', b); return m.group(1) if m else None
ref = sys.argv[1]; REFKEY = os.environ.get('REFKEY', 'frank')   # REFKEY=overheard and an .mp3 reference (audio/max/overheard.mp3) rank the takes against the line Pete picked as the sound (10 Dec)
if ref.lower().endswith('.mp3'):
    import tempfile; _w = os.path.join(tempfile.gettempdir(), 'mh_ref.wav'); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', ref, _w], check=True); ref = _w
rt = ns['LINES'][REFKEY]; rt = (rt if isinstance(rt, str) else rt[0]).replace('{name}', ns['NAME']); rr = ns['syllables'](rt) / ns['speech_seconds'](ref); rc = tone(ref)
print('reference: %.2f syl/s, tone %.0f Hz' % (rr, rc)); rows = []
for p in sys.argv[2:]:
    k = key(p)
    if k not in ns['LINES']: continue
    t = ns['LINES'][k]; t = (t if isinstance(t, str) else t[0]).replace('{name}', ns['NAME'])
    r = ns['syllables'](t) / ns['speech_seconds'](p); c = tone(p); rows.append((abs(r / rr - 1) * 100 + abs(c / rc - 1) * 100, os.path.basename(p), r, c))
for off, n, r, c in sorted(rows): print('off %5.1f  %-34s pace %.2f  tone %.0f Hz' % (off, n, r, c))
