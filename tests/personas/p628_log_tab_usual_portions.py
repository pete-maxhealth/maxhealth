"""Persona 628 (v3.10.1615): the Log tab's preview of a library food offers the same usual-portion pills and "+ Save" button as the Library's Log sheet."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("saveLibrary([{id:'t1',name:'Whey Protein',kcal:101,protein:20,carbs:1,fat:1.9,portion:'25g'},{id:'t2',name:'Cooked lasagne',kcal:500,protein:30,carbs:40,fat:20,portion:'1 serving',isMeal:true},{id:'t3',name:'Hand soap',kcal:0,protein:0,carbs:0,fat:0,portion:'100g',nonFood:true}])")
    show = lambda name, portion: (ev("([n,p]) => { const f={name:n,kcal:101,protein:20,fat:1.9,carbs:1,fibre:0,polyols:0,amount:p}; f._per100g=false; f._portionG=parseFloat(p)||0; window._pendingMealFoods=[f]; showMealPreview([f], n, 'From library — values locked. Adjust amount if needed.'); }", [name, portion]), page.wait_for_timeout(250))
    pills = lambda: ev("[...document.querySelectorAll('#previewUsualPills button')].map(b => b.innerText.replace(/\\s+/g,' ').trim())")
    typeamt = lambda v: (ev("v => { const i = document.getElementById('previewPortionInput'); i.value = v; i.dispatchEvent(new Event('input')); }", v), page.wait_for_timeout(150))
    show('Whey Protein', '25g')
    check('base portion shows as a pill', pills() == ['25g 101kcal'], pills())
    typeamt(40); p1 = pills()
    check('a new amount offers Save 40g', any(x.startswith('＋ Save 40g') for x in p1), p1)
    ev("[...document.querySelectorAll('#previewUsualPills button')].find(b => b.innerText.includes('Save 40g')).click()"); page.wait_for_timeout(200)
    check('saved on the library item', ev("loadLibrary()[0].portions") == [40], ev("loadLibrary()[0].portions"))
    check('base portion untouched', ev("loadLibrary()[0].portion") == '25g' and ev("loadLibrary()[0].kcal") == 101)
    check('pill row shows base and the new one', pills() == ['25g 101kcal', '40g 162kcal'], pills())
    page.screenshot(path='/tmp/p628_preview.png')
    ev("[...document.querySelectorAll('#previewUsualPills button')].find(b => b.innerText.startsWith('25g')).click()"); page.wait_for_timeout(200)
    check('tapping a pill sets the amount and scales the numbers', ev("document.getElementById('previewPortionInput').value") == '25' and ev("document.getElementById('ppKcal').textContent") == '101kcal')
    typeamt(60); ev("[...document.querySelectorAll('#previewUsualPills button')].find(b => b.innerText.includes('Save 60g')).click()"); page.wait_for_timeout(200)
    check('second save keeps the first', ev("loadLibrary()[0].portions") == [40, 60], ev("loadLibrary()[0].portions"))
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(200)
    check('Undo removes only the last save', ev("loadLibrary()[0].portions") == [40], ev("loadLibrary()[0].portions"))
    # still logs the amount shown
    typeamt(40); ev("confirmMeal && confirmMeal()") if False else None
    check('preview amount is what will be logged', ev("window._pendingMealFoods[0].amount") == '40g' and ev("window._pendingMealFoods[0].kcal") == 162, ev("window._pendingMealFoods[0]"))
    # v3.10.1637: a saved pill has a cross to remove it right here; the base portion does not
    show('Whey Protein', '25g'); xs = lambda: ev("document.querySelectorAll('#previewUsualPills .mh-x').length")
    check('one cross: on the saved 40g, none on the base', xs() == 1, xs())
    ev("document.querySelector('#previewUsualPills .mh-x').click()"); page.wait_for_timeout(300)
    check('cross removes the saved portion from the food', ev("loadLibrary()[0].portions") in (None, []) , ev("loadLibrary()[0].portions"))
    check('pills refresh to just the base', pills() == ['25g 101kcal'], pills())
    check('base portion untouched by the remove', ev("loadLibrary()[0].portion") == '25g')
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(300)
    check('Undo puts it back', ev("loadLibrary()[0].portions") == [40] and pills() == ['25g 101kcal', '40g 162kcal'], pills())
    # no row for meals, non-nutritional, or foods not in the library
    for nm, pt in [('Cooked lasagne', '1 serving'), ('Hand soap', '100g'), ('Some AI guess', '100g')]:
        show(nm, pt); check(f'no usual-portion row for {nm}', ev("!document.getElementById('previewUsualPills')"))
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
