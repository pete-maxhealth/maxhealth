"""Persona 773 (v3.10.1863): Max's microphone tries the phone's other guesses (maxAlternatives) until one is a command it knows, and every silent failure
(no result, network, no microphone, blocked) gets a message and a line on the not-heard list. Done with a FAKE recogniser: it proves the app's handling, NOT how well a real phone hears.
Covers the round mic button and the mic in the Max sheet. NOT covered: Hey Max listening beyond its wake-word pick (not exercised here), a real phone's accuracy."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
FAKE = """
window.__sr = {made: [], script: null};
class FakeSR { constructor(){ this.maxAlternatives = 1; window.__sr.made.push(this); }
  start(){ const s = window.__sr.script || {}; setTimeout(() => { try { this.onstart && this.onstart();
    if (s.error) { this.onerror && this.onerror({error: s.error}); }
    else if (s.alts) { const r = s.alts.map(t => ({transcript: t, confidence: .5})); this.onresult && this.onresult({resultIndex: 0, results: [Object.assign(r, {isFinal: true})]}); }
    this.onend && this.onend(); } catch (e) { window.__sr.err = String(e); } }, 30); }
  stop(){} abort(){} }
window.SpeechRecognition = FakeSR; window.webkitSpeechRecognition = FakeSR;
"""
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); ctx.add_init_script(FAKE)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); localStorage.setItem('mh_max_miss_on','1'); localStorage.removeItem('mh_max_missed')")
    ev("window._toasts=[]; const _st = showToast; showToast = (m, ...a) => { window._toasts.push(String(m)); return _st(m, ...a); }")
    empty = "(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()"; items = lambda: ev("mhShopLoad().items.map(i=>i.name.toLowerCase())"); missed = lambda: [x['p'] for x in ev("mhMaxMissGet()")]
    def tap(script):
        ev("s=>{window.__sr.script=s}", script); ev("mhMaxFabTap()"); pg.wait_for_timeout(500)
    # 1 the top guess is wrong, a lower one is a command: it runs once
    ev(empty); tap({'alts': ['aid tea bags to my shopping list', 'add tea bags to my shopping list', 'at tea bags to my shopping list']})
    chk(ev("window.__sr.made[0].maxAlternatives") == 5, '1a: the round mic did not ask for 5 alternatives'); n = [i for i in items() if 'tea bags' in i]; chk(len(n) == 1, f'1b: expected tea bags added once, got {items()}')
    chk(not any('tea bags' in x for x in missed()), f'1c: a guess that worked was put on the missed list {missed()}')
    # 2 the top guess works: later guesses never run
    ev(empty); tap({'alts': ['add milk to my shopping list', 'add silk to my shopping list']}); chk(items() == ['milk'], f'2: only the top guess should run {items()}')
    # 3 no guess is understood: the top guess is on the list once, none of the others
    ev("localStorage.removeItem('mh_max_missed')"); tap({'alts': ['blorp wibble', 'blurp wobble', 'blorb wibble']}); m = missed(); chk(m == ['blorp wibble'], f'3: expected only the top guess on the list {m}')
    # 4 a question for Ask AI is used only when no guess is a command
    ev(empty); ev("window._asked=null; mhMaxAskAi = t => { window._asked = t; }")
    tap({'alts': ['why is my weight going up this month', 'add eggs to my shopping list']}); chk(items() == ['eggs'] and ev("window._asked") is None, f'4a: a command guess should beat an Ask AI guess {items()} {ev("window._asked")}')
    ev(empty); tap({'alts': ['why is my weight going up this month', 'why is my weight going up this months']}); chk(ev("window._asked") == 'why is my weight going up this month', f'4b: with no command, the top question goes to Ask AI {ev("window._asked")}')
    # 5 silent failures now speak and are listed
    for code, frag in (('network', 'could not be reached'), ('audio-capture', 'No microphone'), ('service-not-allowed', 'blocked'), ('language-not-supported', 'recognise that language')):
        ev("localStorage.removeItem('mh_max_missed')"); ev("window._toasts=[]"); tap({'error': code}); m = missed()
        chk(len(m) == 1 and m[0].startswith('🎤') and code in m[0], f'5a: {code} not on the list {m}'); chk(any(frag in t for t in ev('window._toasts')), f'5b: {code}: no message shown {ev("window._toasts")}')
    ev("localStorage.removeItem('mh_max_missed')"); tap({}); m = missed(); chk(len(m) == 1 and 'no-result' in m[0], f'6: nothing came back should be listed once {m}')
    ev("localStorage.removeItem('mh_max_missed')"); tap({'error': 'aborted'}); chk(missed() == [], '7: an abort (the person tapped stop) must stay silent')
    # 8 the mic in the Max sheet
    ev(empty); ev("localStorage.removeItem('mh_max_missed')"); ev("mhMaxOpen()"); pg.wait_for_timeout(300)
    ev("s=>{window.__sr.script=s}", {'alts': ['aid cheese to my shopping list', 'add cheese to my shopping list']}); ev("mhMaxMic()"); pg.wait_for_timeout(600)
    chk(items() == ['cheese'], f'8a: the sheet mic did not use the lower guess {items()}'); chk(ev("window.__sr.made[window.__sr.made.length-1].maxAlternatives") == 5, '8b: the sheet mic did not ask for alternatives')
    ev("localStorage.removeItem('mh_max_missed')"); ev("s=>{window.__sr.script=s}", {'error': 'network'}); ev("mhMaxMic()"); pg.wait_for_timeout(400); m = missed(); chk(len(m) == 1 and 'network' in m[0], f'8c: sheet mic error not listed {m}')
    chk(not errs and not ev("window.__sr.err"), f'9: page errors {errs} {ev("window.__sr.err")}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
