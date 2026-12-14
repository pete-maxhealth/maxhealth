"""Persona 716 (Max, 14 Dec 2026, Pete: Max should learn from what it misses): the private "what Max did not catch" list. Off by default (nothing kept); on: a missed phrase is kept once,
shown in Settings, Copy list gives the phrases, Clear empties it, the list is left out of backups, handled phrases are never listed. Also reports tests/voice/missed_cases.json: how many phrases
Max still misses and which now work (information, not a failure). NOT covered: a real microphone or clipboard permission."""
import sys, json, os; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    run = lambda t: ev("(t=>{mhMaxRoute(t)})(%s)" % json.dumps(t))
    run('flibbertigibbet wobble'); chk(ev("localStorage.getItem('mh_max_missed')") is None, '1: kept a phrase while the switch is off')
    ev("localStorage.setItem('mh_max_miss_on','1')")
    run('flibbertigibbet wobble'); run('Flibbertigibbet   Wobble'); run('open library'); run('add milk to my shopping list')
    got = ev("JSON.parse(localStorage.getItem('mh_max_missed')||'[]')")
    chk(len(got) == 1 and got[0]['p'].lower() == 'flibbertigibbet wobble', f'2: expected one missed phrase kept once, got {got}')
    for i in range(45): run(f'zzzz nonsense {i}')
    chk(len(ev("JSON.parse(localStorage.getItem('mh_max_missed'))")) == 40, '3: list is not capped at 40')
    chk('mh_max_missed' not in ev("Object.keys(_collectBackupSettings())"), '4: the missed list is in the backup')
    ev("mhMaxMissRender()")
    chk('zzzz nonsense 44' in ev("document.getElementById('maxMissList').innerText"), '5: list not shown in Settings')
    chk(ev("document.getElementById('maxMissBox').style.display") != 'none', '5b: list box hidden while switched on')
    ev("window._clip=null; navigator.clipboard.writeText=t=>{window._clip=t;return Promise.resolve()}"); ev("mhMaxMissCopy()"); pg.wait_for_timeout(200)
    clip = ev("window._clip"); chk(clip and 'zzzz nonsense 44' in clip and clip.strip().startswith('['), f'6: Copy list gave {clip!r}')
    ev("mhMaxMissClear()"); chk(ev("localStorage.getItem('mh_max_missed')") is None and 'Nothing yet' in ev("document.getElementById('maxMissList').innerText"), '7: Clear list did not empty it')
    ev("document.getElementById('settingMaxMiss').checked=false; mhMaxMissPrefSave()"); chk(ev("document.getElementById('maxMissBox').style.display") == 'none', '8: box still shown when switched off')
    chk(ev("SITE_SEARCH_SETTINGS.some(e => /did not catch/i.test(e.label) && e.key === 'set-maxfab')"), '9: not findable in the settings search')
    # information: phrases people missed earlier
    mp = os.path.join(root, 'tests', 'voice', 'missed_cases.json') if os.path.exists(os.path.join(root, 'tests', 'voice', 'missed_cases.json')) else os.path.join(os.path.dirname(__file__), '..', 'voice', 'missed_cases.json')
    try: cases = [c['phrase'] for c in json.load(open(mp, encoding='utf-8'))]
    except Exception: cases = []
    still, now = [], []
    for ph in cases:
        r = ev("(t=>{const o=mhMaxRoute(t);return !!(o&&o.handled)})(%s)" % json.dumps(ph)); (now if r else still).append(ph)
    print(f'INFO missed_cases: {len(cases)} phrases, still missed {len(still)}, now working {len(now)}'); [print('  still missed:', p) for p in still[:20]]; [print('  now works:', p) for p in now[:20]]
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
