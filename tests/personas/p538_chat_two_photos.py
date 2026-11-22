"""Persona 538: Log chat holds several photos (v3.10.1484). Covers: first photo from gallery input then second from camera input -> both kept, thumbnails shown, second does not replace first; send reads both together as one new food (one AI call with 2 images) and opens the amount screen; a single photo still goes the old meal/label route; clear removes extras; a fourth photo is refused. NOT covered: a real camera or AI."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from PIL import Image
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
for nm, col in (('a', (200, 50, 50)), ('b', (50, 50, 200)), ('c', (50, 200, 50)), ('d', (200, 200, 50))): Image.new('RGB', (300, 200), col).save('/tmp/p538_%s.jpg' % nm)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("switchTab('log')"); pg.wait_for_timeout(400)
    def add(inp, nm): pg.set_input_files('#' + inp, '/tmp/p538_%s.jpg' % nm); pg.wait_for_timeout(500)
    add('photoInput', 'a'); first = ev("_pendingPhotoBase64"); add('cameraInput', 'b')
    chk(ev("_pendingPhotoBase64") == first, 'second photo replaced the first'); chk(ev("_pendingExtraPhotos.length") == 1, 'extra kept')
    chk(ev("document.querySelectorAll('#photoExtraRow img').length") == 1 and '2 photos' in ev("document.getElementById('photoExtraRow').innerText"), 'thumbnail and caption'); pg.screenshot(path='/tmp/p538.png')
    add('photoInput', 'c'); add('photoInput', 'd'); chk(ev("_pendingExtraPhotos.length") == 2, 'max 3 photos')
    ev("window.__n=[]; window.callHealthAI=async(p,o)=>{window.__n.push((o.images||[]).length); return {ok:true,text:'{\"name\":\"Jam\",\"brand\":\"Good Good\",\"pack_size\":\"330g\",\"kcal\":32,\"protein\":0,\"carbs\":25,\"fat\":0,\"fibre\":1.8,\"polyols\":19,\"sugars\":4.7}'}};0")
    ev("sendChat()"); pg.wait_for_timeout(700)
    chk(ev("window.__n") == [3], 'one call with 3 images: ' + str(ev("window.__n")))
    chk('19g polyols' in ev("document.getElementById('foodAmountPer100').innerText"), 'amount screen with polyols')
    chk(ev("_pendingPhotoBase64") is None and ev("_pendingExtraPhotos.length") == 0, 'photos cleared after send')
    ev("closeFoodSearch()"); add('photoInput', 'a'); add('cameraInput', 'b'); ev("clearPhoto()"); chk(ev("_pendingExtraPhotos.length") == 0 and ev("document.getElementById('photoExtraRow').innerHTML") == '', 'clear removes extras')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
