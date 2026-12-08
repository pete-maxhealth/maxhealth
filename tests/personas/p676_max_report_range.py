"""Persona 676 (v3.10.1682): Max opens Reports with a spoken date range ("show my reports for the last 90 days", "this month", "this year", "all time", "last 45 days") using the SAME range control as the pills and Custom dates. Nothing saved or changed; an unknown range says so and stays put.
NOT covered: the phone microphone, other languages."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(700)
    act = lambda: ev("(document.querySelector('[id^=\"rpt-range-\"].active')||{}).id")
    say('show my reports for the last 90 days')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-insights', '1: did not go to Insights')
    chk(act() == 'rpt-range-90' and ev("_rptRange") == 90, '2: 90 days pill not set: %s' % act())
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '3: sheet should close')
    say('reports for last week'); chk(ev("_rptRange") == 7 and act() == 'rpt-range-7', '4: last week')
    say('open reports for this month'); chk(ev("_rptRange") == 30, '5: this month')
    say('reports for all time'); chk(ev("_rptRange") == 0 and act() == 'rpt-range-all', '6: all time')
    say('reports for the last 45 days')
    chk(ev("_rptRange") == -1 and act() == 'rpt-range-custom', '7: 45 days should use Custom: %s' % act())
    fr, to = ev("document.getElementById('rptDateFrom').value"), ev("document.getElementById('rptDateTo').value")
    chk(ev(f"Math.round((new Date('{to}')-new Date('{fr}'))/86400000)") == 44, '8: custom span should be 45 days inclusive: %s to %s' % (fr, to))
    say('reports for this year'); fr = ev("document.getElementById('rptDateFrom').value")
    chk(fr.endswith('-01-01') and ev("_rptRange") == -1, '9: this year should start 1 Jan: ' + fr)
    say('reports for the last 2 weeks'); chk(ev("document.getElementById('rptDateTo').value") != '' and ev("_rptRange") == -1, '10: 2 weeks = custom 14 days')
    say('reports for the colour blue')
    o = ev("document.getElementById('mhMaxOut').innerText"); chk('did not understand' in o.lower(), '11: unknown range message: ' + o[:120])
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '12: sheet should stay open on an unknown range')
    say('open reports'); chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-insights', '13: plain "open reports" broke')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
