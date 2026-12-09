#!/usr/bin/env python3
"""Measures a short speech clip so two voices can be compared by numbers, not by guesswork (Pete, 9 Dec: match the Hal-like voice's tone and speed).
Needs numpy only. Reports: median pitch (Hz), pitch spread (semitones, small = flat/monotone), speech rate (syllable-like beats per second while speaking),
share of the clip that is speech, and the average and longest pause. (Last-word stretching is not measured yet.)
Usage: python3 tools/video/voice_measure.py clip.wav [other.wav ...]   (WAV 16-bit; convert other formats first: ffmpeg -i in.mp4 -ac 1 out.wav)"""
import sys, wave, math
import numpy as np

def load(path):
    with wave.open(path, 'rb') as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes(); raw = w.readframes(n)
    if sw != 2: raise SystemExit('16-bit WAV only')
    a = np.frombuffer(raw, dtype=np.int16).astype(np.float64) / 32768.0
    if ch > 1: a = a.reshape(-1, ch).mean(1)
    return a, sr

def f0_track(a, sr, fmin=60, fmax=300):
    fl, hop = int(sr * 0.04), int(sr * 0.01); lo, hi = int(sr / fmax), int(sr / fmin); out = []
    for i in range(0, len(a) - fl - hi, hop):
        x = a[i:i + fl] - a[i:i + fl].mean()
        if np.sqrt((x ** 2).mean()) < 0.01: out.append(0.0); continue
        ac = np.correlate(x, x, 'full')[fl - 1:]; ac = ac / (ac[0] + 1e-12)
        k = lo + int(np.argmax(ac[lo:hi])); out.append(sr / k if ac[k] > 0.35 else 0.0)
    return np.array(out)

def measure(path):
    a, sr = load(path); dur = len(a) / sr
    f = f0_track(a, sr); v = f[f > 0]
    med = float(np.median(v)) if len(v) else 0.0
    spread = float(np.std(12 * np.log2(v / med))) if len(v) > 5 else 0.0
    hop = int(sr * 0.01); env = np.array([np.sqrt((a[i:i + hop * 2] ** 2).mean()) for i in range(0, len(a) - hop * 2, hop)])
    thr = max(0.02 * env.max(), 0.01); sp = env > thr
    # pauses = silent runs of 150 ms or more between speech
    runs, cur, start = [], 0, None
    for i, s in enumerate(sp):
        if not s: cur += 1
        else:
            if cur >= 15 and start is not None: runs.append(cur * 0.01)
            cur = 0; start = i
    smooth = np.convolve(env, np.ones(5) / 5, 'same'); peaks = int(((smooth[1:-1] > smooth[:-2]) & (smooth[1:-1] > smooth[2:]) & (smooth[1:-1] > thr * 1.5)).sum())
    speak_t = sp.sum() * 0.01
    return {'seconds': round(dur, 1), 'median_pitch_hz': round(med), 'pitch_spread_semitones': round(spread, 2), 'speech_share': round(speak_t / dur, 2),
            'beats_per_second_speaking': round(peaks / max(speak_t, 0.1), 1), 'avg_pause_s': round(float(np.mean(runs)), 2) if runs else 0.0, 'longest_pause_s': round(float(max(runs)), 2) if runs else 0.0}

if __name__ == '__main__':
    if len(sys.argv) < 2: sys.exit(__doc__)
    for p in sys.argv[1:]: print(p); [print('  ', k, v) for k, v in measure(p).items()]
