#!/usr/bin/env python3
"""Cuts a BATCH take (all lines in one Gemini request, MAXVOICE_BATCH=1) into one file per line, then speeds each up (pitch kept) and adds the warmth.
Usage: python3 tools/video/max_voice_split.py batch_1.wav outfolder [key ...]   (keys in the order they were made; default: every line in max_voice_make.py)
A line is split off wherever there is a silence of SIL seconds or more (default 1.2). If the count of pieces differs from the count of lines it stops and says so: do not guess which is which."""
import os, re, sys, subprocess, wave, array, math, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'max_voice_make.py'), encoding='utf-8').read(); ns = {'os': os, 're': re, 'shutil': shutil, 'subprocess': subprocess, 'math': math, 'wave': wave, 'array': array}
exec(re.search(r"^NAME = .*$", src, re.M).group(0), ns); exec(re.search(r"^LINES = \{.*?^\}", src, re.M | re.S).group(0), ns); exec(src[src.index('def syllables'):src.index('def speed_up')], ns)
RATE = float(os.environ.get('MAXVOICE_RATE', '4.7')); SIL = float(os.environ.get('SIL', '1.2'))
fn, out = sys.argv[1], sys.argv[2]; keys = sys.argv[3:] or list(ns['LINES']); os.makedirs(out, exist_ok=True)
txt = lambda k: (lambda t: (t if isinstance(t, str) else t[0]).replace('{name}', ns['NAME']))(ns['LINES'][k])
log = subprocess.run(['ffmpeg', '-i', fn, '-af', 'silencedetect=n=-38dB:d=%s' % SIL, '-f', 'null', '-'], capture_output=True, text=True).stderr
dur = float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', log).expand(r'\1 \2 \3').split()[0]) * 3600 + float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', log).group(2)) * 60 + float(re.search(r'Duration: (\d+):(\d+):([\d.]+)', log).group(3))
st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
segs = []; pos = 0.0
for s, e in zip(st, en):
    if s - pos > 0.3: segs.append((pos, s))
    pos = e
if dur - pos > 0.3: segs.append((pos, dur))
print('found %d pieces for %d lines' % (len(segs), len(keys)))
if len(segs) != len(keys): sys.exit('The counts differ, so nothing was cut. Try SIL=0.9 or SIL=1.6 python3 ... or make another take. Pieces (s): ' + ', '.join('%.1f-%.1f' % x for x in segs))
for k, (a, b) in zip(keys, segs):
    raw = os.path.join(out, k + '_raw.wav'); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', fn, '-ss', '%.2f' % max(0, a - 0.1), '-to', '%.2f' % (b + 0.15), raw], check=True)
    r0 = ns['syllables'](txt(k)) / max(0.3, b - a); f = min(1.6, max(1.0, (3.6 if k == 'fade' else RATE) / r0))
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', 'atempo=%.3f,equalizer=f=180:t=q:w=1:g=3' % f, os.path.join(out, k + '.wav')], check=True); os.remove(raw)
    print('%-10s %5.1fs  natural %.2f syl/s  x%.2f -> %.2f' % (k, b - a, r0, f, r0 * f))
