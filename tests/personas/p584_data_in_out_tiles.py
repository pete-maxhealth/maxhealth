"""Persona 584 (v3.10.1543): Settings > Data has two tiles by job. "Move files out" holds the send/save controls (fold inside), "Bring files in" holds the import (files, scan codes, receive by code). Neither refers to the other's list; both collapse and keep state; findable by search; Spanish. Invented data, demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay').style.display='none'"); ev("startDemoMode('doris')"); page.wait_for_timeout(1800)
    ev("switchTabById('import')"); page.wait_for_timeout(700)
    ev("(()=>{const w=document.getElementById('set-databackup-wrap'); if(w) w.style.display='block'})()")
    q = lambda js: ev(js)
    if not q("!!document.querySelector('#set-databackup-wrap #title-imp-in') && !!document.querySelector('#set-databackup-wrap #title-imp-qr')"): f.add('BUG', 'two tiles not both inside the data card')
    if 'Move files out' not in q("document.getElementById('title-imp-qr').textContent"): f.add('BUG', 'out tile title')
    if 'Bring files in' not in q("document.getElementById('title-imp-in').textContent"): f.add('BUG', 'in tile title')
    if not q("!!document.querySelector('#imp-qr-wrap #exportFilesFold #bulkDsList')"): f.add('BUG', 'export list not in the out tile')
    if q("!!document.querySelector('#imp-in-wrap #bulkDsList, #imp-in-wrap #exportFilesFold')"): f.add('BUG', 'export list leaked into the in tile')
    if not q("!!document.querySelector('#imp-in-wrap #bulkImportCan') && !!document.querySelector('#imp-in-wrap #bulkImportFileInput')"): f.add('BUG', 'import not in the in tile')
    if q("/export list/i.test(document.getElementById('imp-in-wrap').textContent)"): f.add('BUG', 'in tile mentions the Export list')
    if q("/import/i.test(document.getElementById('imp-qr-wrap').textContent.replace(/important/ig,'')) && /bring files in/i.test(document.getElementById('imp-qr-wrap').textContent)"): f.add('BUG', 'out tile points at the in tile')
    ev("document.querySelector('#bulkImportFromPhone button').click()"); page.wait_for_timeout(500)
    if q("(_mhx||{}).view") != 'recv' or not q("document.getElementById('mhXferOverlay').style.display==='block'"): f.add('BUG', 'Scan its codes did not open the receive screen: ' + str(q("(_mhx||{}).view")))
    ev("mhxClose()")
    ev("localStorage.setItem('mh_xfer_code','1'); renderDataImportCards()"); page.wait_for_timeout(300)
    btns = q("[...document.querySelectorAll('#bulkImportFromPhone button')].map(b=>b.textContent)")
    if len(btns) != 2: f.add('BUG', f'receive by code button missing {btns}')
    else:
        ev("document.querySelectorAll('#bulkImportFromPhone button')[1].click()"); page.wait_for_timeout(500)
        if q("(_mhx||{}).view") != 'crecv': f.add('BUG', 'Receive by code did not open code entry')
        ev("mhxClose()")
    ev("localStorage.setItem('mh_xfer_code','0'); renderDataImportCards()"); page.wait_for_timeout(300)
    if q("document.querySelectorAll('#bulkImportFromPhone button').length") != 1: f.add('BUG', 'code button shown when code is off')
    # collapse keeps state, independently
    ev("toggleSection('imp-in','imp-in-wrap','imp-in-icon')"); page.wait_for_timeout(200)
    if q("document.getElementById('imp-in-wrap').style.display") != 'none' or q("document.getElementById('imp-qr-wrap').style.display") == 'none': f.add('BUG', 'collapse not independent')
    ev("renderDataImportCards()"); 
    if q("document.getElementById('imp-in-wrap').style.display") != 'none': f.add('BUG', 'redraw reopened the in tile')
    page.reload(); page.wait_for_timeout(1800); ev("switchTabById('import')"); page.wait_for_timeout(700)
    if q("document.getElementById('imp-in-wrap').style.display") != 'none': f.add('BUG', 'in tile state lost on reload')
    ev("toggleSection('imp-in','imp-in-wrap','imp-in-icon')")
    # findable
    hits = q("(typeof SETTINGS_SEARCH_INDEX!=='undefined'?SETTINGS_SEARCH_INDEX:[]).filter(x=>x.key==='imp-in'||x.key==='imp-qr').map(x=>x.label)")
    if not hits: hits = q("(document.documentElement.innerHTML.match(/label: 'Bring files in', key: 'imp-in'/)||[]).length") and ['src']
    if not hits: f.add('BUG', 'tiles not in search list')
    ev("mhLangSet('es')"); page.wait_for_timeout(2500); ev("switchTabById('import')"); page.wait_for_timeout(600)
    if 'Traer archivos' not in q("document.getElementById('title-imp-in').textContent"): f.add('BUG', 'in tile not translated: ' + q("document.getElementById('title-imp-in').textContent"))
    if 'Sacar archivos' not in q("document.getElementById('title-imp-qr').textContent"): f.add('BUG', 'out tile not translated')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
