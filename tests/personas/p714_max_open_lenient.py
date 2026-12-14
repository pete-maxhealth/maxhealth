"""Persona 714 (Max, 14 Dec 2026, Pete: "open (whatever) only needs an e.g. library"): screens open however they are said (opened my library, library please, can you show me statistics),
non-screen phrases are NOT taken as navigation, and the sheet shows a clearly labelled Premium "Ask anything" block with a ? holding instructions and examples (free: dashed, "coming soon", tap explains).
NOT covered: a real microphone."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
tok = base64.urlsafe_b64encode(json.dumps({'exp': int(time.time()) + 86400 * 30}).encode()).decode().rstrip('=') + '.sig'
CASES = [('opened my library', 'Library'), ('library', 'Library'), ('library please', 'Library'), ('the library screen', 'Library'), ('open library', 'Library'), ('max open my library', 'Library'),
         ('opened statistics', 'Statistics'), ('statistics', 'Statistics'), ('can you show me statistics', 'Statistics'), ('take me to the history', 'History'), ('view reports', 'Reports'),
         ('I want to see trends', 'Trends'), ('open settings', 'Settings'), ('go to today', 'Today'), ('launch shopping list', 'Shop')]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._lastGo=null; window.__go=window.mhMaxGo; window.mhMaxGo=function(sc){window._lastGo=sc&&sc.name; return window.__go(sc)}})()")
    for said, want in CASES:
        ev("window._lastGo=null"); ev("(t=>{mhMaxRoute(t)})(%s)" % json.dumps(said)); got = ev("window._lastGo")
        chk(got == want, f'1: {said!r} opened {got!r}, wanted {want!r}')
    for said in ['log toast', 'add milk to my shopping list', 'what do I still need today', 'why has my weight been flat']:
        ev("window._lastGo=null"); ev("(t=>{mhMaxRoute(t)})(%s)" % json.dumps(said)); got = ev("window._lastGo")
        chk(got is None, f'2: {said!r} wrongly navigated to {got!r}')
    ev("(()=>{window.mhMaxGo=window.__go})()")
    # Premium block
    ev("mhMaxOpen()"); pg.wait_for_timeout(400)
    html = ev("document.getElementById('mhMaxSayings').innerText")
    chk('ASK ANYTHING' in html and 'PREMIUM' in html.upper() and 'COMING SOON' in html.upper(), '3: free sheet lacks the labelled Premium block')
    chk(ev("document.querySelectorAll('#mhMaxSayings .mh-q').length") >= 1, '3b: no ? on the Premium block')
    ev("document.querySelector('#mhMaxSayings .mh-max-chip[style*=dashed]').click()"); pg.wait_for_timeout(300)
    chk('Premium Max' in ev("document.body.innerText"), '3c: tapping a Premium example on the free app did not explain')
    ev(f"localStorage.setItem('mh_licence','{tok}')"); ev("mhMaxRenderSayings()")
    chk('COMING SOON' not in ev("document.getElementById('mhMaxSayings').innerText").upper(), '4: Premium still says coming soon')
    chk(not errs, f'5: page errors {errs}')
    ev("mhMaxClose()"); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
