#!/usr/bin/env python3
"""Audition new male narrator voices (30 Nov 2026, Pete: "one new male voice", equal exposure with the others).

    cd /storage/emulated/0/maxhealth/app/maxhealth
    GEMINI_API_KEY='your key' python3 tools/video/voice_audition.py

Makes one short WAV per candidate voice, all reading the same two lines in the narrator style, plus Achird for comparison,
into Download/voice_audition (7 s pause between requests). Python standard library only. Pete picks one by ear; Max adds it to
narr.NARRATORS (or the male rotation) and rebalances every voice to about the same number of clips.
"""
import os, sys, time, json, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import narr, gemini_narration_make as g

CANDIDATES = ['Achird', 'Charon', 'Orus', 'Iapetus', 'Sadaltager', 'Algieba']   # Achird = today's male voice, for comparison
TEXT = ("MaxedHealth is a free app that tracks your food, your health and your kitchen. "
        "Log a meal in a few taps, see how your week is going, and share only what you choose with a carer.")
OUT = os.environ.get('MH_AUDITION_OUT') or ('/storage/emulated/0/Download/voice_audition' if os.path.isdir('/storage/emulated/0/Download') else 'voice_audition')
g.KEY = os.environ.get('GEMINI_API_KEY', '').strip()
if not g.KEY: sys.exit('Set GEMINI_API_KEY first.')
req = urllib.request.Request(g.BASE + '/models?pageSize=200', headers={'x-goog-api-key': g.KEY})
models = [m['name'] for m in json.loads(urllib.request.urlopen(req, timeout=60).read()).get('models', []) if 'tts' in m['name'].lower()]
if not models: sys.exit('No text-to-speech model listed for this key.')
g.MODEL = models[0]; os.makedirs(OUT, exist_ok=True)
for v in CANDIDATES:
    path = os.path.join(OUT, v + '.wav')
    if os.path.isfile(path): print(v, 'already made'); continue
    g.make(v, 'narrator', TEXT, path, v); print(v, 'ok', flush=True); time.sleep(g.PAUSE)
print('Done: %s. Listen, tell Max which one (or two) you like.' % OUT)
