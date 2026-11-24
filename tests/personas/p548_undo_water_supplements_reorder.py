"""Persona 548 (v3.10.1500): water Reset and supplements Clear all now ask AND offer the toast Undo; Today's supplement list has a Reorder toggle (up/down per time of day) that matches Settings. Demo-style invented data only."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    ctx = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(2500); ev = page.evaluate
    ev("state.onboarded=true; saveState(); var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; window.__msgs=[]; window.appConfirm=function(m,y){window.__msgs.push(String(m)); y&&y();}")
    # --- water Reset + Undo
    ev("state.waterToday=750; state.waterLast=Date.now(); saveState(); updateDashboard()")
    ev("resetWater()"); page.wait_for_timeout(300)
    ev("state.waterToday") == 0 or f.add('FAIL', 'water reset did not reset')
    page.locator('#toast .toast-undo').count() or f.add('FAIL', 'water reset: no Undo on toast')
    page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(300)
    ev("state.waterToday") == 750 or f.add('FAIL', 'water Undo did not put 750ml back: %s' % ev("state.waterToday"))
    page.reload(); page.wait_for_timeout(1500); ev("window.appConfirm=function(m,y){y&&y();}")
    ev("state.waterToday") == 750 or f.add('FAIL', 'water Undo not saved across reload: %s' % ev("state.waterToday"))
    # reset again and let it stand
    ev("resetWater()"); page.wait_for_timeout(300); page.reload(); page.wait_for_timeout(1500)
    ev("state.waterToday") == 0 or f.add('FAIL', 'water reset did not survive reload when not undone')
    # --- supplements Clear all + Undo (defs AND log come back together)
    ev("localStorage.setItem('mh_supplement_defs', JSON.stringify([{id:'sa',name:'Vitamin D',dose:'1000 IU',periods:['morning'],active:true},{id:'sb',name:'Magnesium',dose:'200mg',periods:['morning'],active:true},{id:'sc',name:'Fish oil',dose:'1g',periods:['evening'],active:true}])); localStorage.setItem('mh_supplement_log', '{\"30/10/26\":{\"x\":1}}')")
    d0 = ev("localStorage.getItem('mh_supplement_defs')"); l0 = ev("localStorage.getItem('mh_supplement_log')")
    ev("window.__msgs=[]; window.appConfirm=function(m,y){window.__msgs.push(String(m)); y&&y();}")
    ev("switchTabById('manage')"); page.wait_for_timeout(500)
    ev("(()=>{const b=[...document.querySelectorAll('button')].find(e=>/clear all/i.test(e.innerText)&&(e.getAttribute('onclick')||'').includes('supplement')); b&&b.click()})()"); page.wait_for_timeout(400)
    ev("localStorage.getItem('mh_supplement_defs')") is None and ev("localStorage.getItem('mh_supplement_log')") is None or f.add('FAIL', 'Clear all left supplement data')
    msgs = ev("window.__msgs"); (msgs and 'Undo' in msgs[-1] and 'cannot be undone' not in msgs[-1]) or f.add('FAIL', 'Clear all message wrong: %s' % msgs)
    page.locator('#toast .toast-undo').count() or f.add('FAIL', 'Clear all: no Undo on toast')
    page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(400)
    ev("localStorage.getItem('mh_supplement_defs')") == d0 or f.add('FAIL', 'Undo did not restore supplement list')
    ev("localStorage.getItem('mh_supplement_log')") == l0 or f.add('FAIL', 'Undo did not restore the taken log')
    # --- symptoms and treatments Clear all + Undo
    for nm, keys, word in [('symptoms', ['mh_symptom_defs', 'mh_symptom_log'], 'symptom'), ('treatments', ['mh_treatment_defs', 'mh_treatment_log'], 'treatment')]:
        ev("([a,b])=>{localStorage.setItem(a, JSON.stringify([{id:'z1',name:'Test'}])); localStorage.setItem(b, JSON.stringify({'30/10/26':{z1:2}}))}" if False else "0"); page.evaluate("([a,b])=>{localStorage.setItem(a, JSON.stringify([{id:'z1',name:'Test'}])); localStorage.setItem(b, JSON.stringify({'30/10/26':{z1:2}}))}", keys)
        before = [ev("localStorage.getItem('%s')" % k) for k in keys]
        ev("switchTabById('manage')"); page.wait_for_timeout(400); ev("window.__msgs=[]")
        ev("(w=>{const b=[...document.querySelectorAll('button')].find(e=>/clear all/i.test(e.innerText)&&(e.getAttribute('onclick')||'').includes(w)); b&&b.click()})('%s')" % word); page.wait_for_timeout(400)
        any(ev("localStorage.getItem('%s')" % k) is not None for k in keys) and f.add('FAIL', nm + ': Clear all left data')
        page.locator('#toast .toast-undo').count() or f.add('FAIL', nm + ': no Undo on toast')
        page.locator('#toast .toast-undo').count() and page.click('#toast .toast-undo'); page.wait_for_timeout(400)
        [ev("localStorage.getItem('%s')" % k) for k in keys] == before or f.add('FAIL', nm + ': Undo did not restore list and log')
    # --- Reorder on Today's list
    ev("localStorage.setItem('mh_supplement_defs', '[{\"id\":\"sa\",\"name\":\"Vitamin D\",\"dose\":\"1000 IU\",\"periods\":[\"morning\"],\"active\":true},{\"id\":\"sb\",\"name\":\"Magnesium\",\"dose\":\"200mg\",\"periods\":[\"morning\"],\"active\":true}]')")
    ev("switchTabById('today')"); page.wait_for_timeout(300); ev("document.getElementById('view-supplements').classList.add('active'); renderSupplements()")
    page.locator('button:has-text("Reorder")').count() or f.add('FAIL', 'no Reorder button on the supplements list')
    ev("document.querySelectorAll('#supplementsContent .mh-mv').length") == 0 or f.add('FAIL', 'arrows shown before Reorder is switched on')
    page.locator('button:has-text("Reorder")').count() and page.locator('button:has-text("Reorder")').first.click(); page.wait_for_timeout(300)
    n = ev("document.querySelectorAll('#supplementsContent .mh-mv').length"); n or f.add('FAIL', 'Reorder on: no arrows')
    names0 = ev("[...document.querySelectorAll('#supplementsContent [onclick^=\"toggleSupplement\"] div[style*=\"font-weight:500\"]')].map(e=>e.innerText)")
    # first period with 2+ items: move the first row down
    moved = ev("""(()=>{const per=['morning','midday','evening','bedtime'];const defs=loadSupplementDefs().filter(s=>s.active!==false);
      for(const p of per){const it=_sortedPeriodItems(defs.filter(s=>(s.periods||[s.period]).includes(p)),p); if(it.length>1){window.__p=p;window.__a=it[0].id;window.__b=it[1].id; moveSupplementInPeriod(it[0].id,p,'down'); return true}} return false})()""")
    if not moved: f.add('NOTE', 'default list has no period with 2 supplements; reorder not exercised')
    else:
        order = ev("(()=>{const d=loadSupplementDefs().filter(s=>s.active!==false);return _sortedPeriodItems(d.filter(s=>(s.periods||[s.period]).includes(window.__p)),window.__p).map(s=>s.id)})()")
        (order.index(ev("window.__a")) > order.index(ev("window.__b"))) or f.add('FAIL', 'moving down did not change the order')
        page.reload(); page.wait_for_timeout(1500)
        order2 = ev("(()=>{const d=loadSupplementDefs().filter(s=>s.active!==false);return _sortedPeriodItems(d.filter(s=>(s.periods||[s.period]).includes(window.__p||'morning')),window.__p||'morning').map(s=>s.id)})()")
        order2 == order or f.add('FAIL', 'order not kept after reload')
    ev("document.querySelectorAll('#supplementsContent .mh-mv').length") == 0 or f.add('FAIL', 'Reorder mode should be off after reload')
    # tapping an arrow must not tick the supplement
    errs and f.add('JS-exception', errs[0])
print('findings', len(f)); [print(' ', x) for x in f]; sys.exit(1 if [x for x in f if x[0] in ('FAIL', 'JS-exception')] else 0)
