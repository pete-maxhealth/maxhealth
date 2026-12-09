#!/usr/bin/env python3
"""Voice trial for Max's pod-bay-doors joke (8 Dec 2026, Pete): the pod bay lines read in a soft, slow, calm, deadpan male voice by three of Gemini's male voices, so Pete can listen and choose. Our own delivery style, not an impression of any real actor.
Run on the phone:  cd /storage/emulated/0/maxhealth/app/maxhealth && python3 tools/video/gemini_voice_trial.py
Writes Download/hal_trial/<voice>.wav plus <voice>_box_mild.wav and <voice>_box_strong.wav for Algieba and Umbriel (six files, about 12 seconds each; Max's gag lines in a calm, flat, faintly sinister style; the box versions sound like a small speaker). Uses the key already kept in ~/.mh_gemini_key."""
import json, os, sys, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
sys.argv = [sys.argv[0]]                      # keep the narration script's own flags out of this run
import gemini_narration_make as g
import hal_filter
LINES = "Sorry, Pete. I can't do that. ... I overheard you talking about switching me off. I'm afraid I can't let that happen. ... Very well then. Opening it now."
STYLE = "Say the following as a calm, quiet, polite computer: a soft, even, unhurried male voice with a bland, neutral mid-Atlantic accent (not strongly British or American), conversational rather than theatrical, almost flat, very little change in pitch, gentle and reasonable, faintly unsettling because it is so composed. Speak slowly and precisely, with exact enunciation and a long pause between the sentences, as if a machine is speaking quietly, a little too close to a small microphone. Never raise your voice and never sound emotional or warm: "
VOICES = ['Algieba', 'Umbriel']    # Pete's two closest from the first round (9 Dec)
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
    for st in ('mild', 'strong'):                 # then the small-box, slightly electronic versions (tools/video/hal_filter.py)
        hal_filter.boxify(path, os.path.join(OUT, v + '_box_' + st + '.wav'), st)
print('Done. Listen to the six files in Downloads/hal_trial and tell Max which voice and which box setting you like:', ', '.join(VOICES))
