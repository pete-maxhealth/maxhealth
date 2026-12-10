"""Persona 711 (voice regression, 10 Dec 2026): every phrase the phone actually HEARD (taken from Pete's "heard:" note, accent run) is replayed through the wake-word parser and the Max router. tests/voice/heard_cases.json is the list; add a line for every MISHEARD or WRONG result from VOICE_TEST_SCRIPT.md, then fix until it passes.
expect: handled (wake word accepted and Max understood), unhandled (wake accepted, Max says it did not catch it), ignored (no wake word: must do nothing). Optional: eggs, has_text (regex), not_text.
NOT covered: the real microphone and speech recogniser; this checks what happens AFTER the phone has produced the words."""
import sys, json, os, re; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
cases = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'voice', 'heard_cases.json'), encoding='utf-8'))
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    for c in cases:
        ev("localStorage.setItem('mh_max_eggs','%s')" % ('1' if c.get('eggs') else '0')); ev('window._mhMaxGag=null')
        heard = c['heard']
        w = ev("(t=>{const w=mhMaxWakeParse(t); return w?w.cmd:null})(%s)" % json.dumps(heard))
        # a phrase with no wake word is routed as typed (the Max sheet is open): only the wake parser decides "ignored"
        has_wake = w is not None
        if c['expect'] == 'ignored':
            chk(not has_wake, f'{heard!r}: should be ignored but the wake parser accepted it: {w!r}'); continue
        cmd = w if has_wake else heard
        chk(has_wake or not re.match(r'(?i)^(hey|hi|okay|ok) ', heard), f'{heard!r}: wake word not accepted')
        r = ev("(t=>{const o=mhMaxRoute(t); return {h:o.handled, b:o.bubbles.map(x=>x.text).join(' | ')}})(%s)" % json.dumps(cmd))
        said_miss = 'did not catch' in r['b'].lower()
        if c['expect'] == 'handled': chk(r['h'] and not said_miss, f'{heard!r}: should be understood, got {r}')
        if c['expect'] == 'unhandled': chk(said_miss or not r['h'], f'{heard!r}: should be not understood, got {r}')
        if c.get('has_text'): chk(re.search(c['has_text'], r['b']) is not None, f'{heard!r}: reply lacks /{c["has_text"]}/: {r["b"][:120]}')
        if c.get('not_text'): chk(c['not_text'] not in r['b'].lower(), f'{heard!r}: reply contains {c["not_text"]!r}: {r["b"][:120]}')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
