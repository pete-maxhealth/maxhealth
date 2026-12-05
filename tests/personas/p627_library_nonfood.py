"""Persona 627 (v3.10.1614): a Library item can be switched to Non-nutritional (soap) and back. Invented data only."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
LIB = [{'id': 'm1', 'name': 'Dove Original Beauty Bar Soap', 'kcal': 0, 'protein': 0, 'carbs': 0, 'fat': 0, 'portion': '1 bar', 'source': 'import'},
       {'id': 'm2', 'name': 'Greek yoghurt', 'kcal': 97, 'protein': 9, 'carbs': 4, 'fat': 5, 'portion': '100g', 'source': 'manual'}]
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500)
    ev("(function(){var o=document.getElementById('onboardingOverlay'); if(o) o.remove();})()")
    ev("l => localStorage.setItem(LIBRARY_KEY, JSON.stringify(l))", LIB)
    ev("switchTab('log', document.getElementById('maintab-log'))"); ev("switchSubTab('log','library',document.getElementById('logtab-library'))"); page.wait_for_timeout(600); ev("renderLibrary()"); page.wait_for_timeout(500)
    idx = ev("loadLibrary().findIndex(f => /Dove/.test(f.name))")
    if idx < 0: f.add('BUG', '0: setup: soap not in library'); print(list(f)); sys.exit(1)
    ev("i => openLibraryEdit(i)", idx); page.wait_for_timeout(500)
    if not ev("!!document.querySelector('#lib-edit-nf-%d')" % idx): f.add('BUG', '1: no Food / Non-nutritional switch on the edit form')
    if ev("document.getElementById('lib-edit-nf-%d').dataset.nf" % idx) != '0': f.add('BUG', '1b: switch should start on Food')
    ev("document.querySelector('#lib-edit-nf-%d button[data-v=\"1\"]').click()" % idx); page.wait_for_timeout(200)
    hid = ev("[...document.querySelectorAll('#lib-edit-form-%d .mh-nf-hide')].map(x => getComputedStyle(x).display)" % idx)
    if not hid or any(d != 'none' for d in hid): f.add('BUG', '2: nutrition boxes still showing after Non-nutritional: ' + str(hid))
    ev("document.getElementById('lib-edit-kcal-%d').value = ''" % idx)   # no figures at all
    ev("i => saveLibraryEdit(i)", idx); page.wait_for_timeout(500)
    s = ev("loadLibrary().find(f => /Dove/.test(f.name))")
    if not s or s.get('nonFood') is not True: f.add('BUG', '3: not saved as nonFood: ' + str(s))
    if ev("!!findInLibrary('Dove soap')"): f.add('BUG', '4: findInLibrary still matches the soap')
    if ev("findAllInLibrary('Dove').length") != 0: f.add('BUG', '4b: findAllInLibrary still matches the soap')
    if ev("mhAfMissing(loadLibrary().find(f => /Dove/.test(f.name))).length") != 0: f.add('BUG', '5: soap still reported as missing nutrition')
    txt = ev("document.getElementById('lib-item-%d').innerText" % idx)
    if 'Non-nutritional' not in txt: f.add('BUG', '6: card does not say Non-nutritional: ' + txt[:80])
    if 'LOG' in txt.split('EDIT')[0].replace('Non-nutritional', ''): f.add('BUG', '6b: soap card still has a LOG button')
    if ev("!!findInLibrary('Greek yoghurt')") is False: f.add('BUG', '7: normal food no longer found')
    ev("document.getElementById('libraryFilter').value='nonfood'"); ev("renderLibrary()"); page.wait_for_timeout(400)
    names = ev("[...document.querySelectorAll('#libraryIngredientsList .library-item-name')].map(x => x.innerText)")
    if names != ['Dove Original Beauty Bar Soap']: f.add('BUG', '8: Non-nutritional filter shows ' + str(names))
    ev("document.getElementById('libraryFilter').value='all'"); ev("renderLibrary()"); page.wait_for_timeout(300)
    ev("mhNutrientAudit && 1")
    # back to food: old figures return, flag gone
    idx = ev("loadLibrary().findIndex(f => /Dove/.test(f.name))")
    ev("i => openLibraryEdit(i)", idx); page.wait_for_timeout(400)
    if ev("document.getElementById('lib-edit-nf-%d').dataset.nf" % idx) != '1': f.add('BUG', '9: reopened form should show Non-nutritional')
    ev("document.querySelector('#lib-edit-nf-%d button[data-v=\"0\"]').click()" % idx); page.wait_for_timeout(200)
    ev("document.getElementById('lib-edit-kcal-%d').value = '12'" % idx)
    ev("i => saveLibraryEdit(i)", idx); page.wait_for_timeout(500)
    s = ev("loadLibrary().find(f => /Dove/.test(f.name))")
    if s.get('nonFood') or s.get('kcal') != 12: f.add('BUG', '10: switching back to Food failed: ' + str(s))
    # a food still cannot be saved without calories
    j = ev("loadLibrary().findIndex(f => /Greek/.test(f.name))"); ev("i => openLibraryEdit(i)", j); page.wait_for_timeout(400)
    ev("document.getElementById('lib-edit-kcal-%d').value = ''" % j); ev("i => saveLibraryEdit(i)", j); page.wait_for_timeout(300)
    if ev("loadLibrary().find(f => /Greek/.test(f.name)).kcal") != 97: f.add('BUG', '11: a Food saved with no calories')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
