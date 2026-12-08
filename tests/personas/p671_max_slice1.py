"""Persona 671 (v3.10.1675): Max slice 1, the free no-AI Max sheet. Footer icons, the Max icon in all six packs, label only under the active tab, tooltips, Max never becomes the active tab,
sheet opens/closes, fixed phrases route (screens, read-outs, layout), unknown phrase gets the fallback, nothing is sent over the network, tab tapping and reload still work.
NOT covered: the phone (press-and-hold), real microphone, translations beyond English."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; reqs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.on('request', lambda r: reqs.append(r.url) if 'localhost' not in r.url and not r.url.startswith('data:') else None)
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("startDemoMode('alex')"); pg.wait_for_timeout(2500)
    chk(ev("document.querySelectorAll('#mainTabRow .tab').length") == 5, '1: five footer tabs')
    chk(ev("[...document.querySelectorAll('#mainTabRow .tab')].map(t=>t.id).join()") == 'maintab-today,maintab-log,maintab-insights,mainbtn-max,maintab-settings', '2: Max sits between Insights and Settings')
    for pack in ('classic', 'outline', 'organic', 'bold', 'neon', 'mono'):
        ev(f"setIconPack('{pack}')"); pg.wait_for_timeout(100)
        chk(ev("document.querySelector('#mainbtn-max svg, #mainbtn-max .mh-tl') !== null") and ev("document.getElementById('mainbtn-max').innerHTML.length") > 20, f'3: Max icon missing in pack {pack}')
        chk(ev("getComputedStyle(document.querySelector('#maintab-log .mh-tl')).display") == 'none', f'4: inactive tab shows a word in {pack}')
        chk(ev("getComputedStyle(document.querySelector('#maintab-today .mh-tl')).display") != 'none', f'5: active tab has no word in {pack}')
    chk(ev("document.getElementById('mainbtn-max').title") == 'Talk to Max' and ev("document.getElementById('mainbtn-max').getAttribute('aria-label')") == 'Talk to Max', '6: tooltip and aria-label say Talk to Max')
    chk('assistant' not in ev("document.getElementById('mainbtn-max').title").lower(), '7: tooltip must not say assistant')
    chk(ev("document.getElementById('maintab-log').title") == 'Log', '8: other tabs carry tooltips too')
    ev("document.getElementById('mainbtn-max').click()"); pg.wait_for_timeout(300)
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'flex', '9: sheet opens')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-today', '10: Max must never become the active tab')
    chk(ev("document.querySelectorAll('#mhMaxSayings .mh-max-chip').length") >= 12, '11: Things you can say chips present')
    def say(t):
        ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(250); return ev("document.getElementById('mhMaxOut').innerText")
    reqs.clear()
    before = ev("document.getElementById('chatScroll').children.length")
    o = say('What do I still need today?'); chk('need today' in o.lower() and 'kcal' in o, '12: read-out from own numbers: ' + o[:120])
    chk(ev("document.getElementById('chatScroll').children.length") == before, '13: Max answers must not land in the Ask chat')
    o = say('hide the water card'); chk('Hidden' in o, '14: layout phrase: ' + o[:100]); chk(ev("getDashboardHidden().includes('water')"), '15: water card really hidden')
    o = say('show the water card'); chk('Showing' in o, '16: undo layout phrase'); chk(not ev("getDashboardHidden().includes('water')"), '17: water card back')
    o = say('purple monkey dishwasher'); chk('did not catch' in o.lower(), '18: fallback: ' + o[:100])
    o = say('open trends'); chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-insights', '19: open trends goes to Insights')
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '20: sheet closes after navigating')
    ev("mhMaxOpen()"); o = say('open the Language settings'); chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-settings', '21: settings search entry opens Settings')
    ev("switchTab('today', document.getElementById('maintab-today'))"); ev("mhMaxOpen()"); say('go to history')
    chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-log', '22: go to history')
    pg.reload(); pg.wait_for_timeout(1800)
    chk(ev("document.querySelectorAll('#mainTabRow .tab.active').length") == 1 and 'mainbtn' not in ev("document.querySelector('#mainTabRow .tab.active').id"), '23: after reload exactly one real tab active')
    for t in ('today', 'log', 'insights', 'settings'):
        ev(f"document.getElementById('maintab-{t}').click()"); pg.wait_for_timeout(150)
        chk(ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-' + t, '24: tab tapping ' + t)
    chk(not [r for r in reqs if 'fonts.g' not in r and 'raw.githubusercontent' not in r], '25: Max must not call out over the network: ' + str(reqs[:3]))
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
