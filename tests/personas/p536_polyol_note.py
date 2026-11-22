"""Persona 536: polyols on the food amount screen (v3.10.1481). Covers: a search pick with polyols shows the polyols line; a pick with no polyols but a sweetener in the ingredients shows the warning and the label-photo button; a pick with neither shows nothing; the label button closes the panel; no page errors. NOT covered: a real Open Food Facts reply, a real camera."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    pg = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    def pick(poly, ing):
        ev("""([poly,ing])=>{document.querySelectorAll('.food-result-item').forEach(e=>e.remove());const d=document.createElement('div');d.className='food-result-item';
          Object.assign(d.dataset,{name:'Jam',brand:'Good Good',kcal:'32',prot:'0',carb:'25',fat:'0',fibre:'1.8',polyols:String(poly),satfat:'0',sugars:'4.7',salt:'0',iron:'0',potassium:'0',magnesium:'0',qty:'330g',ing:ing});
          document.body.appendChild(d); selectFoodResult(document.querySelectorAll('.food-result-item').length-1)}""", [poly, ing]); pg.wait_for_timeout(200)
        return ev("document.getElementById('foodAmountPer100').innerText")
    t = pick(19, 'Blueberries, sweetener (erythritol)'); chk('19g polyols' in t and 'No polyols figure' not in t, 'polyols line: ' + t)
    t = pick(0, 'Blueberries, sweetener (erythritol), pectin'); chk('No polyols figure' in t and 'Read the label' in t, 'warning: ' + t)
    pg.screenshot(path='/tmp/p536.png')
    t = pick(0, 'Blueberries, sugar, pectin'); chk('polyols' not in t.lower(), 'plain jam should show nothing: ' + t)
    pick(0, 'sweetener'); ev("mhPolyolLabelPhoto()"); pg.wait_for_timeout(300)
    chk(not ev("document.getElementById('foodSearchOverlay').classList.contains('open')"), 'panel closed by label button')
    chk(not errs, 'errors ' + str(errs[:3]))
print('findings', len(f)); sys.exit(1 if f else 0)
