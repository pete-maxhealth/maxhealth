"""Persona 598 (v3.10.1558): a PDF chosen in the Log bar is read as its pages (up to 3 photos), like any photo; a broken PDF fails politely."""
import sys, base64, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
HERE = os.path.dirname(os.path.abspath(__file__)); PDF = open(os.path.join(HERE, 'p598_sample.pdf'), 'rb').read()
PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg==')
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("switchTabById('log')"); page.wait_for_timeout(400)
    check('the chooser accepts PDFs as well as images', 'application/pdf' in ev("document.getElementById('photoInput').accept") and 'image/*' in ev("document.getElementById('photoInput').accept"))
    check('the camera input stays images only', 'pdf' not in ev("document.getElementById('cameraInput').accept"))
    page.set_input_files('#photoInput', {'name': 'label.pdf', 'mimeType': 'application/pdf', 'buffer': PDF}); page.wait_for_timeout(6000)
    check('4-page PDF: first page is the main photo (a real JPEG)', ev("(_pendingPhotoBase64||'').slice(0,4)") == '/9j/', ev("(_pendingPhotoBase64||'').slice(0,10)"))
    check('pages 2 and 3 are queued as extra photos, page 4 is not used', ev("_pendingExtraPhotos.length") == 2, ev("_pendingExtraPhotos.length"))
    check('the preview is shown and the add-another buttons are gone (3 of 3)', ev("getComputedStyle(document.getElementById('photoPreviewWrap')).display") != 'none' and ev("getComputedStyle(document.getElementById('photoAddMore')).display") == 'none')
    check('the page was drawn big enough to read (wider than 600 px)', ev("new Promise(r => { const i = new Image(); i.onload = () => r(i.width); i.src = 'data:image/jpeg;base64,' + _pendingPhotoBase64; })") > 600)
    ev("clearPhoto()")
    page.set_input_files('#photoInput', {'name': 'one.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(1200)
    page.set_input_files('#photoInput', {'name': 'label.pdf', 'mimeType': 'application/pdf', 'buffer': PDF}); page.wait_for_timeout(6000)
    check('with one photo already, a PDF adds only the two free slots', ev("_pendingExtraPhotos.length") == 2, ev("_pendingExtraPhotos.length"))
    ev("clearPhoto()")
    page.set_input_files('#photoInput', {'name': 'broken.pdf', 'mimeType': 'application/pdf', 'buffer': b'not a pdf at all'}); page.wait_for_timeout(3000)
    check('a broken PDF says so and queues nothing', 'Could not open that PDF' in ev("document.body.innerText") and not ev("_pendingPhotoBase64"), ev("!!_pendingPhotoBase64"))
    page.set_input_files('#photoInput', {'name': 'x.png', 'mimeType': 'image/png', 'buffer': PNG}); page.wait_for_timeout(1200)
    check('an ordinary image still works afterwards', bool(ev("_pendingPhotoBase64")))
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
