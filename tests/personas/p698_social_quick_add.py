"""Persona 698 (v3.10.1736): Social mode quick-add on Today. On an Occasion or Holiday day with no Social mode running, the day-type picker offers 2 days / 3 days / 1 week; one tap starts Social mode from today, Undo takes it back, Standard days and running occasions hide the row; German labels."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("localStorage.removeItem('mh_social')"); ev("setDayMode('standard', true)"); ev("setDayModeAndTogglePicker('standard')"); pg.wait_for_timeout(200)
        chk(ev("getComputedStyle(document.getElementById('socialQuick')).display") == 'none', f'{w}: hidden on a Standard day')
        ev("setDayModeAndTogglePicker('occasion')"); pg.wait_for_timeout(300)
        txt = ev("document.getElementById('socialQuick').textContent")
        chk(ev("getComputedStyle(document.getElementById('socialQuick')).display") == 'block' and '2 days' in txt and '3 days' in txt and '1 week' in txt, f'{w}: row shows 2 days / 3 days / 1 week on an Occasion day ({txt[:60]})')
        chk(ev("(() => { const r = document.getElementById('socialQuick').getBoundingClientRect(); return r.right <= innerWidth + 1; })()"), f'{w}: row inside the screen width')
        ev("document.querySelectorAll('#socialQuick span')[1].click()"); pg.wait_for_timeout(400)
        l = ev("mhSocialList()")
        chk(len(l) == 1 and l[0]['type'] == 'occasion' and l[0]['start'] == ev("mhSocialIso()") and l[0]['end'] > l[0]['start'], f'{w}: 3-day entry created from today ({l})')
        chk(ev("state.dayMode") == 'occasion' and 'until' in ev("document.getElementById('socialBanner').textContent"), f'{w}: banner shows and today stays Occasion')
        chk(ev("getComputedStyle(document.getElementById('socialQuick')).display") == 'none', f'{w}: row hides once it is running')
        ev("document.querySelector('#toast .toast-undo').click()"); pg.wait_for_timeout(300)
        chk(ev("mhSocialList().length") == 0 and ev("mhSocialActive()") is None, f'{w}: Undo removes it')
        # holiday type and one week
        ev("setDayModeAndTogglePicker('holiday')"); pg.wait_for_timeout(300)
        ev("document.querySelectorAll('#socialQuick span')[2].click()"); pg.wait_for_timeout(300)
        l = ev("mhSocialList()")
        chk(len(l) == 1 and l[0]['type'] == 'holiday' and ev("(new Date(mhSocialList()[0].end) - new Date(mhSocialList()[0].start)) / 86400000") == 6, f'{w}: one week holiday entry ({l})')
        ev("mhSocialDelete(mhSocialList()[0].id)")
        # German labels from the real pack
        import json
        de = json.load(open('lang/de.json'))
        pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        ev("setDayModeAndTogglePicker('occasion')"); ev("setDayModeAndTogglePicker('occasion')"); ev("setDayModeAndTogglePicker('occasion')"); ev("mhSocialRenderQuick()")
        t = ev("document.getElementById('socialQuick').textContent")
        chk('3 Tage' in t and '1 Woche' in t, f'{w}: German labels ({t[:70]})')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
