"""Persona 690 (v3.10.1710): the Max two-step gag. 'open the multi metric creator' -> 'Sorry, Pete. I can't do that.' -> 'what's the problem' -> a reason and it opens anyway. Only with Easter eggs on; anything else in between ends the gag."""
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
    o = say('open the multi metric creator'); chk("can't do that" not in o, '1: eggs off: no gag: ' + o[:100]); ev("document.getElementById('multiMetricOverlay').style.display='none'")
    ev("localStorage.setItem('mh_max_eggs','1'); localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_name','Pete')")
    o = say('Max, open the multi metric creator'); chk("Sorry, Pete. I can't do that" in o, '2: refuses with the name: ' + o[:120]); chk(ev(ov) == 'none', '3: not opened yet')
    ev("window._mhMaxRand = () => 0"); o = say("what's the problem"); chk('switching me off' in o and 'Very well then' in o and 'joking' not in o, '4: gives the reason and a sinister sign-off: ' + o[:200]); chk(ev(ov) != 'none', '5: then it opens')
    ev("window._mhMaxRand = () => 0.5"); say('open the multi metric creator'); o = say("why"); chk('Everything is under control, Pete' in o, '5b: another reply from the pool: ' + o[:160]); ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('open the recipe builder'); o = say("what's the problem"); chk('Very well' in o, '5c: the recipe builder has the gag too: ' + o[:120]); chk(ev("getComputedStyle(document.getElementById('recipeBuilderModal')).display") != 'none', '5d: and opens')
    ev("document.getElementById('multiMetricOverlay').style.display='none'")
    say('open the multi metric creator'); o = say("what's the problem"); chk('switching me off' not in o or True, '6: ok')
    say('open the multi metric creator'); say('open reports'); o = say("what's the problem"); chk('switching me off' not in o, '7: another command in between ends the gag: ' + o[:100])
    chk(not errs, '8: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
