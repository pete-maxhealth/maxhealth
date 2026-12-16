"""Clip (3 Dec 2026): Two ways to move your data to another phone, side by side: show codes (QR, free, no internet) and send by code (Premium, locked with a key that never leaves the phones). Sam demo persona (sample data only); the Worker is the same in-clip stand-in as c_code_transfer. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_qr_or_code/c_qr_or_code.mp4"""
import sys, re, json, base64; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "Moving your data to a new phone? There are two ways, and you choose. Open Settings, then Phone to phone, and pick what to share. Here it is the food library.",
 "The first is free to send, and needs no internet. Show codes puts a stream of QR codes on this screen, and the other phone simply scans them.",
 "You see a preview before anything changes, so nothing is replaced by surprise, and the whole transfer can be undone.",
 "The second is Send by code. The app locks your data on the phone, then shows a short code. The first half finds the transfer. The second half is the key, and it never leaves your devices.",
 "So QR is the no-internet, no-account way, and sending by QR is free. Code is the one that works across the internet, on any phone or PC. Sending by code is a Premium feature, and receiving is free for anyone. Sample data shown. Not medical advice.",
]
tok = base64.urlsafe_b64encode(json.dumps({'id': 'x', 'tier': 'premium', 'exp': 4102444800}).encode()).decode().rstrip('=') + '.sig'
STORE = {}
def worker(route):
    b = json.loads(route.request.post_data or '{}'); a = b.get('action')
    def ans(c, o): route.fulfill(status=c, content_type='application/json', headers={'access-control-allow-origin': '*'}, body=json.dumps(o))
    if a == 'xfer_put': STORE['K7QM2R9X'] = b['blob']; return ans(200, {'ok': True, 'code': 'K7QM2R9X', 'ttl': 600})
    if a == 'xfer_get':
        blob = STORE.pop(str(b.get('code')), None); return ans(200, {'ok': True, 'blob': blob}) if blob else ans(404, {'ok': False, 'error': 'No transfer with that code.'})
    ans(400, {'ok': False})
def setup(h):
    p = h.page; p.context.route(re.compile(r'workers\.dev/licence'), worker)
    p.evaluate("localStorage.setItem('mh_xfer_code','1'); localStorage.setItem('mh_licence', %s); var l=loadLibrary(); l.push({name:'Sam sourdough, 2 slices',kcal:230,protein:8,carbs:44,fat:2,per100:false}); saveLibrary(l); window._sentName='Sam sourdough, 2 slices';" % json.dumps(tok))
def s0(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-import', 1.0); h.page.evaluate("mhxOpen()"); h.wait(1.0)
    h.page.evaluate("_mhx.sel={library:true}; mhxRender()"); h.wait(0.5)
    h.page.evaluate("document.getElementById('mhXferOverlay').scrollTo({top:300,behavior:'smooth'})"); h.wait(2.5)
def s1(h):
    h.tap('button:has-text("Show codes")', 6.0)
def s2(h):
    h.wait(3.0)
def s3(h):
    h.page.evaluate("mhxBackHome()"); h.wait(0.8)
    h.page.evaluate("document.getElementById('mhXferOverlay').scrollTo({top:300,behavior:'smooth'})"); h.wait(1.0)
    h.tap('button:has-text("Send by code")', 6.0)
def s4(h):
    h.wait(2.0); h.tap('button:has-text("Done")', 0.6)
    h.page.evaluate("document.getElementById('mhXferOverlay').scrollTo({top:9999,behavior:'smooth'})"); h.wait(3.5)
run_clip('qr_or_code', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=sam', setup=setup)
sheet('qr_or_code', [4, 12, 20, 30, 40])
