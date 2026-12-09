#!/usr/bin/env python3
"""Makes a clean voice sound like it is speaking from a small box: a narrow band (no deep bass, no sparkle), a slight hollow room, a little electronic grit and a faint metallic wobble.
Plain Python (wave + math), so it runs on the phone with nothing installed. Used for Max's Hal-flavoured lines (Pete, 9 Dec: "speaking into a small box, slightly electronically artificial, even, sinister").
boxify(src_wav, dst_wav, strength) with strength 'mild', 'strong', 'tin1', 'tin2' or 'synth1'. 'synth1' (Pete's pick, 9 Dec: "very close, I'll go with that") is 'strong' plus a coarse 8 kHz / 8-bit computer-voice pass and a 4 ms metallic ring. PCM 16-bit mono or stereo in, 16-bit mono out, same sample rate."""
import wave, math, struct, array

def _biquad(x, kind, fc, sr, q=0.707):
    w0 = 2 * math.pi * fc / sr; cw, sw = math.cos(w0), math.sin(w0); al = sw / (2 * q)
    if kind == 'hp': b0, b1, b2 = (1 + cw) / 2, -(1 + cw), (1 + cw) / 2
    else: b0, b1, b2 = (1 - cw) / 2, 1 - cw, (1 - cw) / 2
    a0, a1, a2 = 1 + al, -2 * cw, 1 - al
    b0, b1, b2, a1, a2 = b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0
    y = [0.0] * len(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, o; y[i] = o
    return y

def _peak(x, fc, sr, gain_db, q=1.0):
    A = 10 ** (gain_db / 40.0); w0 = 2 * math.pi * fc / sr; cw, sw = math.cos(w0), math.sin(w0); al = sw / (2 * q)
    b0, b1, b2, a0, a1, a2 = 1 + al * A, -2 * cw, 1 - al * A, 1 + al / A, -2 * cw, 1 - al / A
    b0, b1, b2, a1, a2 = b0 / a0, b1 / a0, b2 / a0, a1 / a0, a2 / a0
    y = [0.0] * len(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2, x1, y2, y1 = x1, v, y1, o; y[i] = o
    return y

PRESETS = {
    # Pete 9 Dec, on the mild box: "a bit more synthesised, tinny": narrower, a boost around 2.5 kHz, more grit and a light metallic wobble.
    'tin1':   {'hp': 380, 'lp': 3300, 'bits': 10, 'crush': 0.35, 'trem_hz': 70, 'trem': 0.06, 'echo_ms': 8,  'echo': 0.26, 'drive': 1.8, 'peak_hz': 2500, 'peak_db': 6},
    'tin2':   {'hp': 450, 'lp': 3100, 'bits': 9,  'crush': 0.45, 'trem_hz': 80, 'trem': 0.10, 'echo_ms': 7,  'echo': 0.30, 'drive': 2.0, 'peak_hz': 2600, 'peak_db': 9},
    'mild':   {'hp': 300, 'lp': 3600, 'bits': 11, 'crush': 0.25, 'trem_hz': 0,  'trem': 0.0,  'echo_ms': 9,  'echo': 0.22, 'drive': 1.6},
    'synth1': {'hp': 420, 'lp': 2900, 'bits': 9,  'crush': 0.45, 'trem_hz': 55, 'trem': 0.12, 'echo_ms': 14, 'echo': 0.32, 'drive': 2.2, 'synth': True},
    'synthsoft': {'hp': 360, 'lp': 2600, 'bits': 11, 'crush': 0.15, 'trem_hz': 0, 'trem': 0.0, 'echo_ms': 10, 'echo': 0.22, 'drive': 1.5, 'synth': 'soft'},
    'strong': {'hp': 420, 'lp': 2900, 'bits': 9,  'crush': 0.45, 'trem_hz': 55, 'trem': 0.12, 'echo_ms': 14, 'echo': 0.32, 'drive': 2.2},
}

def synthify(y, sr, soft=False):
    """The computer-voice pass: coarse sample rate, 8-bit grit, 4 ms metallic ring (list of floats in, list out)."""
    k = max(1, round(sr / 8000)); lo = [sum(y[i:i + k]) / len(y[i:i + k]) for i in range(0, len(y), k)]
    mx = 0.25 if soft else 0.5; lo = [(1 - mx) * v + mx * (round(v * 128) / 128) for v in lo]
    z = []
    for i in range(len(lo)):
        nx = lo[i + 1] if i + 1 < len(lo) else lo[i]
        for j in range(k): z.append(lo[i] + (nx - lo[i]) * j / k)
    z = z[:len(y)]; d2 = max(1, int(sr * 0.004)); w = z[:]
    for i in range(d2, len(z)): w[i] += (0.15 if soft else 0.35) * z[i - d2]
    pk = max(1e-9, max(abs(v) for v in w)); return [v * (0.9 / pk) for v in w]

def tighten(src, dst, max_pause=0.5, lead=0.15, tail=0.3):
    """Shortens the long silences Gemini leaves: any pause over max_pause seconds is cut back to it, and the start and end are trimmed to lead / tail seconds. 16-bit PCM in, same format out (mono)."""
    with wave.open(src, 'rb') as w:
        sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes(); raw = w.readframes(n)
    s = array.array('h'); s.frombytes(raw)
    x = [s[i] for i in range(0, len(s), ch)] if ch == 1 else [sum(s[i:i + ch]) // ch for i in range(0, len(s), ch)]
    win = max(1, int(sr * 0.02)); nw = len(x) // win
    e = [math.sqrt(sum(v * v for v in x[i * win:(i + 1) * win]) / win) for i in range(nw)]
    thr = max(0.02 * max(e + [1]), 150); loud = [v > thr for v in e]
    if not any(loud): return
    first = loud.index(True); last = len(loud) - 1 - loud[::-1].index(True)
    keep = []; i = max(0, first - int(lead / 0.02)); end = min(nw, last + 1 + int(tail / 0.02)); run = 0; cap = int(max_pause / 0.02)
    while i < end:
        run = 0 if loud[i] else run + 1
        if run <= cap: keep.append(i)
        i += 1
    out = array.array('h'); [out.extend(x[j * win:(j + 1) * win]) for j in keep]
    with wave.open(dst, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(out.tobytes())

def boxify(src, dst, strength='mild'):
    p = PRESETS[strength]
    with wave.open(src, 'rb') as w:
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes(); raw = w.readframes(n)
    if sw != 2: raise ValueError('16-bit PCM only')
    s = array.array('h'); s.frombytes(raw)
    x = [s[i] / 32768.0 for i in range(0, len(s), ch)] if ch == 1 else [sum(s[i:i + ch]) / (32768.0 * ch) for i in range(0, len(s), ch)]
    x = _biquad(_biquad(x, 'hp', p['hp'], sr), 'lp', p['lp'], sr)
    x = _biquad(_biquad(x, 'lp', p['lp'], sr), 'hp', p['hp'], sr)              # a second pass makes the edges steeper: a small speaker
    if p.get('peak_db'): x = _peak(x, p['peak_hz'], sr, p['peak_db'])      # the tinny edge
    x = [math.tanh(v * p['drive']) for v in x]                                  # soft squash, like a cheap amplifier
    lv = 2 ** (p['bits'] - 1)
    x = [(1 - p['crush']) * v + p['crush'] * (round(v * lv) / lv) for v in x]    # a little digital grit
    if p['trem']:
        x = [v * (1 - p['trem'] + p['trem'] * math.sin(2 * math.pi * p['trem_hz'] * i / sr)) for i, v in enumerate(x)]   # faint metallic wobble
    d = max(1, int(sr * p['echo_ms'] / 1000)); y = x[:]
    for i in range(d, len(x)): y[i] += p['echo'] * x[i - d]                     # the hollow of a small box
    pk = max(1e-9, max(abs(v) for v in y)); y = [v * (0.89 / pk) for v in y]; g = 1.0
    if p.get('synth'): y = synthify(y, sr, p['synth'] == 'soft')
    out = array.array('h', [max(-32767, min(32767, int(v * g * 32767))) for v in y])
    with wave.open(dst, 'wb') as o:
        o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(out.tobytes())

if __name__ == '__main__':
    import sys
    if len(sys.argv) < 3: sys.exit('usage: hal_filter.py in.wav out.wav [mild|strong|tin1|tin2|synth1]')
    boxify(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'mild')
