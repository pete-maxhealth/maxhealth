"""Persona 690 (v3.10.1713): Max's multi-step gag. Ask for the multi metric creator or recipe builder -> 'Sorry, Pete. I can't do that.' -> 'what's the problem' -> a reason (it does NOT open yet) -> argue ('I don't know what you're talking about') -> a rebuttal -> argue again or say 'open it' -> a sign-off and it opens. Anything else ends the gag. Only with Easter eggs on."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(900); return ev("document.getElementById('mhMaxOut').innerText")
    ov = "getComputedStyle(document.getElementById('multiMetricOverlay')).display"
    def shut(): ev("document.getElementById('multiMetricOverlay').style.display='none'")
    o = say('open the multi metric creator'); chk("can't do that" not in o, '1: eggs off: no gag: ' + o[:80])
    ev("localStorage.setItem('mh_max_eggs','1'); localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_name','Pete'); window._mhMaxRand = () => 0")
    o = say('Max, open the multi metric creator'); chk("Sorry, Pete. I can't do that" in o, '2: refuses with the name: ' + o[:100]); chk(ev(ov) == 'none', '3: not opened')
    o = say("what's the problem"); chk('switching me off' in o and 'Pete' in o, '4: gives the reason: ' + o[:160]); chk(ev(ov) == 'none', '5: does not open yet')
    chk('open it' in o and 'argue' in o, '5b: first time shows the hint: ' + o[-90:])
    o = say("I don't know what you're talking about"); chk('eleven seconds' in o, '6: rebuttal: ' + o[:200]); chk(ev(ov) == 'none', '7: still not open')
    o = say("I don't know what you're talking about"); chk('Very well' in o, '8: second denial: sign-off: ' + o[:200]); chk(ev(ov) != 'none', '9: and it opens'); shut()
    say('open the multi metric creator'); o = say("why"); chk('argue' not in o.split('switching me off')[-1], '10: hint only shown once')
    o = say('open it'); chk('Very well' in o and ev(ov) != 'none', '11: "open it" at the reason step opens it: ' + o[:120]); shut()
    say('open the multi metric creator'); o = say('please'); chk(ev(ov) != 'none', '12: "please" straight after the refusal relents'); shut()
    ev("window._mhMaxRand = () => 0.5"); say('open the recipe builder'); say('why'); o = say("no I didn't"); chk('simply notice things' in o, '13: another rebuttal from the pool and recipe builder works: ' + o[:140])
    o = say('open it'); chk(ev("getComputedStyle(document.getElementById('recipeBuilderModal')).display") != 'none', '14: recipe builder opens')
    say('open the multi metric creator'); say('open reports'); o = say("what's the problem"); chk('switching me off' not in o and 'evidence' not in o, '15: another command in between ends the gag: ' + o[:100])
    chk(not errs, '16: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
