#!/usr/bin/env python3
"""Finishes Max voice takes made on a phone WITHOUT ffmpeg (10 Dec 2026): speeds each take up (pitch kept) to RATE syllables a second, adds the low-end warmth, and ranks the takes against a reference line (default audio/max/overheard.mp3) for pace and tone.
Usage: python3 tools/video/max_voice_post.py <folder with key_tN.wav files> <out folder> [reference.mp3]   (the *_clean.wav files are ignored)
Pace target RATE (default 4.7, as max_voice_make.py); fade is slower on purpose (3.6). Closest first; accent still by ear."""
import os, re, sys, glob, math, wave, array, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'max_voice_make.py'), encoding='utf-8').read(); ns = {'os': os, 're': re, 'shutil': shutil, 'subprocess': subprocess, 'math': math, 'wave': wave, 'array': array}
exec(re.search(r"^NAME = .*$", src, re.M).group(0), ns); exec(re.search(r"^LINES = \{.*?^\}", src, re.M | re.S).group(0), ns); exec(src[src.index('def syllables'):src.index('def speed_up')], ns)
RATE = float(os.environ.get('MAXVOICE_RATE', '4.7')); FADE = float(os.environ.get('MAXVOICE_FADE', '3.6'))
GAP = float(os.environ.get('MAXVOICE_GAP', '0'))      # >0: long pauses inside a take are shortened to this many seconds (more flow), edges get a soft fade
def tone(path):
    import numpy as np
    with wave.open(path, 'rb') as w: sr, n, ch = w.getframerate(), w.getnframes(), w.getnchannels(); a = np.frombuffer(w.readframes(n), dtype='<i2').astype(float)
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    sp = np.abs(np.fft.rfft(a * np.hanning(len(a)))); f = np.fft.rfftfreq(len(a), 1 / sr); return float((f * sp).sum() / sp.sum())
def text(k): t = ns['LINES'][k]; return (t if isinstance(t, str) else t[0]).replace('{name}', ns['NAME'])
indir, outdir = sys.argv[1], sys.argv[2]; refmp3 = sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, '..', '..', 'audio', 'max', 'overheard.mp3')
os.makedirs(outdir, exist_ok=True); tmp = tempfile.mkdtemp(); refw = os.path.join(tmp, 'ref.wav'); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', refmp3, refw], check=True)
rr = ns['syllables'](text('overheard')) / ns['speech_seconds'](refw); rc = tone(refw); print('reference overheard: %.2f syl/s, tone %.0f Hz\n' % (rr, rc)); rows = []
for p in sorted(glob.glob(os.path.join(indir, '*.wav'))):
    b = re.sub(r'^[0-9a-f]{8}-', '', os.path.basename(p)); m = re.match(r'([a-z0-9]+?)_t(\d+)\.wav$', b)
    if not m or m.group(1) not in ns['LINES']: continue
    k = m.group(1); o = os.path.join(outdir, b); rate = FADE if k == 'fade' else RATE
    cl = os.path.join(indir, re.sub(r'\.wav$', '_clean.wav', os.path.basename(p)))      # the pace is measured on the clean take (before the speaker-box effect adds noise)
    r0 = ns['syllables'](text(k)) / ns['speech_seconds'](cl if os.path.isfile(cl) else p); f = min(float(os.environ.get('MAXVOICE_CAP', '1.6')), max(1.0, rate / r0))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', p, '-af', ('atempo=%.3f,' % f) + (('silenceremove=start_periods=0:stop_periods=-1:stop_duration=%.2f:stop_threshold=-52dB:stop_silence=%.2f,' % (GAP*1.6, GAP)) if GAP else '') + 'equalizer=f=180:t=q:w=1:g=3' + (',treble=g=-3:f=4500,adelay=120|120,apad=pad_dur=0.25,afade=t=in:st=0.12:d=0.06' if GAP else ''), o], check=True)
    r = r0 * f; c = tone(o); rows.append((abs(c / rc - 1) * 100, b, r0, f, r, c))
for off, b, r0, f, r, c in sorted(rows): print('tone off %5.1f%%  %-16s was %.2f x%.2f now %.2f syl/s  tone %.0f Hz' % (off, b, r0, f, r, c))
