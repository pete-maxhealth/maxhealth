"""Persona 597 (v3.10.1557): the second photo can be taken OR chosen from existing images (it used to open the camera only)."""
import sys, base64; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("switchTabById('log')"); page.wait_for_timeout(400)
    ev("window._clicks = []; const o = HTMLInputElement.prototype.click; HTMLInputElement.prototype.click = function() { window._clicks.push(this.id); };")
    page.set_input_files('#photoInput', {'name': 'pack.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(1200)
    check('first photo shows the preview and the add-another buttons', ev("getComputedStyle(document.getElementById('photoPreviewWrap')).display") != 'none' and ev("!!document.getElementById('photoAddMoreCam') && !!document.getElementById('photoAddMoreGal')"))
    ev("document.getElementById('photoAddMoreGal').click()"); check('Choose 2nd image opens the image chooser (photoInput), not the camera', ev("window._clicks.slice(-1)[0]") == 'photoInput', ev("window._clicks"))
    ev("document.getElementById('photoAddMoreCam').click()"); check('Take 2nd photo still opens the camera', ev("window._clicks.slice(-1)[0]") == 'cameraInput', ev("window._clicks"))
    page.set_input_files('#photoInput', {'name': 'label.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(1200)
    check('an image chosen from the gallery is queued as the second photo', ev("_pendingExtraPhotos.length") == 1, ev("_pendingExtraPhotos.length"))
    _d = ev("getComputedStyle(document.getElementById('photoAddMore')).display"); check('both buttons still show with one extra queued', _d != 'none', _d)
    page.set_input_files('#photoInput', {'name': 'third.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(1200)
    check('after the third image the buttons go away (limit 3)', ev("getComputedStyle(document.getElementById('photoAddMore')).display") == 'none' and ev("_pendingExtraPhotos.length") == 2)
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
