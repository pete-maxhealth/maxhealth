#!/usr/bin/env python3
"""Render a short narration sample with Gemini text-to-speech so Pete can compare it with Alba (Piper).

Run on the phone (Termux) or laptop, where the Gemini key lives. The key is read from the
environment variable GEMINI_API_KEY (type it in the shell, never in a file; this script never prints it).

    GEMINI_API_KEY='your key' python3 tools/video/gemini_tts_sample.py

It asks the API which text-to-speech models exist (names change), uses the first one, and writes
one WAV per voice into /storage/emulated/0/Download (or the current folder if that does not exist).
Text is the opening of the 'When you eat' clip, the same lines Alba reads in c_when_you_eat.py.
Uses only the Python standard library. Cost: pennies (a few short requests).
"""
import base64, json, os, struct, sys, urllib.request, urllib.error, wave

KEY = os.environ.get('GEMINI_API_KEY', '').strip()
if not KEY:
    sys.exit('Set GEMINI_API_KEY first, e.g.  GEMINI_API_KEY=\'...\' python3 tools/video/gemini_tts_sample.py')
BASE = 'https://generativelanguage.googleapis.com/v1beta'
TEXT = ("This is Sam. Do his meal times tell him anything useful? Open Insights, then Reports. "
        "The When you eat card splits his protein, carbs and fat across the day, worked out from the "
        "times he logged his meals. No extra typing.")
STYLE = 'Say the following in a warm, friendly, natural British English accent, as a woman from southern England would speak it, at an unhurried pace: '
VOICES = ['Kore', 'Sulafat', 'Achird', 'Vindemiatrix']   # a spread: firm, warm, friendly, mature
OUTDIR = '/storage/emulated/0/Download' if os.path.isdir('/storage/emulated/0/Download') else '.'


def call(url, body=None):
    req = urllib.request.Request(url, data=None if body is None else json.dumps(body).encode(),
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        sys.exit('Google said %s: %s' % (e.code, e.read().decode()[:400]))


models = [m['name'] for m in call(BASE + '/models?pageSize=200').get('models', []) if 'tts' in m['name'].lower()]
if not models:
    sys.exit('No text-to-speech model listed for this key.')
model = models[0]
print('Using', model, '(others:', ', '.join(models[1:]) or 'none', ')')

for v in VOICES:
    body = {'contents': [{'parts': [{'text': STYLE + TEXT}]}],
            'generationConfig': {'responseModalities': ['AUDIO'],
                                 'speechConfig': {'languageCode': 'en-GB', 'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': v}}}}}
    j = call('%s/%s:generateContent' % (BASE, model), body)
    try:
        part = j['candidates'][0]['content']['parts'][0]['inlineData']
    except (KeyError, IndexError):
        print(v, 'no audio returned:', str(j)[:200]); continue
    data = base64.b64decode(part['data'])
    path = os.path.join(OUTDIR, 'gemini_style_%s.wav' % v)
    if data[:4] == b'RIFF':
        open(path, 'wb').write(data)
    else:                                     # raw 16-bit mono PCM, 24 kHz
        with wave.open(path, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(data)
    print('Wrote', path)
print('Done. Play them and compare with Alba (c_when_you_eat). Tell Max which you prefer.')
