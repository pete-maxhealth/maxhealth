#!/usr/bin/env python3
"""Voice trial for Max's pod-bay-doors joke (8 Dec 2026, Pete): the pod bay lines read in a soft, slow, calm, deadpan male voice by three of Gemini's male voices, so Pete can listen and choose. Our own delivery style, not an impression of any real actor.
Run on the phone:  cd /storage/emulated/0/maxhealth/app/maxhealth && python3 tools/video/gemini_voice_trial.py
Writes Download/hal_trial/<voice>.wav (three files, about 10 seconds each). Uses the key already kept in ~/.mh_gemini_key."""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0]]                      # keep the narration script's own flags out of this run
import gemini_narration_make as g
LINES = "I'm sorry, Pete. Those doors are staying shut. ... Joking, of course. Everything else here still works."
STYLE = "Say the following in a very soft, slow, calm, unhurried male voice, gently deadpan and almost tender, with a long pause between the sentences. Do not rush: "
VOICES = ['Enceladus', 'Umbriel', 'Charon']
OUT = '/storage/emulated/0/Download/hal_trial' if os.path.isdir('/storage/emulated/0/Download') else 'hal_trial'
os.makedirs(OUT, exist_ok=True)
g.KEY = g.get_key()
req = urllib.request.Request(g.BASE + '/models?pageSize=200', headers={'x-goog-api-key': g.KEY})
models = [m['name'] for m in json.loads(urllib.request.urlopen(req, timeout=60).read()).get('models', []) if 'tts' in m['name'].lower()]
if not models: sys.exit('No text-to-speech model listed for this key.')
g.MODEL = models[0]; print('Using', g.MODEL)
g.narr.STYLE['narrator'] = STYLE
for v in VOICES:
    path = os.path.join(OUT, v + '.wav'); print('making', v, flush=True)
    g.make(v, 'narrator', LINES, path, v)
print('Done. Listen to the three files in Downloads/hal_trial and tell Max which voice you like:', ', '.join(VOICES))
