"""Persona 617 (v3.10.1589): in a demo, the AI ingredient lookup answers in the right shape (no 'not valid JSON' error) and 'Try something new' with 'Keto Tiramisu' returns a tiramisu."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad=[]
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ')+n+(f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br=pw.chromium.launch(); ctx=br.new_context(viewport={'width':430,'height':900},service_workers='block'); page=ctx.new_page()
    errs=[]; page.on('pageerror',lambda e:errs.append(str(e)[:200])); page.on('dialog',lambda d:d.accept())
    ctx.route(re.compile(r'^https?://(?!localhost)'),lambda r:r.fulfill(status=200,content_type='application/json',body='{"products":[],"count":0}'))
    def start():
        global page, ctx
        ctx = br.new_context(viewport={'width':430,'height':900},service_workers='block'); ctx.route(re.compile(r'^https?://(?!localhost)'),lambda r:r.fulfill(status=200,content_type='application/json',body='{"products":[],"count":0}'))
        page = ctx.new_page(); page.on('pageerror',lambda e:errs.append(str(e)[:200])); page.on('dialog',lambda d:d.accept())
        page.goto('http://localhost:5757/?demo=sam'); page.wait_for_timeout(3000); ev=page.evaluate
        ev("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
        page.click('#maintab-log'); page.wait_for_timeout(400); page.click('#logtab-library'); page.wait_for_timeout(700); return ev
    for q, want in (('espresso coffee','Espresso coffee'), ('cream cheese','Cream cheese'), ('dragon fruit','sample numbers')):
        ev=start(); page.click('button:has-text("New Recipe")'); page.wait_for_timeout(700)
        page.click('#recipeBuilderModal button:has-text("Online Search")'); page.wait_for_timeout(500)
        page.keyboard.type(q, delay=30); page.wait_for_timeout(1500); page.locator('text=Try AI').first.click(); page.wait_for_timeout(2200)
        t=ev("(document.getElementById('foodResults')||{innerText:''}).innerText")
        check(f'AI lookup "{q}": no failure message', 'failed' not in t.lower() and 'valid JSON' not in t, t[:120])
        check(f'AI lookup "{q}": shows an estimate with a Use these values button and the name', 'AI ESTIMATE' in t.upper() and 'USE THESE VALUES' in t.upper() and want.lower() in t.lower(), t[:160])
        check(f'AI lookup "{q}": per 100 g line present', 'per 100g' in t, t[:160])
    ev=start(); page.click('button:has-text("Try something new")'); page.wait_for_timeout(600)
    page.fill('#recipeDiscoverInput','Keto Tiramisu'); page.click('button:has-text("GET RECIPE IDEA")'); page.wait_for_timeout(3500)
    page.locator('button:has-text("Create Recipe from this")').last.click(); page.wait_for_timeout(2200)
    b=ev("document.getElementById('recipeBuilderModal').innerText")
    check('tiramisu request: recipe named Keto tiramisu', ev("document.getElementById('recipeName').value")=='Keto tiramisu')
    check('tiramisu request: 4 servings', ev("document.getElementById('recipeServings').value")=='4')
    for f in ('Cream cheese','Double cream','Almonds','Dark chocolate','Raspberries'): check(f'tiramisu: {f} matched from the library', f in b)
    check('tiramisu: espresso coffee and sweetener are flagged to add nutrition', b.count('add nutrition')==2, str(b.count('add nutrition')))
    check('tiramisu: 5 method steps', ev("_recipeSteps.length")==5, str(ev("_recipeSteps.length")))
    ev=start(); page.click('button:has-text("Try something new")'); page.wait_for_timeout(600)
    page.fill('#recipeDiscoverInput','Keto Custard'); page.click('button:has-text("GET RECIPE IDEA")'); page.wait_for_timeout(3500)
    page.locator('button:has-text("Create Recipe from this")').last.click(); page.wait_for_timeout(2200)
    check('another request still gets the sample traybake (not a tiramisu)', 'tiramisu' not in ev("document.getElementById('recipeName').value").lower())
    check('no JS errors', not errs, str(errs[:2]))
print('p617:', 'ALL PASS' if not bad else f'{len(bad)} FAIL: {bad}'); sys.exit(1 if bad else 0)
