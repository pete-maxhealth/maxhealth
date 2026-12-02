"""Persona 611: Shopping > Quick list > Hidden suggestions. An entry whose food is no longer in the library (nothing can ever suggest it)
can be deleted for good; an entry for a food that still exists only offers 'show again' (deleting it would bring it back). Survives a reload."""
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
    ev("""(() => { const L = loadLibrary(); L.push({name:'Ketchup', kcal:100, protein:1, carbs:20, fat:0, serving:'15g', gramsPerServing:15}); saveLibrary(L); const k = mhShopKnown().find(y => y.name === 'Ketchup'); window._known = k ? k.key : null; const s = mhShopLoad(); s.never = ['pot', 'boost'].concat(k ? [k.key] : []); mhShopSave(s); mhShopView('quick'); })()""")
    page.wait_for_timeout(500)
    txt = ev("document.body.innerText")
    if 'HIDDEN SUGGESTIONS (3)' not in txt.upper(): f.add('BUG', 'hidden list not shown with 3 entries')
    n_del = ev("[...document.querySelectorAll('span')].filter(e => e.textContent === 'delete' && /mhShopSuggestForget/.test(e.getAttribute('onclick')||'')).length")
    if n_del != 2: f.add('BUG', f'delete should appear on the 2 orphan entries only, found {n_del}')
    ev("mhShopSuggestForget(window._known)"); page.wait_for_timeout(200)
    if ev("mhShopLoad().never.includes(window._known)") is not True: f.add('BUG', 'a food still in the library must not be deletable from the hidden list')
    ev("document.querySelector('[onclick*=mhShopSuggestForget]').click()"); page.wait_for_timeout(300)
    if ev("mhShopLoad().never.length") != 2: f.add('BUG', f'one delete should leave 2 entries: {ev("mhShopLoad().never")}')
    page.reload(); page.wait_for_timeout(2000)
    if ev("mhShopLoad().never.includes('pot') && mhShopLoad().never.includes('boost')") is True: f.add('BUG', 'the deleted entry came back after a reload')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
f.report() if hasattr(f, 'report') else print('findings', len(f.items) if hasattr(f,'items') else 0)
