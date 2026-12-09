"""Persona 681 (v3.10.1693): occasional playful quips after "open <screen>", only with Playful replies on, about 1 in 5, name only if set; never when off, never on errors, confirmations, logging or layout changes; translated.
NOT covered: how often it feels right on a real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
QUIPS = ["Off we go", "Consider it done", "There you are", "Easy"]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def toast_has(): return any(q.lower() in ev("document.body.innerText").lower() for q in QUIPS)
    def say(t, rnd):
        ev("window._mhMaxRand = () => %s; (document.getElementById('toast') || {}).textContent = ''" % rnd)
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1200)
    ev("localStorage.setItem('mh_name','Pete Spence')")
    say('open trends', '0'); chk(not toast_has(), '1: Playful off by default: no quip expected')
    ev("localStorage.setItem('mh_max_playful','1')")
    say('open trends', '0'); chk(toast_has() and 'Pete' in ev("document.body.innerText"), '2: with Playful on and a low roll, a quip with the name is expected')
    say('open trends', '0.9'); chk(not toast_has(), '3: a high roll (not 1 in 5) must give no quip')
    ev("localStorage.removeItem('mh_name')"); say('open trends', '0')
    chk(toast_has() and 'Pete' not in ev("document.body.innerText"), '4: no name set: quip without a name')
    ev("localStorage.setItem('mh_name','Pete')")
    for t in ['hide the water card', 'what do I still need today?', 'open reports for the last 90 days', 'log toast']:
        say(t, '0'); chk(not toast_has(), '5: no quip expected for: ' + t)
    say('open the pod bay doors', '0'); chk(not toast_has(), '6: egg lines are separate from quips')
    say('open nonsense', '0'); chk(not toast_has(), '7: no quip on a failure')
    ev("localStorage.setItem('mh_lang','es')"); pg.reload(); pg.wait_for_timeout(3000); ev("localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_name','Pete')")
    say('open trends', '0'); body = ev("document.body.innerText")
    chk(any(q in body for q in ['allá vamos', 'Hecho', 'Aquí tienes', 'Fácil']), '8: quip not translated in Spanish')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
