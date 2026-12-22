#!/usr/bin/env python3
"""Make the Gemini narration WAVs for every demo clip (run on Pete's phone or laptop: this sandbox cannot reach Google).

    cd <the maxhealth app folder>
    python3 tools/video/gemini_narration_make.py            # all clips (asks for the key once, hidden, then keeps it in ~/.mh_gemini_key)
    GEMINI_API_KEY='your key' python3 tools/video/gemini_narration_make.py move sleep  # only these clips
    python3 tools/video/gemini_narration_make.py --list                                # show what would be made, no key needed

It reads every narration line out of the clip scripts (no separate list to go stale), picks the voice per clip with
narr.py (persona = Achird, narrator = Kore / Sulafat / Vindemiatrix by clip name), and writes <key>.wav files into
OUT (default Download/gemini_narration). Lines already made are skipped, so it is safe to rerun after an interruption
or a script edit; only new or changed lines cost anything. Python standard library only.

Then zip the folder and send it to Max in chat:  cd <Download> && python3 -m zipfile -c gemini_narration.zip gemini_narration
"""
import ast, base64, glob, http.client, json, os, re, sys, time, urllib.error, urllib.request, wave

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import narr

OUT = os.environ.get('MH_NARR_OUT') or ('/storage/emulated/0/Download/gemini_narration' if os.path.isdir('/storage/emulated/0/Download') else 'gemini_narration')
PAUSE = float(os.environ.get('MH_NARR_PAUSE', '7'))   # seconds between requests (per-minute limits)
BASE = 'https://generativelanguage.googleapis.com/v1beta'
STANDALONE = {'c_when_you_eat.py': 'when_you_eat', 'c_carer_view.py': 'carer_view', 'c_pep_logging.py': 'pep_logging'}


def get_key():
    """The Gemini key: GEMINI_API_KEY, else ~/.mh_gemini_key, else ask once (typing is hidden) and keep it in ~/.mh_gemini_key (30 Nov 2026)."""
    k = os.environ.get('GEMINI_API_KEY', '').strip()
    if k: return k
    p = os.path.expanduser('~/.mh_gemini_key')
    if os.path.isfile(p):
        k = open(p).read().strip()
        if k: return k
    import getpass
    k = getpass.getpass('Paste your Gemini key (it will not show as you type), then press Enter: ').strip()
    if not k: sys.exit('No key entered.')
    with open(p, 'w') as f: f.write(k)
    try: os.chmod(p, 0o600)
    except OSError: pass
    print('Key kept in', p, '(next time it is read from there).')
    return k


def lines_of(path):
    """[(clip, role, text)] for one clip script, read by AST (nothing is run)."""
    src = open(path, encoding='utf-8').read(); tree = ast.parse(src); fn = os.path.basename(path)
    out, clip = [], STANDALONE.get(fn)
    if fn == 'c_flagship_duo.py':     # the two-voice film: its lines are written to flagship_duo_lines.json by `FLAGSHIP_LINES_ONLY=1 python3 c_flagship_duo.py`
        j = os.path.join(os.path.dirname(path), 'flagship_duo_lines.json')
        return [('flagship_duo', r, t) for r, t in json.load(open(j))] if os.path.isfile(j) else []
    if fn == 'c_voice_logging.py':
        looped = set()       # speak('alan', words) inside `for words in [..literal..]:`
        for n in ast.walk(tree):
            if isinstance(n, ast.For) and isinstance(n.target, ast.Name):
                for c in ast.walk(n):
                    if isinstance(c, ast.Call) and getattr(c.func, 'id', '') == 'speak' and len(c.args) == 2 \
                            and isinstance(c.args[1], ast.Name) and c.args[1].id == n.target.id:
                        looped.add(id(c))
                        try: out += [('voice_logging', ast.literal_eval(c.args[0]), t) for t in ast.literal_eval(n.iter)]
                        except Exception: print('  !! could not read a looped speak() in', fn)
        for n in ast.walk(tree):
            if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'speak' and len(n.args) == 2 and id(n) not in looped:
                try: out.append(('voice_logging', ast.literal_eval(n.args[0]), ast.literal_eval(n.args[1])))
                except Exception: print('  !! could not read a speak() line in', fn)
        return out
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'run_clip' and n.args:
            try: clip = ast.literal_eval(n.args[0])
            except Exception: pass
    for n in tree.body:
        if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'LINES' for t in n.targets):
            try: texts = ast.literal_eval(n.value)
            except Exception: print('  !! could not read LINES in', fn); continue
            out += [(clip, *t) if isinstance(t, tuple) else (clip, 'alba', t) for t in texts]   # (role, text) pairs for the two-voice flagship_duo
    # h.speak('alan', 'words') calls inside a clip's steps (2 Dec 2026): the persona's own spoken lines and extra narrator lines; 'device' (the app's own spoken replies) now gets a plain Gemini voice too (narr.DEVICE_VOICE)
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and getattr(n.func, 'attr', '') == 'speak' and len(n.args) >= 2:
            try:
                role, text = ast.literal_eval(n.args[0]), ast.literal_eval(n.args[1])
                if role in ('alan', 'alba', 'device') and clip: out.append((clip, role, text))
            except Exception: pass
    # 22 Dec 2026: c_hands_busy speaks through cmd(h, said, heard, reply), so read those literals too (they were invisible to the maker, so never voiced)
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and getattr(n.func, 'id', '') == 'cmd' and len(n.args) >= 3 and clip:
            for role, arg in (('alan', n.args[1]),) + ((('device', n.args[3]),) if len(n.args) > 3 else ()):
                try: text = ast.literal_eval(arg)
                except Exception: continue
                if text: out.append((clip, role, text))
    if out and not clip: print('  !! no clip name found for', fn)
    return out


