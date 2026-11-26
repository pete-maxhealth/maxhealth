"""Persona 566 (v3.10.1515): a planned week remembers its targets; when targets change, the Meal plan card offers a re-fit that scales weighed foods (max 25%), keeps units whole, shows old and new amounts, changes nothing until accepted, never touches past days, and Undo restores."""
import sys, re, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("localStorage.setItem('mh_target_kcal','2000'); localStorage.setItem('mh_target_protein','150'); localStorage.setItem('mh_target_carbs','50')")
    ev("switchTab('today')"); page.wait_for_timeout(500)
    tomorrow = ev("localISODate(new Date(Date.now()+864e5))"); yest = ev("localISODate(new Date(Date.now()-864e5))")
    foods = [{'name':'Chicken','amount':'200g','kcal':330,'protein':62,'fat':8,'carbs':0,'fibre':0},{'name':'Egg','amount':'2 eggs','kcal':140,'protein':12,'fat':10,'carbs':1,'fibre':0}]
    ev("(()=>{const st=mhWeekTargetStamp(); mhPlanSave([{id:'w1',date:'%s',time:'19:00',text:'Chicken and eggs',foods:%s,createdAt:1,auto:'week',wt:st},{id:'w0',date:'%s',time:'19:00',text:'Old one',foods:%s,createdAt:1,auto:'week',wt:st}]); mhPlanRender();})()" % (tomorrow, json.dumps(foods), yest, json.dumps(foods)))
    check('no banner while targets unchanged', not ev("!!document.getElementById('mhWeekStale')"))
    ev("localStorage.setItem('mh_target_kcal','1600')"); ev("mhPlanRender()")
    check('banner appears after targets change', ev("!!document.getElementById('mhWeekStale')"))
    ev("mhWeekRefitOpen()"); page.wait_for_timeout(300)
    txt = ev("document.getElementById('mhWeekRefit').innerText")
    check('preview shows old and new amount', '200g' in txt and '160g' in txt, txt[:300])
    check('nothing changed yet', ev("mhPlanLoad().find(p=>p.id==='w1').foods[0].amount") == '200g')
    ev("mhWeekRefitApply()"); page.wait_for_timeout(300)
    p1 = ev("mhPlanLoad().find(p=>p.id==='w1')"); p0 = ev("mhPlanLoad().find(p=>p.id==='w0')")
    check('weighed food scaled 200g -> 160g, kcal 264', p1['foods'][0]['amount'] == '160g' and p1['foods'][0]['kcal'] == 264, p1['foods'][0])
    check('unit food unchanged', p1['foods'][1]['amount'] == '2 eggs' and p1['foods'][1]['kcal'] == 140)
    check('past day untouched', p0['foods'][0]['amount'] == '200g')
    check('stamp updated, banner gone', p1['wt']['k'] == 1600 and not ev("!!document.getElementById('mhWeekStale')"))
    ev("mhPlanSave((()=>{const a=mhPlanLoad();return a})())")
    # big change is limited to 25%
    ev("localStorage.setItem('mh_target_kcal','800')"); ev("mhPlanRender()")
    ev("mhWeekRefitOpen()"); page.wait_for_timeout(300)
    check('big change limited to 25% and says so', 'limited to 25%' in ev("document.getElementById('mhWeekRefit').innerText"))
    ev("document.getElementById('mhWeekRefit').remove()")
    check('no JS errors', not errs, errs[:2]); br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
