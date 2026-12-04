"""Persona 564 (v3.10.1514): after the first chat photo, an "Add 2nd photo (pack + label)" button shows (hidden at 3 photos) and the camera/image buttons both add more."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
PNG = bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082')
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/?demo=doris'); page.wait_for_timeout(2500); ev = page.evaluate
    ev("switchTab('log')"); page.wait_for_timeout(500)
    check('no button before a photo', not ev("document.getElementById('photoPreviewWrap').style.display==='block'"))
    page.set_input_files('#photoInput', {'name': 'a.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(800)
    vis = lambda: ev("(()=>{const b=document.getElementById('photoAddMore');return !!b && b.offsetParent!==null})()")
    check('button shows after first photo', vis())
    lab = lambda: ev("[document.getElementById('photoAddMoreCam').textContent,document.getElementById('photoAddMoreGal').textContent].join('|')")
    check('buttons say 2nd before a 2nd photo', '2nd photo' in lab() and '2nd image' in lab(), lab())
    page.set_input_files('#cameraInput', {'name': 'b.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(800)
    check('camera adds a 2nd photo', ev("_pendingExtraPhotos.length")==1 and vis())
    check('buttons now offer the 3rd photo (v3.10.1599)', '3rd photo' in lab() and '3rd image' in lab(), lab())
    page.set_input_files('#photoInput', {'name': 'c.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(800)
    check('image button adds a 3rd photo', ev("_pendingExtraPhotos.length")==2)
    check('button hides at 3 photos', not vis())
    ev("clearPhoto()"); page.wait_for_timeout(300)
    check('cleared: no extra photos', ev("_pendingExtraPhotos.length")==0)
    page.set_input_files('#photoInput', {'name': 'd.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(800)
    check('a fresh first photo: buttons back to 2nd', '2nd photo' in lab() and '2nd image' in lab(), lab())
    check('no JS errors', not errs, errs[:2]); br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
