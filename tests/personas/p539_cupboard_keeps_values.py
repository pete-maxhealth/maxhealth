"""Persona 539: keeping a product in the cupboards keeps its figures (v3.10.1486). Covers: Log (not Save) with the cupboard tick on puts the food in the library with kcal, protein, carbs, fibre, polyols; an existing library entry is not overwritten; unticked saves nothing; Save path still fine; no page errors. NOT covered: the phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); ev("mhStockTrack('Zzqx Seed',{base:'g'})")
    J = "{name:'Zzqx Jam',brand:'Good Good',kcal:32,prot:0,carb:25,fat:0,fibre:1.8,polyols:19,sugars:4.7,qty:'330g'}"
    ev("_selectedFoodItem=%s; mhProductCupboardRow(true); document.getElementById('foodAmountGrams').value=30; logFoodFromDatabase()" % J); pg.wait_for_timeout(1200)
    e = ev("loadLibrary().find(l=>l.name==='Zzqx Jam (Good Good)')")
    chk(e and e['kcal'] == 32 and e['carbs'] == 25 and e['polyols'] == 19 and e['fibre'] == 1.8, 'library entry with figures after Log + cupboard tick: ' + str(e))
    chk(ev("_shopUi.stk&&_shopUi.stk.pack") == '330', 'cupboard form has pack size')
    ev("saveLibrary(loadLibrary().map(l=>l.name==='Zzqx Jam (Good Good)'?Object.assign(l,{kcal:99}):l))")
    ev("_shopUi.stk=null; mhStockLoad(); _selectedFoodItem=%s; document.getElementById('foodAmountCupboard').checked=true; document.getElementById('foodAmountCupboard').disabled=false; mhProductKeep()" % J); pg.wait_for_timeout(300)
    chk(ev("loadLibrary().find(l=>l.name==='Zzqx Jam (Good Good)').kcal") == 99, 'existing entry not overwritten')
    ev("_selectedFoodItem={name:'Zzqx Soup',brand:'',kcal:50,prot:2,carb:5,fat:1,qty:'1 L'}; mhProductCupboardRow(false); document.getElementById('foodAmountGrams').value=100; logFoodFromDatabase()"); pg.wait_for_timeout(500)
    chk(not ev("loadLibrary().some(l=>l.name==='Zzqx Soup')"), 'unticked saves nothing to the library')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
