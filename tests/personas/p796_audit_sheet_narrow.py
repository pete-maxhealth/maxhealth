# p796 (22 Dec 2026): the "Nutrient figures in your library" sheet (Fill everything / Fill the gaps) never scrolls or runs off sideways, even on a very narrow phone and with a very long unbroken food name (Pete's screenshot: text and buttons cut off at the right edge).
import sys; sys.path.insert(0, 'tests/personas')
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
LONG = 'Supercalifragilisticexpialidocious_Organic_Wholegrain_Spelt_Sourdough_Bread_800g_Loaf'
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch()
    for W in (310, 360, 412):
        page = b.new_context(viewport={'width': W, 'height': 640}, service_workers='block').new_page(); ev = page.evaluate
        page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:200]))
        page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(3000)
        ev("(()=>{const lib=loadLibrary(); lib.push({id:'zz1',name:'%s',kcal:250,protein:9,carbs:45,fat:3,portion:'100g'}); lib.push({id:'zz2',name:'%s_no_portion',kcal:250,protein:9,carbs:45,fat:3}); saveLibrary(lib)})()" % (LONG, LONG))
        ev("mhNutrientAudit()"); ev("document.querySelectorAll('#mhAuditModal details').forEach(d => d.open = true)"); page.wait_for_timeout(300)
        r = ev("""(() => { const box = document.getElementById('mhAuditModal').firstElementChild, vw = document.documentElement.clientWidth, bad = [];
          box.querySelectorAll('*').forEach(e => { const r = e.getBoundingClientRect(); if (r.width > 0 && r.right > vw + 1) bad.push(e.tagName + ' ' + (e.textContent || '').trim().slice(0, 25)); });
          return { scrollW: box.scrollWidth, clientW: box.clientWidth, bad: bad.slice(0, 4) }; })()""")
        if r['scrollW'] > r['clientW'] + 1: f.add('BUG', f'{W}px: the sheet scrolls sideways ({r["scrollW"]} > {r["clientW"]})')
        if r['bad']: f.add('BUG', f'{W}px: content runs off the right edge: {r["bad"]}')
        page.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
