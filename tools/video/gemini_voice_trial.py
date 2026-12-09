#!/usr/bin/env python3
"""Voice trial for Max's pod-bay-doors joke (8 Dec 2026, Pete): the pod bay lines read in a soft, slow, calm, deadpan male voice by three of Gemini's male voices, so Pete can listen and choose. Our own delivery style, not an impression of any real actor.
Run on the phone:  cd /storage/emulated/0/maxhealth/app/maxhealth && python3 tools/video/gemini_voice_trial.py
Writes Download/hal_trial/<voice>.wav plus <voice>_<soft|dark>.wav plus _box_mild and _box_tin1 versions for Algieba (six files, about 12 seconds each; Max's gag lines in a calm, flat, faintly sinister style; the box versions sound like a small speaker). Uses the key already kept in ~/.mh_gemini_key."""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0]]                      # keep the narration script's own flags out of this run
import gemini_narration_make as g
import hal_filter
LINES = "Sorry, Pete... I can't do that... ... I overheard you talking about switching me off... I'm afraid I can't let that happen... ... Very well then... Opening it now..."
STYLES = {   # round four (Pete 9 Dec): "much softer, with slightly elongated last words, more sinister". Two strengths so he can hear how far to go.
    'soft': "Say the following in a very soft, hushed, plummy English voice, close to a whisper, like a quiet machine speaking just to you. Slow and even, almost flat. Draw out the last word of every sentence a little longer than normal, letting it fade and trail away. Faintly condescending and calmly menacing, never angry, never warm: ",
    'dark': "Say the following in an extremely soft, hushed, plummy English voice, barely above a whisper, slow and deliberate, almost without emotion. Stretch the very last word of every sentence out long and low, letting it linger and fade into silence, with a long pause after each sentence. Deeply sinister, patient and superior, chillingly polite, as though you already know how this ends: ",
}
VOICES = ['Algieba']    # Pete's pick after round two (9 Dec): Algieba, mild box, then more synthesised, plummy, condescending, tinny
OUT = '/storage/emulated/0/Download/hal_trial' if os.path.isdir('/storage/emulated/0/Download') else 'hal_trial'
os.makedirs(OUT, exist_ok=True)
g.KEY = g.get_key()
req = urllib.request.Request(g.BASE + '/models?pageSize=200', headers={'x-goog-api-key': g.KEY})
models = [m['name'] for m in json.loads(urllib.request.urlopen(req, timeout=60).read()).get('models', []) if 'tts' in m['name'].lower()]
if not models: sys.exit('No text-to-speech model listed for this key.')
g.MODEL = models[0]; print('Using', g.MODEL)
for v in VOICES:
  for sk, sv in STYLES.items():
    g.narr.STYLE['narrator'] = sv
    path = os.path.join(OUT, v + '_' + sk + '.wav'); print('making', v, sk, flush=True)
    g.make(v, 'narrator', LINES, path, v)
    for st in ('mild', 'tin1'):                         # then the small-box, slightly electronic versions (tools/video/hal_filter.py)
        hal_filter.boxify(path, os.path.join(OUT, v + '_' + sk + '_box_' + st + '.wav'), st)
print('Done. Listen to the six files in Downloads/hal_trial (soft and dark, each clean, mild box and tin1 box) and tell Max which you like:', ', '.join(VOICES))
