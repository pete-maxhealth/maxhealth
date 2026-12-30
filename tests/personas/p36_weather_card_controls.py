"""Persona 36: weather card has show / hide / reorder like the other Today cards, a help tip explaining what the weather affects,
a saved custom order survives the card being added, and the Formulas card documents the water/effort rules."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
OLD = ['weight','daymode','ketosis','macros','macroratio','goalcheck','steps','symptoms','treatment','activity','water','log','guides']
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    ctx.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500)
    page.evaluate("onboardNext(2)"); page.fill('#onboardName', 'Pete'); page.evaluate("onboardNext(3)")
    page.evaluate("obSetSex('male')"); page.fill('#onboardAge', '56'); page.fill('#onboardHeight', '176')
    page.fill('#onboardWeight', '82'); page.fill('#onboardTarget', '78')
    page.evaluate("onboardNext(4)"); page.evaluate("obSetActivity('light')"); page.evaluate("obSetGoal('lose')")
    page.evaluate("onboardNext(5)"); page.evaluate("obSetCondition('gbm')")
    page.evaluate("onboardNext(6)"); page.evaluate("onboardFinish()"); page.wait_for_timeout(1500)
    # a person with a custom order saved BEFORE the weather card existed
    custom = list(reversed(OLD))
    page.evaluate("o=>localStorage.setItem('mh_dashboard_order',JSON.stringify(o))", custom)
    page.evaluate("d=>{localStorage.setItem('mh_wx_loc',JSON.stringify({lat:38.42,lon:27.14,name:'Izmir'}));localStorage.setItem('mh_wx_cache',JSON.stringify({lat:38.42,lon:27.14,at:Date.now(),date:todayStr(),temp:30,feelsNow:32,code:0,feelsMax:33,hi:31,lo:22,uv:8,rainPct:5}))}")
    page.reload(wait_until='domcontentloaded'); page.wait_for_timeout(2500)
    order = page.evaluate("getDashboardOrder()")
    custom_m = []
    for k in custom:   # v3.10.1097: 'steps' becomes the Move summary card in the same place, 'activity' moves to the Move tab
        if k not in ('steps', 'activity', 'movesum', 'shopping'): custom_m.append(k)
    exp = list(custom_m); exp.insert(exp.index('water'), 'fasting')  # fasting (v3.10.930) also slots in just above water
    exp.insert(exp.index('macros') + 1, 'mealplan')  # meal plan (v3.10.1040) slots in just after Calories & macros
    exp.insert(exp.index('water') + 1, 'drinks')  # drinks (v3.10.1632) slots in just after water
    exp.insert(exp.index('drinks') + 1, 'badges')  # badges (v3.10.1670) slot in just after drinks
    exp[exp.index('macroratio') + 1:exp.index('macroratio') + 1] = ['dsleep', 'dsteps']  # Sleep and Steps cards (v3.10.1944) slot in after Macro ratio
    if 'stats' in order: f.add('BUG', 'My statistics is not a Dashboard card any more')
    if 'fibre' not in order: f.add('BUG', 'Fibre card missing from a migrated order')   # added v3.10.1092
    if 'shopping' in order or 'movesum' in order: f.add('BUG', 'Shopping/Move are tabs now, not Dashboard cards')
    order = [k for k in order if k not in ('stats', 'fibre')]
    if order != exp: f.add('BUG', f'custom order not preserved, with weather no longer a Today card: {order}')
    if 'weather' in order: f.add('BUG', 'weather is a Move card now, not a Today card (v3.10.1635)')
    mv = lambda: page.evaluate("getMoveOrder()")
    if 'weather' not in mv() or mv().index('weather') != mv().index('activity') + 1: f.add('BUG', f'weather should sit just after Exercise today on Move: {mv()}')
    if page.evaluate("!!document.querySelector('#dashScroll #mhWxCard, #todayDash #mhWxCard')") : f.add('BUG', 'weather still inside the Today dashboard')
    if not page.evaluate("!!document.querySelector('#moveScroll #mhWxCard')"): f.add('BUG', 'weather tile is not on the Move page')
    # controls present on the card
    if page.evaluate("document.querySelectorAll('#mhWxCard [onclick*=\"moveMoveSection(\\'weather\\'\"]').length") != 2: f.add('BUG', 'weather card is missing its up/down arrows')
    if not page.evaluate("!!document.querySelector('#mhWxCard [onclick*=\"mhWxHideAsk\"]')"): f.add('BUG', 'weather card has no hide (eye) button')
    # reorder
    before = mv().index('weather')
    page.evaluate("moveMoveSection('weather','down')"); page.wait_for_timeout(300)
    if mv().index('weather') != before + 1: f.add('BUG', 'weather did not move down on Move')
    page.evaluate("moveMoveSection('weather','up')"); page.wait_for_timeout(300)
    if mv().index('weather') != before: f.add('BUG', 'weather did not move back up')
    # hide, restore strip, persistence, show
    page.evaluate("toggleMoveSectionHidden('weather')"); page.wait_for_timeout(300)
    if page.evaluate("getComputedStyle(document.getElementById('mhWxCard')).display") != 'none': f.add('BUG', 'weather card not hidden')
    if 'weather' not in page.evaluate("document.getElementById('moveRestoreStrip').textContent").lower(): f.add('BUG', 'no Weather pill in the Move hidden strip')
    page.reload(wait_until='domcontentloaded'); page.wait_for_timeout(2500)
    if page.evaluate("getComputedStyle(document.getElementById('mhWxCard')).display") != 'none': f.add('BUG', 'hidden weather card came back after reload')
    page.evaluate("toggleMoveSectionHidden('weather')"); page.wait_for_timeout(300)
    if page.evaluate("getComputedStyle(document.getElementById('mhWxCard')).display") == 'none': f.add('BUG', 'weather card not restored')
    # help tip
    page.evaluate("document.querySelector('#mhWxCard span[onclick*=\"help-wxfactors\"]').click()"); page.wait_for_timeout(200)
    ht = page.evaluate("document.getElementById('help-wxfactors').innerText")
    if 'What it does not change' not in ht or '+500ml' not in ht or 'override' not in ht.lower() and 'your say wins' not in ht.lower(): f.add('BUG', 'help tip missing content: ' + ht[:200])
    if page.evaluate("getComputedStyle(document.getElementById('help-wxfactors')).display") == 'none': f.add('BUG', 'help tip did not open')
    # also available before weather is set up (not-set-up state keeps the controls)
    page.evaluate("mhWxRemove()"); page.wait_for_timeout(300)
    if not page.evaluate("!!document.querySelector('#mhWxCard [onclick*=\"mhWxHideAsk\"]')"): f.add('BUG', 'hide button missing before weather is set up')
    # formulas card
    page.evaluate("switchTabById('manage')"); page.wait_for_timeout(500)
    ft = page.evaluate("document.getElementById('set-formulas-wrap').innerText")
    if 'Water Target & Weather' not in ft or '+500ml' not in ft or 'Suggested exercise effort' not in ft: f.add('BUG', 'Formulas card does not document the weather rules')
    if errs: f.add('JS-exception', str(errs[:3]))
    b.close()
print('findings', len(f)); sys.exit(1 if f else 0)
