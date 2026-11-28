"""Persona 591 (Plan my week, v3.10.1550): "Cooking for" how many people (default 1). The cupboards must cover everyone, so a meal that needs one portion from stock needs N; planned meals remember the number and reserve N portions in the cupboards. Your own meal (calories, protein, carbs) stays one portion."""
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
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("""saveLibrary([
      {id:'m1',name:'Steak and veg',kcal:620,protein:50,carbs:9,fat:40,portion:'1 serving',isMeal:true},
      {id:'m2',name:'Salmon and greens',kcal:520,protein:42,carbs:5,fat:32,portion:'1 serving',isMeal:true},
      {id:'m3',name:'Pork chop',kcal:560,protein:46,carbs:1,fat:38,portion:'1 serving',isMeal:true}])"""); page.reload(); page.wait_for_timeout(1500)
    def stock(level):
        ev("""(()=>{const o=mhStockLoad(); const mk=(n,l)=>({key:mhShopKey(n),name:n,level:l,base:'each',unit:'each'});
          ['Steak and veg','Salmon and greens','Pork chop'].forEach(n=>o.items[mhShopKey(n)]=mk(n,%d)); o.enabled=true; localStorage.setItem(MH_STOCK_KEY, JSON.stringify(o));})()""" % level)
    stock(2); page.reload(); page.wait_for_timeout(1500); ev("switchTab('today')"); page.wait_for_timeout(400)
    ev("localStorage.removeItem('mh_week_opts')")
    check('default is one person', ev("mhWeekOpts().people") == 1)
    cnt = lambda: ev("window._mhWeek.days.flatMap(d=>d.picks.filter(p=>!p.none)).length")
    ev("window._mhWeek=mhWeekBuild(1)"); one = cnt()
    check('for one person 2 of each meal in the cupboards allows 6 meals', one == 6, one)
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:2}))")
    ev("window._mhWeek=mhWeekBuild(1)"); two = cnt()
    check('for two people the same cupboards cover half as many meals (3)', two == 3, two)
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:3}))")
    ev("window._mhWeek=mhWeekBuild(1)"); three = cnt()
    check('for three people only 1 meal of each (2 portions) is not enough: none', three == 0, three)
    ev("localStorage.removeItem('mh_week_opts'); window._mhWeek=null; stockdummy=0".replace('; stockdummy=0',''))
    # own meal stays one portion
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:2}))"); ev("window._mhWeek=mhWeekBuild(1)")
    p0 = ev("window._mhWeek.days.flatMap(d=>d.picks.filter(p=>!p.none))[0]")
    check('your own meal (calories) stays one portion', p0['kcal'] in (620, 520, 560), p0['kcal'])
    # stepper UI
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:1}))"); ev("mhWeekStart()"); page.wait_for_timeout(300)
    check('the Cooking for row shows 1 person', ev("document.getElementById('mhWeekPeople')?.textContent") == '1')
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekSetOpt(\\'people\\',2)\"]').click()"); page.wait_for_timeout(300)
    check('+ makes it 2 and remembers it', ev("document.getElementById('mhWeekPeople')?.textContent") == '2' and ev("mhWeekOpts().people") == 2)
    ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekSetOpt(\\'people\\',1)\"]').click()"); page.wait_for_timeout(300)
    check('− goes back to 1 and not below', ev("mhWeekOpts().people") == 1 and ev("document.querySelector('#mhWeekModal [onclick=\"mhWeekSetOpt(\\'people\\',1)\"]')!==null"))
    # planned meals remember people and reserve for everyone
    ev("document.getElementById('mhWeekModal')?.remove()"); ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:2}))"); ev("window._mhWeek=mhWeekBuild(1)")
    ev("mhWeekAdd()"); page.wait_for_timeout(300)
    plan = ev("mhPlanLoad()"); check('planned meals carry people = 2', len(plan) == 3 and all(p.get('people') == 2 for p in plan), plan[:1])
    res = ev("mhPlanReserved()"); tot = sum(res.values()); check('the cupboards reserve two portions per planned meal (6)', tot == 6, res)
    ev("localStorage.setItem('mh_week_opts', JSON.stringify({people:1}))"); ev("mhPlanSave(mhPlanLoad().map(p=>{delete p.people;return p}))")
    check('without people it reserves one each (3)', sum(ev("mhPlanReserved()").values()) == 3)
    check('no page errors', not errs, errs)
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
