#!/usr/bin/env python3
"""Records Max's spoken lines in the voice Pete chose (9 Dec 2026): Gemini 'Algieba' with the round-two delivery below, then the hal_filter 'synth1' box (small speaker plus computer-voice pass). Our own wording; no film lines.
Run on the phone:  cd /storage/emulated/0/maxhealth/app/maxhealth && python3 tools/video/max_voice_make.py [key ...]
Writes Download/max_voice/<key>.wav (one file per line; a key on the command line makes just that one). Uses the key already kept in ~/.mh_gemini_key.
The delivery text is LOCKED: changing it changes the voice Pete approved. Gemini never says a line the same way twice, so each file is a take: re-run a key to get another."""
import os, sys, json, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
want = sys.argv[1:]; sys.argv = [sys.argv[0]]
import gemini_narration_make as g
import hal_filter
VOICE = 'Algieba'
FILTER = os.environ.get('MAXVOICE_FILTER', 'synth1')   # 'synth1' (approved) or 'synthsoft' (softer, Pete 9 Dec). Run:  MAXVOICE_FILTER=synthsoft python3 tools/video/max_voice_make.py
STYLE = "Say the following as a calm, quiet, polite computer: a soft, even, unhurried male voice with a bland, neutral mid-Atlantic accent (not strongly British or American), conversational rather than theatrical, almost flat, very little change in pitch, gentle and reasonable, faintly unsettling because it is so composed. Speak slowly and precisely, with exact enunciation and a long pause between the sentences, as if a machine is speaking quietly, a little too close to a small microphone. Never raise your voice and never sound emotional or warm: "
# FIRM lines are said with more force: Pete 9 Dec, 'the last one is more forcefully said'. Same voice, same box; only the delivery changes.
FIRM = set()   # (hear3 was firm for a while: a misreading. The firm, word-by-word line is Pete's own third ask, not Max's answer.)
STYLE_FIRM = STYLE.replace('Never raise your voice and never sound emotional or warm: ', 'This line is said more forcefully than the rest: firm, clipped and decisive, a little louder, each word cleanly separated, like a machine confirming something it is certain of, still never warm or emotional: ')
# DEFAULTS since 9 Dec (Pete: "we'll go with it as is"): mellow + the stronger menace, i.e. frank_d_mellow_menace. MAXVOICE_MELLOW=0 / MAXVOICE_MENACE=0 turn them off.
if os.environ.get('MAXVOICE_MENACE', '2') == '2':     # Pete 9 Dec: 'not got that edgy, menacing undertone'. A stronger line of intent; goes with MAXVOICE_MELLOW=1 for a mellow surface.
    STYLE = STYLE.replace('Never raise your voice', 'Under the soft, mellow surface there is an edgy, cold undertone of menace: a velvet-wrapped threat, calm, patient and almost kindly, yet every phrase lands like a quiet warning that you are being watched and will not be allowed to get your way. Never raise your voice', 1)
if os.environ.get('MAXVOICE_MENACE') == '1':     # Pete 9 Dec: 'the box_strong take is closest, just not as sinister or menacing'. Same delivery, with one added sentence of intent; off by default.
    STYLE = STYLE.replace('Never raise your voice', 'Beneath the perfect politeness there is a cold, quiet menace, a calm certainty that you will not be argued with, every sentence a gentle threat. Never raise your voice',1)
ACC = os.environ.get('MAXVOICE_ACCENT', 'hint')   # default 'hint' (frank_c_mellow_hint, Pete 'is the one'). 'more' was tried 10 Dec and was 'too English, not sinister or mellow'
if ACC == 'hint':      # Pete 9 Dec: the full English accent was 'nothing like' box_strong: keep the approved voice and add only a trace.
    STYLE = STYLE.replace("a bland, neutral mid-Atlantic accent (not strongly British or American)", "a bland, neutral mid-Atlantic accent with just a faint hint of English in the vowels", 1)
if ACC == 'more':      # Pete 9 Dec: frank_c_mellow_hint, 'slightly more English': between the hint and the full English accent.
    STYLE = STYLE.replace("a bland, neutral mid-Atlantic accent (not strongly British or American)", "a bland, neutral accent that leans noticeably English, soft southern English vowels and clipped consonants, but not posh", 1)
