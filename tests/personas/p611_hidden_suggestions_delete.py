"""Persona 611 (rewritten v3.10.1673): Shopping > Quick list > Hidden suggestions. Every hidden entry has 'show again' (puts it back) AND 'delete' (real delete:
are-you-sure, gone from the list for good, never reappears under Other, Undo, survives a reload). The food library is never touched."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("localStorage.setItem('mh_onboarded','1')"); page.reload(); page.wait_for_timeout(2000)
    page.evaluate("document.querySelectorAll('[id*=nboard]').forEach(e=>{ if(e.style) e.style.display='none'; })")
    ev = page.evaluate
    ev("switchTab('log'); switchSubTab('log','shop')"); page.wait_for_timeout(600)
    ev("""(() => { const L = loadLibrary(); L.push({name:'Ketchup', kcal:100, protein:1, carbs:20, fat:0, serving:'15g', gramsPerServing:15}); saveLibrary(L); const k = mhShopKnown().find(y => y.name === 'Ketchup'); window._known = k ? k.key : null; const s = mhShopLoad(); s.never = ['pot', 'boost'].concat(k ? [k.key] : []); s.recent = ['pot', 'boost', 'Ketchup']; s.qsrc = 'recent'; mhShopSave(s); mhShopView('quick'); })()""")
    page.wait_for_timeout(500)
    libBefore = ev("loadLibrary().length")
    n_del = ev("[...document.querySelectorAll('span')].filter(e => e.textContent === 'delete' && /mhShopSuggestForget/.test(e.getAttribute('onclick')||'')).length")
    n_show = ev("[...document.querySelectorAll('span')].filter(e => e.textContent === 'show again').length")
    if n_del != 3 or n_show != 3: f.add('BUG', f'1: all 3 hidden rows need delete and show again, found delete {n_del}, show again {n_show}')
    # first row (a library food) deletes too, with a confirm
    ev("document.querySelector('[onclick*=mhShopSuggestForget]').click()"); page.wait_for_timeout(300)
    if ev("mhShopLoad().never.length") != 3: f.add('BUG', '2: delete must ask first (nothing changes before the yes)')
    if not ev("!!document.getElementById('appModalConfirm')"): f.add('BUG', '3: an are-you-sure appears')
    ev("document.getElementById('appModalConfirm').click()"); page.wait_for_timeout(400)
    s = ev("mhShopLoad()")
    if len(s['never']) != 2: f.add('BUG', f'4: one delete leaves 2 hidden entries: {s["never"]}')
    gone = s['gone'][0] if s['gone'] else None
    if not gone: f.add('BUG', '5: the deleted key is remembered as gone')
    if gone and ev(f"mhShopShortlist().some(x => x.key === {gone!r})"): f.add('BUG', '6: a deleted entry must not come back under Other')
    if ev("loadLibrary().length") != libBefore: f.add('BUG', '7: the food library must not change')
    # Undo
    if not ev("[...document.querySelectorAll('*')].some(e => e.children.length === 0 && e.textContent.trim() === 'Undo')"): f.add('BUG', '8: an Undo is offered')
    else:
        ev("[...document.querySelectorAll('*')].find(e => e.children.length === 0 && e.textContent.trim() === 'Undo').click()"); page.wait_for_timeout(400)
        s2 = ev("mhShopLoad()")
        if len(s2['never']) != 3 or s2['gone']: f.add('BUG', f'9: Undo puts the entry back in Hidden suggestions: {s2["never"]} gone {s2["gone"]}')
    # delete again, reload, still gone; show again still works on another
    ev("document.querySelector('[onclick*=mhShopSuggestForget]').click()"); page.wait_for_timeout(300); ev("document.getElementById('appModalConfirm').click()"); page.wait_for_timeout(300)
    page.reload(); page.wait_for_timeout(2000)
    s3 = ev("mhShopLoad()")
    if len(s3['never']) != 2 or len(s3['gone']) != 1: f.add('BUG', f'10: the delete survives a reload: {s3["never"]} gone {s3["gone"]}')
    k0 = s3['never'][0]; ev(f"mhShopSuggestRestore({k0!r})")
    if ev(f"mhShopLoad().never.includes({k0!r})"): f.add('BUG', '11: show again takes it off the hidden list')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
f.report() if hasattr(f, 'report') else print('findings', len(f.items) if hasattr(f,'items') else 0)
