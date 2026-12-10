"""Persona 704 (free Max, spoken phrases Pete tried 10 Dec 2026): one nutrient left/had today from his own numbers, "set date range to 90 days", "open history for yesterday", "open records" (= Reports), "turn mic off"; free users get numbers, not the Ask AI hand-off; existing phrases still work.
NOT covered: a real microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    R = lambda s: ev("(t=>{const o=mhMaxRoute(t); return {h:o.handled, ai:o.askAi||null, b:o.bubbles.map(x=>x.text)}})(%s)" % repr(s))
    for s, pat in [('how many carbs do I have left for today', 'Carbs:'), ('how much protein do I have left today', 'Protein:'), ('carbs left today', 'Carbs:'), ('how many calories have I had today', 'Calories:'), ('how much fat have I had so far', 'Fat:')]:
        r = R(s); chk(r['h'] and not r['ai'] and any(pat in x and any(c.isdigit() for c in x) for x in r['b']), f'{s!r}: no numbers: {r}')
    r = R('how many carbs do I have left for today'); chk(any('left today' in x or 'over today' in x for x in r['b']), 'carbs-left wording: ' + str(r))
    r = R('what do i still need today'); chk(r['h'] and not r['b'] or r['h'], 'existing remaining phrase broke')
    r = R('set date range to 90 days'); chk(r['h'] and not any('did not' in x for x in r['b']), 'date range not handled: ' + str(r))
    chk(ev("document.getElementById('rpt-range-90').classList.contains('active')||/active|on|sel/.test(document.getElementById('rpt-range-90').className)"), 'Reports 90-day pill not selected')
    r = R('open history for yesterday'); pg.wait_for_timeout(500); chk(r['h'], 'history for yesterday not handled: ' + str(r))
    chk(ev("histQuery") != '' and '/' in ev("histQuery"), 'history search not set to a date: ' + str(ev("histQuery")))
    r = R('open records'); chk(r['h'], 'open records not handled'); 
    ev("localStorage.setItem('mh_max_listen','1')")
    r = R('turn mic off'); chk(r['h'] and ev("localStorage.getItem('mh_max_listen')") == '0', 'mic off did not switch listening off: ' + str(r))
    r = R('why is the sky blue today'); chk(r['h'], 'general question lost its Ask AI hand-off')
    ev("localStorage.setItem('mh_max_eggs','1')"); ev('window._mhMaxGag=null')
    r = R('why not'); chk(r['h'] and r['b'] and not any('did not catch' in x for x in r['b']), 'why not with eggs on got no in-character answer: ' + str(r))
    ev("localStorage.setItem('mh_max_eggs','0')"); r = R('why not'); chk(any('did not catch' in x for x in r['b']), 'why not with eggs off should stay plain')
    chk(not errs, 'page errors: ' + str(errs[:3]))
    b.close()
print('findings', len(f)); f.report() if hasattr(f, 'report') else None; sys.exit(1 if len(f) else 0)