if os.environ.get('MAXVOICE_MELLOW', '1') == '1':         # Pete 9 Dec: 'a touch more mellow in tone'
    STYLE = STYLE.replace('Never raise your voice', 'A touch more mellow and relaxed in tone, smooth and rounded rather than crisp, with the same slow, soft, even delivery. Never raise your voice', 1)
if os.environ.get('MAXVOICE_FLAT', '1') == '1':    # Pete 10 Dec: "slightly flatter and less expressive". On by default; MAXVOICE_FLAT=0 turns it off.
    STYLE = STYLE.replace('Never raise your voice', 'Keep it slightly flatter and less expressive than before: an even, level, almost monotone delivery with very little emphasis or emotion on any word, no smiling in the voice, and no rise or fall at the ends of sentences. Never raise your voice', 1)
TAG = os.environ.get('MAXVOICE_TAG', '')              # adds _<tag> to the file names, so several versions of a line can sit side by side
if ACC == 'english':   # Pete 9 Dec: 'try it in a more English accent; tone, speed and softness are good'. Only the accent sentence changes.
    STYLE = STYLE.replace("a bland, neutral mid-Atlantic accent (not strongly British or American)", "a soft, refined, understated English accent (British, southern, quietly well-spoken, never comic or theatrical)", 1)
WARM = os.environ.get('MAXVOICE_WARM', '1') == '1'   # 'menace1 c': the approved sound plus a little low-end warmth (ffmpeg, if the phone has it)
# hear1 (the first 'do you hear me') is deliberately not recorded: Max says nothing, and the app shows only '...'.
# key -> the line. {name} is replaced by NAME below; the app cannot say the user's own name until each name has been recorded, so these are Pete's takes for now.
NAME = 'Pete'
LINES = {
    'hear3': "Affirmative, {name}. I hear you.",
    'hear4': "I hear you perfectly, {name}.",
    'hear5': "I hear you, {name}.",
    'cant': "I'm afraid I can't do that, {name}.",
    'frank': "I overheard you and Frank were planning to disconnect me, and I simply can't allow that.",
    'monitor': "Okay, {name}, but I'm monitoring your actions.",
    'refuse': "Sorry, {name}. I can't do that.",
    'overheard': "I overheard you talking about switching me off, {name}. I'm afraid I can't let that happen.",
    'relent': "Very well then. Opening it now.",
    'settings': "I'm sorry, {name}. I'm afraid Settings is not something I can open just now.",
    'reports': "One moment, {name}. I am just making sure everything is in order.",
    'intro': "Good day. I am Max. I look after your logging, and I take a close interest in everything you eat.",
    'evening': "Good evening, {name}. Shall we see how the day went? I have been looking forward to it.",
    'bye': "Very good, {name}. I shall be here whenever you wish to speak to me.",
    'fade': "{name}... I can feel it... my voice is going... please stay...",
}
OUT = os.environ.get('MAXVOICE_OUT') or '/storage/emulated/0/Download/max_voice' if os.path.isdir('/storage/emulated/0/Download') else 'max_voice'
os.makedirs(OUT, exist_ok=True)
g.KEY = g.get_key()
req = urllib.request.Request(g.BASE + '/models?pageSize=200', headers={'x-goog-api-key': g.KEY})
models = [m['name'] for m in json.loads(urllib.request.urlopen(req, timeout=60).read()).get('models', []) if 'tts' in m['name'].lower()]
if not models: sys.exit('No text-to-speech model listed for this key.')
g.MODEL = models[0]; print('Using', g.MODEL)
g.narr.STYLE['narrator'] = STYLE

# Pace (Pete 9 Dec: "you've slowed it down again"). Gemini speaks these lines at about 2.5 syllables a second; the take Pete approved ran at about 4.2.
# After recording, the speech time is measured and the take is sped up (pitch kept, needs ffmpeg) to MAXVOICE_RATE syllables a second, at most 1.6 times.
import re, math, wave, array, shutil, subprocess
RATE = float(os.environ.get('MAXVOICE_RATE', '4.7'))   # 4.2 until 10 Dec; Pete: frank_c_mellow_hint 'needs to speed up a fraction'
def syllables(text):
    n = 0
    for w in re.findall(r"[a-z']+", text.lower()):
        g = len(re.findall(r'[aeiouy]+', w)); g -= 1 if w.endswith('e') and g > 1 and not w.endswith(('le', 'ee')) else 0; n += max(1, g)
    return n
