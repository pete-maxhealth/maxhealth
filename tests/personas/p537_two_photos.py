"""Persona 537: New food from two photos (v3.10.1481). Covers: button in the food search; modal with two slots; label required, front optional; both photos go to the AI in one call; result opens the amount screen with name, brand, per 100g, fibre, polyols, pack-size portion; per-serving-only reply gives a clear warning and nothing is opened; the polyol warning button opens this modal; cancel clears; no page errors. NOT covered: a real camera or real AI reply."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("openFoodSearch && openFoodSearch()") if ev("typeof openFoodSearch==='function'") else ev("document.getElementById('foodSearchOverlay').classList.add('open')"); pg.wait_for_timeout(300)
    chk(ev("!!document.getElementById('mh2pOpen')"), 'button missing'); pg.screenshot(path='/tmp/p537_search.png')
    ev("mh2pStart()"); chk(ev("!!document.getElementById('mh2pModal')"), 'modal')
    import base64,io
    from PIL import Image
    for nm,col in (('a',(200,50,50)),('b',(50,50,200))): Image.new('RGB',(300,200),col).save('/tmp/p537_%s.jpg'%nm)
    for k,nm in (('front','a'),('label','b')):
        with pg.expect_file_chooser() as fc: ev("mh2pPick('%s',true)"%k)
        fc.value.set_files('/tmp/p537_%s.jpg'%nm); pg.wait_for_timeout(500)
    # gallery: pick both at once from the front slot
    ev("_mh2p.front=null;_mh2p.label=null;mh2pRender()")
    with pg.expect_file_chooser() as fc: ev("mh2pPick('front',false)")
    fc.value.set_files(['/tmp/p537_a.jpg','/tmp/p537_b.jpg']); pg.wait_for_timeout(700)
    chk(ev("[!!_mh2p.front,!!_mh2p.label,_mh2p.front!==_mh2p.label]")==[True,True,True], 'two gallery files fill both slots')
    ev("_mh2p.front=null;_mh2p.label=null;mh2pRender()")
    for k,nm in (('front','a'),('label','b')):
        with pg.expect_file_chooser() as fc: ev("mh2pPick('%s',false)"%k)
        fc.value.set_files('/tmp/p537_%s.jpg'%nm); pg.wait_for_timeout(500)
    chk(ev("[!!_mh2p.front,!!_mh2p.label,_mh2p.front!==_mh2p.label]")==[True,True,True] and ev("document.querySelectorAll('#mh2pModal img').length")==2, 'second photo must not replace the first'); ev("mh2pClose(); mh2pStart()"); ev("mh2pRead()"); pg.wait_for_timeout(200)
    chk('label photo first' in ev("document.getElementById('mh2pMsg').innerText"), 'label required message')
    pg.screenshot(path='/tmp/p537_modal.png')
    ev("window.__calls=[]; window.callHealthAI=async(p,o)=>{window.__calls.push(o.images.length); return {ok:true,text:'{\"name\":\"Sweet Blueberry Jam\",\"brand\":\"Good Good\",\"pack_size\":\"330g\",\"kcal\":32,\"protein\":0,\"carbs\":25,\"fat\":0,\"fibre\":1.8,\"polyols\":19,\"sat_fat\":0,\"sugars\":4.7,\"salt\":0}'}};0")
    ev("_mh2p.front='AAAA'; _mh2p.label='BBBB'; mh2pRender(); mh2pRead()"); pg.wait_for_timeout(500)
    chk(ev("window.__calls")==[2], 'one call with two images: ' + str(ev("window.__calls")))
    t = ev("document.getElementById('foodAmountPer100').innerText"); chk('19g polyols' in t and '1.8g fibre' in t and '25g C' in t, 'amount line: ' + t)
    chk('Good Good' in ev("document.getElementById('foodAmountName').textContent"), 'name/brand'); chk(not ev("!!document.getElementById('mh2pModal')"), 'modal closed')
    chk('330' in ev("document.getElementById('foodAmountView').innerText"), 'pack-size portion offered')
    pg.screenshot(path='/tmp/p537_amount.png')
    ev("window.callHealthAI=async()=>({ok:true,text:'{\"error\":\"per serving only\"}'});0"); ev("mh2pStart(); _mh2p.label='B'; mh2pRender(); mh2pRead()"); pg.wait_for_timeout(400)
    chk('per-serving' in ev("document.getElementById('mh2pMsg').innerText") and ev("!!document.getElementById('mh2pModal')"), 'per-serving refusal')
    ev("mh2pClose()"); chk(ev("_mh2p.label")==None, 'cleared')
    ev("mhPolyolLabelPhoto()"); chk(ev("!!document.getElementById('mh2pModal')"), 'polyol button opens modal')
    chk('mh2pStart()' in ev("document.getElementById('foodSearchOrdTools').innerHTML"), 'import-line tools offer the two-photo box')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
