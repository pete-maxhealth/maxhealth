"""Persona 683 (v3.10.1695): 'run a clinical report for last week and let me read it' is the full Max (Premium). Free Max sets Reports to the range and says so; nothing is generated."""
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
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(1200); return ev("document.getElementById('mhMaxOut').innerText")
    o = say('Max, open reports, run a clinical report for last week and let me read it')
    chk('premium' in o.lower(), '1: says it is Premium: ' + o[:160])
    chk('did not catch' not in o.lower(), '2: not the fallback')
    chk(ev("document.querySelector('#insightstab-reports, [id*=reports]') !== null"), '3: reports exists')
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'none', '4: sheet stays open so the line is read')
    o = say('run a report')
    chk('premium' in o.lower(), '5: no range still says Premium: ' + o[:100])
    o = say('open reports for the last 30 days'); chk('premium' not in o.lower(), '6: plain range command unchanged')
    chk(not errs, '7: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
