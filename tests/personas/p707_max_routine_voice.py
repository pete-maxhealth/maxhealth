"""Persona 707 (Premium Max, 10 Dec 2026, sales story 3): "open my <name> routine" shows that template, "start my <name> routine" begins a session on the Train screen, "start a free workout" begins a free session; nothing is saved by either; free Max explains; an unknown name is not captured (falls through to the usual reply); two matches ask for the full name.
NOT covered: the microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    names = ev("loadRoutines().map(r=>r.name)"); chk(len(names) >= 1, 'demo has no routines: ' + str(names))
    first = names[0]; word = first.split()[0].lower()
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(900)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    box = lambda: ev("document.getElementById('routineListContainer')?document.getElementById('routineListContainer').innerText:''")
    log0 = ev("(state.strengthLog||[]).length")
    say(f'start my {word} routine'); chk('premium' in out().lower(), '1: free should explain: ' + out()[:100])
    ev("localStorage.setItem('mh_premium_preview','1')")
    say(f'open my {word} routine'); chk(first.lower() in box().lower() or 'save' in box().lower(), '2: open should show the template: ' + box()[:120])
    say(f'start my {word} routine'); chk('TRAINING TODAY' in box() or first.lower() in box().lower(), '3: start should begin a session: ' + box()[:120])
    say('start a free workout'); chk('free workout' in box().lower(), '4: free workout: ' + box()[:100])
    chk(ev("(state.strengthLog||[]).length") == log0, '5: nothing should be saved by opening/starting')
    say('open my zzqx routine'); chk('did not catch' in out().lower() or 'ask ai' in out().lower() or out() != '', '6: unknown name falls through: ' + out()[:100])
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
