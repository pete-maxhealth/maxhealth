"""Persona 646 (v3.10.1640): drinking guidance by country, always behind the Drinks "?" (nothing to switch on).
Follows the device region/timezone unless a country is chosen; UK/Australia/Canada/US each say their own official figures; unknown places get the general text; this week's units shown; the choice is remembered;
the weekly alcohol chart gets a dashed guideline line only where a weekly number exists (UK 14, Australia 12.5 in UK units)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', locale='en-GB', timezone_id='Europe/London')
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500)
    ev("localStorage.removeItem('mh_alc_region'); mhDrinksRender()")
    g = lambda: ev("document.getElementById('drinksGuide').innerText")
    if 'no more than 14 units a week' not in g(): f.add('BUG', f'1: a UK device gets the UK guidance: {g()[:120]}')
    if 'This week:' not in g(): f.add('BUG', '2: this week shown in the guidance')
    if ev("getComputedStyle(document.getElementById('drinksDetail')).display") != 'none': f.add('BUG', '3: behind the ? (hidden until opened)')
    if ev("!!document.getElementById('alcGuideChk')"): f.add('BUG', '4: nothing to switch on')
    for code, needle in [('AU', '10 standard drinks a week and no more than 4'), ('CA', '1 to 2 is low risk'), ('US', 'no numeric limit'), ('XX', 'Guidance differs by country')]:
        ev(f"mhAlcRegionSet('{code}')"); page.wait_for_timeout(150)
        if needle not in g(): f.add('BUG', f'5: {code}: {g()[:140]}')
    if ev("localStorage.getItem('mh_alc_region')") != 'XX': f.add('BUG', '6: choice remembered')
    ev("mhAlcRegionSet('')")
    if 'no more than 14 units' not in g(): f.add('BUG', '7: Automatic goes back to the device region')
    # a device in Australia / Canada / US by timezone
    for tz, loc, needle in [('Australia/Sydney', 'en-AU', '10 standard drinks'), ('America/Toronto', 'en-CA', '1 to 2 is low risk'), ('America/New_York', 'en-US', 'no numeric limit'), ('Asia/Tokyo', 'ja-JP', 'Guidance differs by country')]:
        c2 = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block', locale=loc, timezone_id=tz); p2 = c2.new_page(); p2.on('dialog', lambda d: d.accept())
        p2.goto('http://localhost:5757/'); p2.wait_for_timeout(1200)
        r = p2.evaluate("mhAlcRegion()"); txt = p2.evaluate("(()=>{const g=MH_ALC_GUIDES[mhAlcRegion()]; return g? g.text : MH_ALC_GENERAL})()")
        if needle not in txt: f.add('BUG', f'8: {tz}/{loc} -> {r}: {txt[:100]}')
        c2.close()
    # chart reference line
    ev("saveLibrary([{name:'Pint Of Lager',kcal:200,protein:2,carbs:12,fat:0,portion:'568ml',abv:4.2,categories:['alcohol','drinks: beer']}])")
    ev("(()=>{ const d=new Date(); const iso=n=>{const x=new Date(d); x.setDate(x.getDate()-n); return String(x.getDate()).padStart(2,'0')+'/'+String(x.getMonth()+1).padStart(2,'0')+'/'+String(x.getFullYear()).slice(2)}; state.history=[10,9,8].map(n=>({date:iso(n),totals:{kcal:1800,carbs:50},log:[{name:'Pint Of Lager',description:'Pint Of Lager',kcal:200,carbs:12,protein:2,fat:0,amount:'568ml',items:[{name:'Pint Of Lager',amount:'568ml'}]}]})); saveState(); })()")
    ev("switchTabById('trends'); setTrendsFilter(30, document.getElementById('trendsBtn30'))"); page.wait_for_timeout(2500)
    ds = lambda: ev("chartInstances.chartAlcohol ? chartInstances.chartAlcohol.data.datasets.map(x=>x.label) : null")
    d = ds()
    if not d or len(d) != 2 or '14' not in d[1]: f.add('BUG', f'9: UK guideline line on the chart: {d}')
    ev("mhAlcRegionSet('AU')"); page.wait_for_timeout(1500); d = ds()
    if not d or len(d) != 2 or '12.5' not in d[1]: f.add('BUG', f'10: Australia line in UK units: {d}')
    ev("mhAlcRegionSet('US')"); page.wait_for_timeout(1500); d = ds()
    if d and len(d) != 1: f.add('BUG', f'11: no line where there is no weekly number: {d}')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
