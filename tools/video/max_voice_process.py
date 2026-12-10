#!/usr/bin/env python3
"""Finishes Max's recorded lines on a computer that has ffmpeg (the phone has none): takes the *_clean.wav takes that max_voice_make.py keeps,
cuts long pauses, times the pace to MAXVOICE_RATE syllables a second, adds the small-box 'synth1' sound and a little low warmth, and writes audio/max/<key>.mp3.
Usage:  python3 tools/video/max_voice_process.py clean1.wav [clean2.wav ...]   (the file name before _clean.wav is the line key, e.g. hear3_clean.wav)"""
import os, re, sys, shutil, subprocess, math, wave, array, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import hal_filter
src = open(os.path.join(HERE, 'max_voice_make.py'), encoding='utf-8').read()
ns = {'os': os, 're': re, 'math': math, 'wave': wave, 'array': array, 'shutil': shutil, 'subprocess': subprocess}
# pull LINES, NAME and the pace helpers out of max_voice_make.py without running its recording code
exec(re.search(r"^NAME = .*$", src, re.M).group(0), ns)
exec(re.search(r"^LINES = \{.*?^\}", src, re.M | re.S).group(0), ns)
exec(src[src.index('RATE = float'):src.index('for k, line in LINES.items():')], ns)
OUT = os.path.join(os.path.dirname(HERE), '..', 'audio', 'max'); OUT = os.path.abspath(OUT)
for p in sys.argv[1:]:
    k = re.sub(r'^[0-9a-f]{8}-', '', os.path.basename(p)).replace('_clean.wav', '').replace('.wav', '')
    if k not in ns['LINES']: print('skip (unknown line):', p); continue
    text = ns['LINES'][k].replace('{name}', ns['NAME']); d = tempfile.mkdtemp(); raw = os.path.join(d, 'raw.wav'); fin = os.path.join(d, 'fin.wav'); shutil.copy(p, raw)
    hal_filter.tighten(raw, raw); f = 1.0
    tgt = os.environ.get('MAXVOICE_TARGET')   # syllables a second to even every line out to (the approved Frank_d sample measures 3.33)
    if tgt:
        sp = ns['speech_seconds'](raw)
        if sp > 0.3:
            f = max(0.8, min(1.6, float(tgt) / (ns['syllables'](text) / sp)))
            if abs(f - 1) > 0.02:
                t2 = raw + '.t.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', 'atempo=%.3f' % f, t2], check=True); os.replace(t2, raw)
            else: f = 1.0
    tone_t = os.environ.get('MAXVOICE_TONETARGET')   # brightness (spectral centroid, Hz) of the approved Frank_d clean take: 3396
    if tone_t:
        import numpy as np
        def cent(path):
            with wave.open(path, 'rb') as w: sr_, n_ = w.getframerate(), w.getnframes(); a = np.frombuffer(w.readframes(n_), dtype='<i2').astype(float)
            sp = np.abs(np.fft.rfft(a * np.hanning(len(a)))); fr = np.fft.rfftfreq(len(a), 1 / sr_); return float((fr * sp).sum() / sp.sum())
        best = (abs(cent(raw) - float(tone_t)), 0.0)
        for g in [x / 2 for x in range(-10, 11) if x]:
            t3 = raw + '.e.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', 'treble=g=%.1f:f=2500' % g, t3], check=True)
            d = abs(cent(t3) - float(tone_t)); best = min(best, (d, g))
        if best[1]: t3 = raw + '.e.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', 'treble=g=%.1f:f=2500' % best[1], t3], check=True); os.replace(t3, raw)
        print('   tone shelf %+.1f dB' % best[1])
    hal_filter.boxify(raw, fin, 'synth1'); tmp = fin
    if os.environ.get('MAXVOICE_WARM') == '1':
        tmp = fin + '.w.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', fin, '-af', 'equalizer=f=180:t=q:w=1:g=3', tmp], check=True)
    out = os.path.join(OUT, k + '.mp3'); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', tmp, '-ac', '1', '-ar', '24000', '-c:a', 'libmp3lame', '-b:a', '48k', out], check=True)
    print('%-10s pace x%.2f  ->  %s' % (k, f, out))
