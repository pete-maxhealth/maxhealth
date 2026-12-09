"""Persona 694 (v3.10.1717): the Max mic button on every screen. One tap, say 'open history' (or anything Max understands) and it happens without opening the Max sheet; answers/choices open the sheet; unsupported browsers open the sheet; the button can be hidden in Settings and stays hidden after reload."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
FAKE = """window._said = 'open history'; window.SpeechRecognition = function() { this.start = () => { setTimeout(() => { this.onstart && this.onstart(); setTimeout(() => { this.onresult && this.onresult({ results: [[{ transcript: window._said }]] }); this.onend && this.onend(); }, 50); }, 10); }; this.stop = () => {}; };"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000); ev(FAKE)
    vis = "(()=>{const e=document.getElementById('mhMaxFab'); const r=e.getBoundingClientRect(); return getComputedStyle(e).display!=='none' && r.width>10 && r.top>=0 && r.bottom<=innerHeight && r.left>=0 && r.right<=innerWidth})()"
    sheet = "getComputedStyle(document.getElementById('mhMaxModal')).display"
    active = "[...document.querySelectorAll('.tab.active')].map(e=>e.id).join(',')"
    for tab in ['today', 'log', 'insights', 'settings']:
        ev(f"switchTab('{tab}',document.getElementById('maintab-{tab}'))"); pg.wait_for_timeout(250); chk(ev(vis), f'1: button visible on {tab}')
    for start in ['today', 'insights', 'settings']:
        ev(f"switchTab('{start}',document.getElementById('maintab-{start}'))"); pg.wait_for_timeout(250)
        ev("window._said='open history'"); ev("mhMaxFabTap()"); pg.wait_for_timeout(500)
        chk(ev(active) == 'maintab-log' and ev(sheet) == 'none', f'2: from {start}, "open history" goes to Log and the sheet stays shut: ' + ev(active) + ev(sheet))
        chk(ev("document.getElementById('histEntries').getBoundingClientRect().height") > 50, f'3: History is showing from {start}')
    ev("window._said='open settings'"); ev("mhMaxFabTap()"); pg.wait_for_timeout(500); chk(ev(active) == 'maintab-settings', '4: open settings')
    ev("window._said='what can i say'"); ev("mhMaxFabTap()"); pg.wait_for_timeout(500); chk(ev(sheet) != 'none', '5: an answer opens the sheet: ' + ev(sheet))
    ev("mhMaxClose()"); ev("window._said='blah blah gibberish'"); ev("mhMaxFabTap()"); pg.wait_for_timeout(500); chk(ev(sheet) != 'none', '6: not understood opens the sheet')
    ev("mhMaxClose(); window.SpeechRecognition = undefined; window.webkitSpeechRecognition = undefined"); ev("mhMaxFabTap()"); pg.wait_for_timeout(300); chk(ev(sheet) != 'none', '7: no voice support: opens the sheet to type'); ev("mhMaxClose()")
    ev(FAKE); ev("switchTab('settings',document.getElementById('maintab-settings'))"); pg.wait_for_timeout(300)
    chk(ev("(()=>{const c=document.getElementById('settingMaxFab'); mhMaxFabPrefLoad(); return c.checked})()") is True, '8: Settings switch starts on')
    ev("document.getElementById('settingMaxFab').checked = false; mhMaxFabPrefSave()"); chk(not ev(vis), '9: hidden when switched off')
    pg.reload(); pg.wait_for_timeout(2500); chk(not ev(vis), '10: stays hidden after reload')
    ev("mhMaxFabPrefLoad(); document.getElementById('settingMaxFab').checked = true; mhMaxFabPrefSave()"); chk(ev(vis), '11: back on')
    chk(ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'set-maxfab')") is True and ev("!!document.getElementById('title-set-maxfab')"), '12: findable in Settings search and has its section')
    chk(not errs, '13: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