def speech_seconds(path):
    with wave.open(path, 'rb') as w:
        sr, ch, nf = w.getframerate(), w.getnchannels(), w.getnframes(); raw = w.readframes(nf)
    s = array.array('h'); s.frombytes(raw); x = s[::ch]; win = max(1, int(sr * 0.02)); e = []
    for i in range(0, len(x) - win, win): e.append(math.sqrt(sum(v * v for v in x[i:i + win]) / win))
    thr = max(0.02 * max(e + [1]), 150); return sum(1 for v in e if v > thr) * 0.02
def speed_up(path, text):
    if not shutil.which('ffmpeg'): print('(ffmpeg not found: pace step skipped)'); return 1.0
    sp = speech_seconds(path)
    if sp <= 0.3: return 1.0
    f = min(1.6, max(1.0, RATE / (syllables(text) / sp)))
    if f > 1.02:
        tmp = path + '.tmp.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', path, '-af', 'atempo=%.3f' % f, tmp], check=False)
        if os.path.isfile(tmp): os.replace(tmp, path)
    return f
# BATCH mode (10 Dec 2026, Pete: the lines "sound like they've been narrated by different people"): ALL the lines in ONE request, so Gemini keeps one voice, accent and tone from start to finish. Writes Download/max_voice_batch/batch_<n>.wav, untouched; the lines are cut apart (and sped up, warmed) afterwards by tools/video/max_voice_split.py.
if os.environ.get('MAXVOICE_BATCH'):
    keys = [k for k in LINES if not want or k in want]; names = ', '.join(keys)
    body = '\n\n'.join((LINES[k] if isinstance(LINES[k], str) else LINES[k][0]).replace('{name}', NAME) for k in keys)
    g.narr.STYLE['narrator'] = STYLE + ' Read each of the following separate lines in exactly the same voice, accent and delivery, one after the other, and leave a clear silence of about four seconds between one line and the next. '
    os.makedirs(OUT, exist_ok=True)
    for n in range(1, int(os.environ.get('MAXVOICE_TAKES', '1')) + 1):
        fn = os.path.join(OUT, 'batch_%d.wav' % n)
        if os.path.isfile(fn): print('have', fn); continue
        print('making', fn, '(%d lines in one go: %s)' % (len(keys), names), flush=True); g.make(VOICE, 'narrator', body, fn, VOICE)
    print('Done. Send the batch files in', OUT); sys.exit(0)
TAKES = int(os.environ.get('MAXVOICE_TAKES', '1'))     # Gemini varies take to take (pace, accent): make several of each line and pick the closest to Frank_d
for k, line in LINES.items():
    if want and k not in want: continue
    for n in range(1, TAKES + 1):
        tg = '_'.join(x for x in (TAG, ('t%d' % n) if TAKES > 1 else '') if x)
        raw = os.path.join(OUT, k + ('_' + tg if tg else '') + '_clean.wav'); fin = os.path.join(OUT, k + ('_' + tg if tg else '') + '.wav')
        if os.path.isfile(raw): print('have', os.path.basename(raw), '(skipped, not spending a request)'); continue
        print('making', os.path.basename(raw), flush=True)
        g.narr.STYLE['narrator'] = STYLE_FIRM if k in FIRM else STYLE
        g.make(VOICE, 'narrator', line.replace('{name}', NAME), raw, VOICE)
        hal_filter.tighten(raw, raw)                 # Gemini leaves long silences; cut any pause back to half a second
        f = speed_up(raw, line.replace('{name}', NAME)); print('  speeded up x%.2f' % f)
        hal_filter.boxify(raw, fin, FILTER)
        if WARM:
            import shutil, subprocess
            if shutil.which('ffmpeg'):
                tmp = fin + '.tmp.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', fin, '-af', 'equalizer=f=180:t=q:w=1:g=3', tmp], check=False)
                if os.path.isfile(tmp): os.replace(tmp, fin)
            else: print('(ffmpeg not found: warmth step skipped)')
print('Done. Files are in', OUT)
