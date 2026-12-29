"""Persona 811 (v3.10.1925): icon shortcuts open the right place; Share to MaxedHealth lands in Log, once, and nothing is sent or logged by itself."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
m = json.load(open(__file__.rsplit('/', 3)[0] + '/manifest.json'))
check('manifest has three shortcuts', [s['url'].split('?')[1] for s in m['shortcuts']] == ['go=log', 'go=water', 'go=max'])
check('manifest share target posts to share-in with files', m['share_target']['action'].endswith('/share-in') and m['share_target']['method'] == 'POST' and m['share_target']['params']['files'])
PNG = "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAIAAACQd1PeAAAADElEQVR4nGP4z8AAAAMBAQDJ/pLvAAAAAElFTkSuQmCC"
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); errs = []; calls = []
    for scheme in ('light', 'dark'):
        pg = br.new_context(viewport={'width': 360, 'height': 740}, color_scheme=scheme).new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.context.route(re.compile(r'^https?://(?!localhost)'), lambda r: (calls.append(r.request.url + ' ' + r.request.method + ' ' + str(r.request.post_data or '')[:200]), r.abort()))
        base = 'http://localhost:5757/maxhealth.html'
        pg.goto(base); pg.wait_for_timeout(2500); ev = pg.evaluate
        ev("state.onboarded=true;saveState();document.getElementById('onboardingOverlay')?.remove()"); ev(f"applyTheme('{scheme}')")
        pg.wait_for_function("navigator.serviceWorker.controller", timeout=15000)
        def go(q): pg.goto(base + q); pg.wait_for_timeout(3000); ev("document.getElementById('onboardingOverlay')?.remove()")
        go('?go=log'); check(f'{scheme}: Log shortcut lands on the Log box', pg.is_visible('#chatInput') and ev("document.activeElement.id") == 'chatInput')
        check(f'{scheme}: address tidied', '?' not in pg.url, pg.url)
        go('?go=water'); check(f'{scheme}: water shortcut shows the water buttons', pg.is_visible('.water-btn'))
        go('?go=max'); pg.screenshot(path=f'/tmp/go_max_{scheme}.png'); check(f'{scheme}: Ask Max shortcut opens Max', ev("!!document.querySelector('[id^=mhMax]:not(#mhMaxFab)') && [...document.querySelectorAll('[id^=mhMax]:not(#mhMaxFab)')].some(e=>e.offsetParent||getComputedStyle(e).position==='fixed'&&getComputedStyle(e).display!=='none')"))
        go(''); n0 = ev("(state.log||[]).length")
        # a real share: POST the form the way the phone does, through the service worker
        with pg.expect_navigation():
            ev(f"""(()=>{{const f=document.createElement('form');f.method='POST';f.action='share-in';f.enctype='multipart/form-data';
              const t=document.createElement('input');t.name='text';t.value='Chicken salad 300g';f.appendChild(t);
              const i=document.createElement('input');i.type='file';i.name='files';i.multiple=true;const dt=new DataTransfer();
              dt.items.add(new File([Uint8Array.from(atob('{PNG}'),c=>c.charCodeAt(0))],'label.png',{{type:'image/png'}}));i.files=dt.files;f.appendChild(i);document.body.appendChild(f);f.submit()}})()""")
        pg.wait_for_timeout(3500); ev("document.getElementById('onboardingOverlay')?.remove()")
        check(f'{scheme}: shared text is in the Log box', ev("document.getElementById('chatInput').value") == 'Chicken salad 300g', ev("document.getElementById('chatInput').value"))
        check(f'{scheme}: shared photo is attached', pg.is_visible('#photoPreview'))
        check(f'{scheme}: nothing logged by itself', ev("(state.log||[]).length") == n0)
        pg.wait_for_timeout(100); ev("showToast('Shared into Log. Check it, then press send.','good')"); pg.wait_for_timeout(600)
        pg.screenshot(path=f'/tmp/share_{scheme}.png')
        pg.goto(base + '?share=1'); pg.wait_for_timeout(3000)
        check(f'{scheme}: picked up once only', pg.input_value('#chatInput') == '' and not pg.is_visible('#photoPreview'))
    check('nothing shared was sent anywhere', not [u for u in calls if 'Chicken salad' in u or 'label.png' in u or 'iVBOR' in u], [u for u in calls if 'workers.dev' in u][:3])
    check('no page errors', not errs, errs)
    br.close()
print('ALL PASS' if not bad else f'FAILED: {bad}'); sys.exit(1 if bad else 0)
