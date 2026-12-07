"""Persona 635 (v3.10.1628): Weekly alcohol on Trends + the strength field on a Library item.
Hidden with no drinks; units = ml x % / 1000 from the strength set in the Library; a drink with no strength set is counted and named as such, never guessed; strength 0 = alcohol-free and left out;
days whose log was slimmed away keep a summary; hide/show, reorder, Filter pill, "?" opens and survives re-render; older saved card order gets it after Weekly workouts; not in the Today view;
the Library edit form saves, clears and keeps 0."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta
from playwright.sync_api import sync_playwright
f = Findings()
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def item(name, amt): return {'name': name, 'amount': amt, 'kcal': 100, 'protein': 0, 'fat': 0, 'carbs': 1}
def day(n, items=None, alc=None):
    d = {'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'log': [], 'totals': {'kcal': 1600, 'protein': 100, 'carbs': 11, 'fat': 60}, 'steps': 5000}
    if items: d['log'] = [{'id': 1000 + n, 'time': '20:00', 'description': items[0]['name'], 'items': items, 'kcal': 100, 'protein': 0, 'fat': 0, 'carbs': 1}]
    if alc: d.pop('log'); d['alc'] = alc
    return d
LIB = [{'name': 'Red wine', 'kcal': 85, 'protein': 0, 'fat': 0, 'carbs': 2, 'portion': '125ml', 'abv': 13}, {'name': 'Lager', 'kcal': 43, 'protein': 0, 'fat': 0, 'carbs': 3, 'portion': '100ml'},
       {'name': 'Pale ale', 'kcal': 45, 'protein': 0, 'fat': 0, 'carbs': 3, 'portion': '100ml', 'abv': 4.5}, {'name': 'Ginger beer', 'kcal': 30, 'protein': 0, 'fat': 0, 'carbs': 7, 'portion': '100ml', 'abv': 0}]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    disp = lambda: ev("getComputedStyle(document.getElementById('mcAlcohol')).display")
    t = lambda i: ev(f"document.getElementById('{i}').textContent")
    show = lambda: (ev("switchTab('insights'); switchSubTab('insights','trends'); trendsWindow = 30; renderTrends()"), page.wait_for_timeout(900))
    ev("saveLibrary(" + json.dumps(LIB) + ")")
    ev("state.history = " + json.dumps([day(i) for i in range(1, 25)]) + "; saveState()"); show()
    if disp() != 'none': f.add('BUG', '1: hidden with no drinks')
    H = [day(i) for i in range(1, 25)]
    H[1] = day(2, [item('Red wine', '175g')]); H[3] = day(4, [item('Pale ale', '500g')]); H[5] = day(6, [item('Lager', '330g'), item('Ginger beer', '330g')])
    ev("state.history = " + json.dumps(H) + "; saveState()"); show()
    if disp() == 'none': f.add('BUG', '2: shown with drinks')
    if not ev("!!chartInstances['chartAlcohol']"): f.add('BUG', '3: chart drawn')
    tot = ev("chartInstances['chartAlcohol'].data.datasets[0].data.reduce((a,b)=>a+b,0)")
    if abs(tot - 4.6) > 0.05: f.add('BUG', f'4: units total {tot} (wine 175ml 13% = 2.3, ale 500ml 4.5% = 2.3 -> 4.6; lager has no strength and ginger beer is 0)')
    if t('statAlcoholN') != '3': f.add('BUG', '5: drinks counted ' + t('statAlcoholN') + ' (wine, ale, lager; ginger beer is alcohol-free)')
    if t('statAlcoholX') != '1': f.add('BUG', '6: no strength set ' + t('statAlcoholX') + ' (lager)')
    if not t('mcAlcoholVal') or t('mcAlcoholVal') == '—': f.add('BUG', '7: units a week empty')
    # a day whose log was slimmed away keeps its summary
    H2 = [day(i) for i in range(1, 25)]; H2[2] = day(3, alc={'u': 3.0, 'n': 2, 'x': 0})
    ev("state.history = " + json.dumps(H2) + "; saveState()"); show()
    if abs(ev("chartInstances['chartAlcohol'].data.datasets[0].data.reduce((a,b)=>a+b,0)") - 3.0) > 0.05: f.add('BUG', '8: slimmed day summary counted')
    # saving old days keeps a summary before the log is stripped
    H3 = [day(i) for i in range(1, 41)]; H3[35] = day(36, [item('Red wine', '250g')])
    ev("state.history = " + json.dumps(H3) + "; saveState()")
    stored = json.loads(ev("localStorage.getItem('maxhealth_v1')"))
    d36 = [d for d in stored['history'] if d['date'] == dmy(36)][0]
    if 'log' in d36 or d36.get('alc', {}).get('n') != 1 or abs(d36['alc']['u'] - 3.3) > 0.05: f.add('BUG', f'9: old day keeps alcohol summary: {d36.get("alc")} log={"log" in d36}')
    ev("state.history = " + json.dumps(H) + "; saveState()"); show()
    ev("toggleTrendCardHidden('mcAlcohol')")
    if disp() != 'none': f.add('BUG', '10: can be hidden')
    ev("toggleTrendCardHidden('mcAlcohol')")
    if disp() == 'none': f.add('BUG', '10b: can be shown again')
    o0 = ev("getTrendCardsOrder()"); ev("moveTrendCard('mcAlcohol','up')"); o1 = ev("getTrendCardsOrder()")
    if o1.index('mcAlcohol') != o0.index('mcAlcohol') - 1: f.add('BUG', '11: moves up')
    ev("mhTrendsGroupSet('heart')"); page.wait_for_timeout(300)
    if disp() == 'none': f.add('BUG', '12: in the Heart & sleep filter')
    ev("mhTrendsGroupSet('food')"); page.wait_for_timeout(300)
    if disp() != 'none': f.add('BUG', '12b: not in the Food filter')
    ev("mhTrendsGroupSet('all')"); page.wait_for_timeout(300)
    vis = lambda: ev("getComputedStyle(document.getElementById('trendAlcoholDetail')).display !== 'none'")
    if vis(): f.add('BUG', '13: ? text hidden at first')
    ev("document.querySelector('#mcAlcohol .mh-q').click()"); page.wait_for_timeout(250)
    if not vis(): f.add('BUG', '14: ? opens')
    ev("renderTrends()"); page.wait_for_timeout(500)
    if not vis(): f.add('BUG', '15: ? stays open after re-render')
    old = "['mcWeight','mcHR','mcSpO2','mcHRV','mcSteps','mcSleep','mcCal','mcProt','mcCarb','mcWater','mcFast','mcMealTime','mcGKI','mcFatPct','mcMusclePct','mcBoneMass','mcHydration','mcDistance','mcWorkouts']"
    ev(f"localStorage.setItem(TREND_CARDS_ORDER_KEY, JSON.stringify({old}))"); o = ev("getTrendCardsOrder()")
    if o.index('mcAlcohol') != o.index('mcWorkouts') + 1: f.add('BUG', f'16: older saved order gets it after Weekly workouts: {o}')
    ev("localStorage.removeItem(TREND_CARDS_ORDER_KEY)")
    show(); ev("document.getElementById('mcAlcohol').scrollIntoView({block:'center'})"); page.wait_for_timeout(400); page.screenshot(path='/tmp/p635_light.png')
    ev("document.documentElement.setAttribute('data-theme','dark')"); page.wait_for_timeout(300); page.screenshot(path='/tmp/p635_dark.png')
    ev("document.documentElement.removeAttribute('data-theme')")
    ev("trendsWindow = 'today'; renderTrends()"); page.wait_for_timeout(500)
    if disp() != 'none': f.add('BUG', '17: not in the Today view')
    # Library edit form: save, keep 0, clear
    ev("saveLibrary(" + json.dumps(LIB) + ")")
    ev("switchTab('log'); switchSubTab('log','library')"); page.wait_for_timeout(600)
    idx = ev("loadLibrary().findIndex(x => x.name === 'Lager')")
    def setabv(v):
        ev(f"openLibraryEdit({idx})"); page.wait_for_timeout(200)
        ev(f"document.getElementById('lib-edit-abv-{idx}').value = '{v}'; saveLibraryEdit({idx})"); page.wait_for_timeout(300)
        return ev("loadLibrary().find(x => x.name === 'Lager').abv")
    if setabv('4.2') != 4.2: f.add('BUG', '18: strength saves')
    if setabv('0') != 0: f.add('BUG', '19: 0 (alcohol-free) is kept as 0')
    if setabv('') is not None: f.add('BUG', '20: empty clears it (not set)')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
