"""Persona 695 (v3.10.1717): the toast with Undo (and any toast) must not sit over the box where food is typed (Pete, 9 Dec). Measured on the Log screen at three phone sizes, with the Undo toast showing."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (360, 640), (412, 740), (390, 844)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("switchTab('log',document.getElementById('maintab-log')); switchSubTab('log','log')"); pg.wait_for_timeout(500)
        ev("showToast('Logged 200 g chicken', 'UNDO', () => {}, 8000)"); pg.wait_for_timeout(500)
        r = ev("""(() => { const t = document.getElementById('toast').getBoundingClientRect(); const out = [];
          for (const id of ['foodSearchInput', 'librarySearch']) { const e = document.getElementById(id); if (!e) continue; const c = getComputedStyle(e); const q = e.getBoundingClientRect(); if (c.display === 'none' || !q.width || q.bottom <= 0 || q.top >= innerHeight) continue; out.push([id, Math.round(q.top), Math.round(q.bottom)]); }
          return { toastTop: Math.round(t.top), toastBottom: Math.round(t.bottom), inputs: out, vh: innerHeight }; })()""")
        for id_, top, bot in r['inputs']:
            chk(r['toastBottom'] <= top or r['toastTop'] >= bot, f'{w}x{h}: toast ({r["toastTop"]}-{r["toastBottom"]}) over {id_} ({top}-{bot})')
        chk(r['toastTop'] > 0, f'{w}x{h}: toast on screen: {r}')
        ctx.close()
    chk(not errs, 'page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
