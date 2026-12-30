"""Persona 851 (v3.10.1965): a transfer can bring over the other phone's newer cupboard settings, cupboard removals and food library removals. Only when ticked; counts keep the old
newer-wins rule; locked foods are never removed; Undo puts everything back. NOT covered: a real phone, the QR / code / file carriers (same pack)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m); J = json.dumps
FOOD = lambda i, n, **k: dict({'id': i, 'name': n, 'kcal': 100, 'protein': 5, 'carbs': 5, 'fat': 5, 'portion': '100g'}, **k)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); errs = []
    def phone():
        pg = b.new_context(viewport={'width': 360, 'height': 780}, service_workers='block').new_page(); pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); pg.evaluate("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb'); window._mhLibQuiet=true"); return pg
    A, B = phone(), phone(); a, bb = A.evaluate, B.evaluate
    lib = [FOOD('f1', 'Rice Pudding'), FOOD('f2', 'Oat Cakes'), FOOD('f3', 'Brown Sauce', locked=True)]
    for q in (a, bb):
        q("saveLibrary(%s)" % J(lib))
        q("(()=>{['Rice Pudding','Oat Cakes','Tinned Peas'].forEach(n=>mhStockTrack(n,{base:'each',shop:'Tesco'}));})()")
    A.wait_for_timeout(100)
    a("(()=>{mhStockUntrack(mhShopKey('Oat Cakes')); mhStockTrack('Tinned Peas',{base:'each',shop:'Asda'}); saveLibrary(loadLibrary().filter(x=>x.id==='f1'));})()")
    pk = a("mhxCollect({stock:true, library:true})")
    pl = bb("mhxPlan(%s)" % J(pk)); ss, ls = pl['stock'].get('sync'), pl['library'].get('sync')
    chk(ss and [x['name'] for x in ss['update']] == ['Tinned Peas'] and ss['update'][0]['fields'] == {'shop': 'Asda'} and [x['name'] for x in ss['remove']] == ['Oat Cakes'] and ss['on'] is False, f'1: stock sync {ss}')
    chk(ls and [x['name'] for x in ls['remove']] == ['Oat Cakes'] and ls['on'] is False, f'2: library removals (locked Brown Sauce must stay out) {ls}')
    old = dict(pk); old.pop('sync'); po = bb("mhxPlan(%s)" % J(old)); chk(po['stock'].get('sync') is None and po['library'].get('sync') is None, '3: pack without notes offered changes')
    snap = lambda: bb("({s:Object.values(mhStockLoad().items).map(i=>i.name+':'+i.shop).sort().join(), l:loadLibrary().map(x=>x.name).sort().join()})")
    s0 = snap(); bb("mhxApply(%s)" % J(pl)); chk(snap() == s0, f'4: unticked transfer changed something {s0} {snap()}')
    pl = bb("mhxPlan(%s)" % J(pk)); bb("mhxOpenWith(%s)" % J(pl)); B.wait_for_timeout(300); txt = B.inner_text('#mhXferOverlay')
    chk(txt.count('Also bring over') == 2 and 'Oat Cakes' in txt and 'Add to this phone' in txt, f'5: review {txt[:500]!r}')
    B.screenshot(path='/tmp/lay/sync.png')
    for bx in B.query_selector_all('#mhXferOverlay input[type=checkbox]'): bx.check()
    r = bb("mhxApply(_mhx.plan)"); chk(not r.get('failed') and r['stockRemoved'] == 1 and r['stockSettings'] == 1 and r['libraryRemoved'] == 1, f'6: result {r}')
    s1 = snap(); chk(s1 == {'s': 'Rice Pudding:Tesco,Tinned Peas:Asda', 'l': 'Brown Sauce,Rice Pudding'}, f'7: after {s1}')
    chk('Oat Cakes' in bb("mhStockRemovedLoad().map(x=>x.it.name).join()"), '8: not in Recently removed')
    again = bb("mhxPlan(%s)" % J(pk)); chk(again['stock'].get('sync') is None and again['library'].get('sync') is None, f'9: offered again {again["stock"].get("sync")} {again["library"].get("sync")}')
    bb("mhxUndo()"); B.wait_for_timeout(500); chk(snap() == s0 and 'Oat Cakes' not in bb("mhStockRemovedLoad().map(x=>x.it.name).join()"), f'10: undo {snap()} != {s0}')
    # my later change beats their removal
    B.wait_for_timeout(100); bb("mhStockTrack('Oat Cakes',{base:'each',shop:'Aldi'})"); pl = bb("mhxPlan(%s)" % J(pk)); chk(not (pl['stock'].get('sync') or {}).get('remove'), '11: a food I changed after their removal was offered for removal')
    chk(not errs, f'12: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