def all_lines(only):
    res = []
    for p in sorted(glob.glob(os.path.join(HERE, 'c_*.py'))):
        for clip, role, text in lines_of(p):
            if clip and (not only or clip in only): res.append((clip, role, text))
    return res


def make(voice, role, text, path, key, clip=None):
    body = {'contents': [{'parts': [{'text': (narr.style_for(clip, role) if clip else narr.STYLE['persona' if role == 'alan' else ('device' if role == 'device' else 'narrator')]) + text}]}],
            'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': {'languageCode': 'en-GB',
                                 'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}}}}
    for attempt in range(10):
        req = urllib.request.Request('%s/%s:generateContent' % (BASE, MODEL), data=json.dumps(body).encode(),
                                     headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
        try:
            with urllib.request.urlopen(req, timeout=180) as r: j = json.loads(r.read())
            data = base64.b64decode(j['candidates'][0]['content']['parts'][0]['inlineData']['data'])
            break
        except urllib.error.HTTPError as e:
            msg = e.read().decode()
            if e.code == 429:
                if 'PerDay' in msg or 'per day' in msg.lower():
                    raise SystemExit('Google says the DAILY limit is used up for this model. Rerun later (it skips lines already made).\n' + msg[:600])
                m = re.search(r'retry in ([0-9.]+)s|"retryDelay": *"([0-9.]+)s"', msg)
                wait = float(next(g for g in m.groups() if g)) + 2 if m else 30
                print('  rate limited, waiting %ds (attempt %d/10)' % (wait, attempt + 1), flush=True); time.sleep(wait); continue
            if e.code in (500, 503) and attempt < 9: time.sleep(5 * (attempt + 1)); continue
            raise SystemExit('Google said %s: %s' % (e.code, msg[:600]))
        except (http.client.HTTPException, ConnectionError, TimeoutError, urllib.error.URLError, OSError) as e:   # 8 Dec 2026: a dropped connection (RemoteDisconnected) is retried, not fatal
            if attempt < 9: print('  connection dropped (%s), retrying %d/10' % (type(e).__name__, attempt + 1), flush=True); time.sleep(5 * (attempt + 1)); continue
            raise SystemExit('Connection kept dropping. Rerun later: it skips lines already made.')
        except (KeyError, IndexError):
            if attempt < 9: time.sleep(3); continue
            raise SystemExit('No audio returned for: ' + text[:60])
    else:
        raise SystemExit('Gave up after 10 tries. Rerun later: it skips lines already made.')
    tmp = path + '.part'
    if data[:4] == b'RIFF': open(tmp, 'wb').write(data)
    else:
        with wave.open(tmp, 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(data)
    os.replace(tmp, path)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    items = all_lines(set(args))
    todo = []
    for clip, role, text in items:
        v = narr.voice_for(clip, role); k = narr.key(v, text, role, clip)
        path = os.path.join(OUT, k + '.wav')
        if not os.path.isfile(path): todo.append((clip, role, text, v, k, path))
    _m = [a[8:] for a in sys.argv if a.startswith('--match=')]   # 8 Dec 2026: --match="words" makes only the lines containing those words
    if _m: todo = [t for t in todo if _m[0].lower() in t[2].lower()]
    print('%d lines in %d clips; %d already made; %d to make into %s' % (
        len(items), len({c for c, _, _ in items}), len(items) - len(todo), len(todo), OUT))
    if '--zip' in sys.argv:   # zip every already-made line of the named clip(s), nothing else (1 Dec 2026)
        import zipfile
        have = [os.path.join(OUT, narr.key(narr.voice_for(c, r), t, r, c) + '.wav') for c, r, t in items]
        have = [h for h in have if os.path.isfile(h)]
        zp = os.path.join(os.path.dirname(OUT.rstrip('/')) or '.', 'gemini_%s_all.zip' % '_'.join(args or ['clips']))
        with zipfile.ZipFile(zp, 'w') as z:
            for h in have: z.write(h, os.path.basename(h))
        print('%d of %d lines zipped into %s' % (len(have), len(items), zp)); sys.exit(0)
    if '--list' in sys.argv:
        for clip, role, text, v, k, _ in todo: print('  %-16s %-12s %s' % (clip, v, text[:70]))
        sys.exit(0)
    KEY = get_key()
    if not todo: sys.exit('Nothing to do.')
    os.makedirs(OUT, exist_ok=True)
    req = urllib.request.Request(BASE + '/models?pageSize=200', headers={'x-goog-api-key': KEY})
    models = [m['name'] for m in json.loads(urllib.request.urlopen(req, timeout=60).read()).get('models', []) if 'tts' in m['name'].lower()]
    if not models: sys.exit('No text-to-speech model listed for this key.')
    MODEL = models[0]; print('Using', MODEL)
    made = []
    def small_zip():
        # 1 Dec 2026 (Pete: the whole folder is too big): a zip of ONLY the lines made in this run, next to the folder
        if not made: return
        import zipfile
        zp = os.path.join(os.path.dirname(OUT.rstrip('/')) or '.', 'gemini_new_lines.zip')
        with zipfile.ZipFile(zp, 'w') as z:
            for pth in made: z.write(pth, os.path.basename(pth))
        print('Small zip of the %d new lines (send this one to Max): %s' % (len(made), zp))
    try:
        for i, (clip, role, text, v, k, path) in enumerate(todo, 1):
            make(v, role, text, path, k, clip); made.append(path); print('%d/%d %s (%s) ok' % (i, len(todo), clip, v), flush=True)
            time.sleep(PAUSE)
    finally:
        small_zip()
    print('Done. Send Max the small zip above (not the whole folder).')
