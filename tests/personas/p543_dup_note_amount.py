"""Persona 543: duplicate note on the food amount screen (v3.10.1491). Covers: a similar library name warns before a second copy; an unrelated name and an exact name do not; works for photo-read, search and barcode amount screens (helper); no page errors."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()")
    ev("saveLibrary([{name:'Zzqx Sweet Blueberry Jam (Good Good)',kcal:32,protein:0,carbs:25,fat:0,per100g:true}])")
    n = lambda s: ev("mhLibNearNote(%r)" % s)
    chk('Zzqx Sweet Blueberry Jam' in n('Zzqx Blueberry Jam (Good Good)'), 'similar name warns')
    chk(n('Zzqx Sweet Blueberry Jam (Good Good)') == '', 'exact name is the same food, no warning')
    chk(n('Cheddar cheese') == '', 'unrelated name quiet')
    chk(n('') == '', 'empty quiet')
    ev("window.callHealthAI=async()=>({ok:true,text:'{\"name\":\"Zzqx Blueberry Jam\",\"brand\":\"Good Good\",\"pack_size\":\"330g\",\"kcal\":32,\"protein\":0,\"carbs\":25,\"fat\":0,\"fibre\":1.8,\"polyols\":19}'});0")
    ev("mh2pStart(); _mh2p.label='B'; mh2pRender(); mh2pRead()"); pg.wait_for_timeout(500)
    chk('already have' in ev("document.getElementById('foodAmountPer100').innerText"), 'photo-read amount screen shows the note')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
