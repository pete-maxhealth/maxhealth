"""Persona 409 (rewritten v3.10.1542): Settings > Data. Pete 27 Nov: the Export tick list (Select all, Save to Downloads, Send to another app) belongs behind the Phone to phone card, and Import must not point at "the Export list".
Covers: the export controls sit inside the Phone to phone card in a fold that starts shut, Import says nothing about the Export list and its "?" names the files and the Downloads folder, Share still reads the ticks,
the fold keeps its open/shut state after a re-render, survives reload, Spanish. Invented data, demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay').style.display='none'"); ev("startDemoMode('doris')"); page.wait_for_timeout(1800)
    for rnd in (1, 2):
        ev("switchTabById('import')"); page.wait_for_timeout(700)
        if not ev("!!document.querySelector('#imp-qr-wrap #exportFilesFold #bulkDsList')"): f.add('BUG', f'{rnd}: export tick list is not inside the Phone to phone card fold')
        if ev("document.getElementById('exportFilesFold').open"): f.add('BUG', f'{rnd}: export fold should start shut')
        if ev("!!document.querySelector('#imp-qr-wrap').parentElement.querySelector('#bulkImportCan')"): f.add('BUG', f'{rnd}: Import should not sit in the Phone to phone card')
        if not ev("['Select all','Unselect all','Save to Downloads','Send to another app'].every(t=>document.getElementById('exportFilesFold').innerText.includes(t))"): f.add('BUG', f'{rnd}: export controls missing from the fold')
        if ev("document.querySelectorAll('#bulkDsList input.bulkDs').length") < 12: f.add('BUG', f'{rnd}: too few export ticks')
        can = ev("(document.getElementById('bulkImportCan')||{}).textContent||''")
        if 'Export list' in can or 'Export' in ev("(document.getElementById('bulkImportFileInput').parentElement.innerText.split('Open a file')[0])"): f.add('BUG', f'{rnd}: Import still points at the Export list')
        if 'Downloads' not in can: f.add('BUG', f'{rnd}: Import does not say where the files are')
        ev("document.querySelector('#bulkImportCan [onclick*=bulkimportcan]').click()"); page.wait_for_timeout(300)
        h = ev("(document.getElementById('help-bulkimportcan')||{}).textContent||''")
        for w in ('Downloads', 'maxedhealth_export_', 'master_', 'library.csv', 'maxhealth_backup_', 'Nothing is added until you confirm'):
            if w not in h: f.add('BUG', f'{rnd}: import help missing "{w}"')
        if not ev("!!document.getElementById('bulkImportFileInput')"): f.add('BUG', f'{rnd}: Open a file button missing')
        # open the fold, tick only Recipes, Share reads it, fold stays open after a re-render
        ev("document.getElementById('exportFilesFold').open=true; mhBulkSelect(false); document.querySelector('#bulkDsList .bulkDs[value=recipes]').checked=true; renderDataImportCards()"); page.wait_for_timeout(300)
        if not ev("document.getElementById('exportFilesFold').open"): f.add('BUG', f'{rnd}: fold shut itself on re-render')
        ev("mhBulkSelect(false); document.querySelector('#bulkDsList .bulkDs[value=recipes]').checked=true"); ev("mhxOpenFromData()"); page.wait_for_timeout(500)
        sh = ev("Object.keys(_mhx.sel).filter(k=>_mhx.sel[k])")
        if sh != ['recipes']: f.add('BUG', f'{rnd}: Share did not read the ticks: {sh}')
        ev("mhxClose()"); page.wait_for_timeout(200)
        if rnd == 1: page.reload(); page.wait_for_timeout(1800); ev("document.getElementById('onboardingOverlay').style.display='none'"); ev("startDemoMode('doris')"); page.wait_for_timeout(1800)
    ev("mhLangSet('es')"); page.wait_for_timeout(2500); ev("switchTabById('import')"); page.wait_for_timeout(600)
    if 'Se puede traer' not in ev("document.getElementById('bulkImportCan').innerText"): f.add('BUG', 'Spanish lead missing')
    if 'Elige qué enviar' not in ev("document.getElementById('exportFilesFold').innerText"): f.add('BUG', 'Spanish fold title missing')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
