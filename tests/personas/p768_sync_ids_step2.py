"""Persona 768 (v3.10.1858): sync groundwork step 2. The shopping list, the food library, supplement / symptom / treatment definitions and routines now note when
an item was last changed and remember deletions (side keys only), a shopping item or food with no id gets one worked out from its name (so two devices agree),
and a demo never leaves marks. The items themselves must be unchanged.
NOT covered: any merge or pairing (not built); log entries (still no ids, step 3); real phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
J = json.dumps
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 390, 'height': 844}); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(2000)
    meta = lambda: ev("JSON.parse(localStorage.getItem('mh_sync_meta')||'{}')"); tomb = lambda: ev("JSON.parse(localStorage.getItem('mh_sync_tomb')||'{}')")
    reset = lambda: ev("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    # ---- shopping list
    reset()
    ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()")
    ev("(()=>{const s=mhShopLoad(); mhShopSetAdd(s,'Eggs','manual'); mhShopSetAdd(s,'Butter','manual'); mhShopSave(s);})()")
    sm = meta().get('shopping', {}); items = ev("mhShopLoad().items"); ids = [i['id'] for i in items]
    chk(len(ids) == 2 and set(sm) == set(ids), f'1: shopping items not tracked {list(sm)} vs {ids}')
    ev("(()=>{const s=mhShopLoad(); s.items.find(i=>i.name==='Eggs').amount='12'; mhShopSave(s);})()")
    eid = [i['id'] for i in ev("mhShopLoad().items") if i['name'] == 'Eggs'][0]; bid = [i for i in ids if i != eid][0]
    sm2 = meta()['shopping']; chk(sm2[eid]['ed'] > 0 and sm2[eid]['h'] != sm[eid]['h'], '2: edited shopping item not stamped'); chk(sm2[bid] == sm[bid], '3: untouched shopping item re-stamped')
    ev("mhShopRemove(%s)" % J(bid)); chk(any(x['id'] == bid for x in tomb().get('shopping', [])), f'4: removed shopping item not remembered {tomb()}')
    # item with no id: worked out from shop + name, the same every time, duplicates told apart
    ev("localStorage.setItem('mh_shopping_v1', JSON.stringify({items:[{key:'milk',name:'Milk',cat:'dairy',checked:false,shop:'Asda'},{key:'milk',name:'Milk',cat:'dairy',checked:false,shop:'Asda'},{key:'jam',name:'Jam',cat:'sweet',checked:false,shop:'Asda'}]}))")
    a = [i.get('id') for i in ev("mhShopLoad().items")]
    ev("localStorage.setItem('mh_shopping_v1', JSON.stringify({items:[{key:'milk',name:'Milk',cat:'dairy',checked:false,shop:'Asda'},{key:'milk',name:'Milk',cat:'dairy',checked:false,shop:'Asda'},{key:'jam',name:'Jam',cat:'sweet',checked:false,shop:'Asda'}]}))")
    a2 = [i.get('id') for i in ev("mhShopLoad().items")]
    chk(a == a2 and len(set(a)) == 3 and all(a), f'5: ids for items without one not stable / unique {a} {a2}')
    # ---- library
    reset()
    lib = [{'id': 'l1', 'name': 'Cheddar', 'kcal': 400, 'protein': 25, 'carbs': 1, 'fat': 33, 'portion': '30g'}, {'id': 'l2', 'name': 'Oats', 'kcal': 370, 'protein': 13, 'carbs': 60, 'fat': 7, 'portion': '40g'}]
    ev("saveLibrary(%s)" % J(lib)); lm = meta().get('library', {}); chk({'l1', 'l2'} <= set(lm) and all(lm[k]['ed'] == 0 for k in ('l1', 'l2')), f'6: library not tracked on first save {list(lm)[:5]}')
    ev("(()=>{const l=loadLibrary(); l.find(x=>x.id==='l1').kcal=410; saveLibrary(l);})()"); lm2 = meta()['library']
    chk(lm2['l1']['ed'] > 0 and lm2['l1']['h'] != lm['l1']['h'] and lm2['l2'] == lm['l2'], '7: library edit stamp wrong')
    ev("(()=>{const l=loadLibrary(); saveLibrary(l.filter(x=>x.id!=='l2'));})()"); chk(any(x['id'] == 'l2' for x in tomb().get('library', [])), '8: deleted food not remembered')
    nolib = [{'name': 'Rice', 'kcal': 130, 'portion': '100g'}, {'name': 'Rice', 'kcal': 131, 'portion': '100g'}, {'name': 'Beans', 'kcal': 90, 'portion': '100g'}]
    ev("localStorage.setItem('maxhealth_foods', %s); localStorage.removeItem('mh_library_backup'); localStorage.removeItem('mh_library_b2')" % J(J(nolib)))
    i1 = [x['id'] for x in ev("loadLibrary()")]
    ev("localStorage.setItem('maxhealth_foods', %s)" % J(J(nolib))); i2 = [x['id'] for x in ev("loadLibrary()")]
    chk(i1 == i2 and len(set(i1)) == 3 and all(x.startswith('migrated_') for x in i1), f'9: ids for foods without one not stable / unique {i1} {i2}')
    # ---- definitions and routines
    reset()
    ev("saveSupplementDefs([{id:'s1',name:'Vitamin D',dose:'1',tablets:'1',periods:['morning'],active:true},{id:'s2',name:'Zinc',dose:'1',tablets:'1',periods:['morning'],active:true}])")
    ev("saveSymptomDefs([{id:'y1',name:'Headache',active:true},{name:'Nausea',active:true}])")
    ev("saveTreatmentDefs([{id:'t1',name:'Physio',explanation:'',active:true}])")
    ev("saveRoutines([{id:'r1',name:'Push day',exercises:[]},{name:'Walk',exercises:[]}])")
    m = meta(); chk(set(m.get('supplements', {})) == {'s1', 's2'}, f'10: supplements not tracked {m.get("supplements")}')
    chk(set(m.get('symptoms', {})) == {'y1', 'k:nausea'}, f'11: symptoms (one without an id) not tracked {m.get("symptoms")}')
    chk(set(m.get('treatments', {})) == {'t1'}, '12: treatments not tracked'); chk(set(m.get('routines', {})) == {'r1', 'k:walk'}, f'13: routines not tracked {m.get("routines")}')
    ev("saveSupplementDefs([{id:'s1',name:'Vitamin D',dose:'1',tablets:'1',periods:['morning'],active:true}])"); chk(any(x['id'] == 's2' for x in tomb().get('supplements', [])), '14: removed supplement not remembered')
    # the items carry no extra fields
    chk(all(set(x) <= {'id', 'name', 'active'} for x in ev("JSON.parse(localStorage.getItem('mh_symptom_defs'))")), '15: symptom definitions gained fields')
    chk(ev("JSON.parse(localStorage.getItem('mh_symptom_defs'))[1].id") is None, '16: a definition with no id was given one in storage (should stay as it was)')
    # ---- a demo leaves no marks
    reset(); ev("localStorage.setItem('mh_sync_meta', '{\"stock\":{}}')"); before = ev("localStorage.getItem('mh_sync_meta')") + ev("localStorage.getItem('mh_sync_tomb')||''")
    ev("_demoMode = true; try { saveSymptomDefs([{id:'d1',name:'Demo'}]); saveTreatmentDefs([{id:'d2',name:'Demo'}]); } finally { _demoMode = false; }")
    chk(ev("localStorage.getItem('mh_sync_meta')") + (ev("localStorage.getItem('mh_sync_tomb')") or '') == before, '17: a demo wrote to the sync notes')
    # ---- a broken note never stops saving
    ev("localStorage.setItem('mh_sync_meta','not json'); saveSymptomDefs([{id:'z',name:'Z'}])"); chk(ev("JSON.parse(localStorage.getItem('mh_symptom_defs')).length") == 1, '18: a damaged sync note stopped symptoms saving')
    # ---- size of the notes for a big library
    ev("localStorage.removeItem('mh_sync_meta'); localStorage.removeItem('mh_sync_tomb')")
    ev("saveLibrary(Array.from({length:3000},(_, i)=>({id:'b'+i,name:'Food '+i,kcal:100+i,protein:5,carbs:10,fat:3,portion:'100g'})))")
    kb = ev("localStorage.getItem('mh_sync_meta').length") / 1024; chk(kb < 300, f'19: sync note for 3000 foods is {kb:.0f} KB (too big)')
    print('sync note for 3000 foods: %.0f KB' % kb)
    chk(not errs, f'20: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
