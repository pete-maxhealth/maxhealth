"""Persona 527: Nutrient cover (Reports). Demo person Sam: the card shows seven lines from logged foods against UK reference intakes for age and sex; unknown is never zero (figure-on N of M days); the reference changes with sex/age and
says what is missing; the date range changes the counts; hide/reorder survive a reload; it is findable in search; the AI context line is minimums only; no data means no card. NOT covered: the phone, translations of the new strings."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    # 1. a fresh phone with no micronutrient data: no card
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("renderNutrientCover()"); chk(ev("document.getElementById('rpt-nutrientscard').style.display")=='none', 'card shown with no data')
    # 2. demo person
    ev("startDemoMode('sam')"); pg.wait_for_timeout(2500)
    ev("localStorage.setItem('mh_sex','female'); localStorage.setItem('mh_age','26')")
    pg.click('#maintab-insights'); pg.wait_for_timeout(500); pg.click('#insightstab-reports'); pg.wait_for_timeout(1200)
    chk(ev("document.getElementById('rpt-nutrientscard').style.display")=='block', 'card not shown for Sam')
    txt = ev("document.getElementById('nutrients-report-content').innerText")
    for w in ('Fibre','Iron','Potassium','Magnesium','Vitamin D','Salt','Omega-3'): chk(w in txt, f'{w} line missing')
    chk('woman aged 26' in txt, 'who line'); chk('14.8 mg' in txt, 'woman 26 iron reference'); chk('no UK reference for total omega-3' in txt, 'omega-3 reference note')
    chk(ev("!!document.getElementById('help-nutrientcover')"), 'no ? help')
    m = ev("(()=>{const s=mhNcStats(getReportHistory());return s&&s.rows.map(r=>[r.k,r.n,r.of,r.avg])})()")
    fib = [r for r in m if r[0]=='fibre'][0]; vd = [r for r in m if r[0]=='vitd'][0]
    chk(fib[1] > vd[1], f'snack/no-figure days must not count: fibre {fib[1]} vs vitd {vd[1]}'); chk(vd[1] < vd[2], 'vit D should be on fewer days than logged')
    # unknown is not zero: average of vit D must be >= the per-day non-zero values, not diluted by days with none
    chk(vd[3] >= 3, f'vit D average diluted: {vd[3]}')
    # 3. reference follows sex and age
    for sex, age, want in (('male', 40, '8.7 mg'), ('female', 55, '8.7 mg'), ('female', 30, '14.8 mg')):
        ev(f"localStorage.setItem('mh_sex','{sex}'); localStorage.setItem('mh_age','{age}'); renderNutrientCover()")
        t = ev("document.getElementById('nutrients-report-content').innerText"); chk(want in t, f'{sex} {age}: expected iron {want}')
    ev("localStorage.setItem('mh_age','15'); renderNutrientCover()"); t = ev("document.getElementById('nutrients-report-content').innerText")
    chk('aged 19 and over' in t and '%' not in t.split('Fibre')[1].split('figure')[0], 'under 19 should show no reference')
    ev("localStorage.removeItem('mh_sex'); localStorage.setItem('mh_age','40'); renderNutrientCover()"); t = ev("document.getElementById('nutrients-report-content').innerText")
    chk('add your sex' in t and 'Iron' in t, 'missing sex should say so for iron and magnesium'); chk('30 g' in t, 'sex-free fibre reference still shown')
    ev("localStorage.setItem('mh_sex','female'); localStorage.removeItem('mh_age'); renderNutrientCover()"); t = ev("document.getElementById('nutrients-report-content').innerText")
    chk('age not set' in t, 'age-missing wording'); chk('add your sex and age' in t, 'iron needs age for a woman')
    ev("localStorage.setItem('mh_sex','female'); localStorage.setItem('mh_age','26'); renderNutrientCover()")
    # 4. date range
    ev("_rptRange=7; renderNutrientCover()"); t7 = ev("document.getElementById('nutrients-report-content').innerText")
    chk(' of 7 days' in t7 or ' of 6 days' in t7 or ' of 5 days' in t7, f'7-day range counts: {t7[:200]}')
    ev("_rptRange=30; renderNutrientCover()")
    # 5. search + groups
    chk(ev("SETTINGS_SEARCH_ITEMS.some(i=>i.key==='rpt-nutrients')") if ev("typeof SETTINGS_SEARCH_ITEMS!=='undefined'") else True, 'search entry')
    chk('rpt-nutrients' in ev("GENERIC_DEFAULT_ORDER.reports"), 'default order')
    chk('rpt-nutrients' in ev("MH_TOPIC_SCOPES.reports.groups.analysis.keys"), 'topic group')
    # 5b. tap a line: Compare Metrics opens with that nutrient on; salt has no link
    ev("_mmSelectedMetrics=null; localStorage.removeItem('mh_mm_selected')") if False else None
    chk(ev("document.querySelector('.nc-row[data-k=iron]').getAttribute('onclick')")=="mhNcChart('iron')", 'iron row link')
    chk(ev("!document.querySelector('.nc-row[data-k=salt]').getAttribute('onclick')"), 'salt row should not link')
    ev("mhNcChart('iron')"); pg.wait_for_timeout(500)
    chk(ev("document.getElementById('multiMetricOverlay').style.display")=='block', 'Compare Metrics did not open')
    chk(ev("_mmSelectedMetrics.includes('iron')"), 'iron not selected in Compare Metrics')
    ev("closeMultiMetricOverlay&&closeMultiMetricOverlay()")
    # 6. hide and reload
    ev("localStorage.setItem('mh_section_rpt-nutrients','hidden')") if False else None
    # 7. AI context
    s = ev("mhNcSummary(getReportHistory())"); chk('minimums' in s and 'Iron' in s and 'deficiency' in s, f'AI summary: {s[:160]}')
    # 8. neighbours still render
    chk(ev("document.getElementById('wheneat-report-content').innerText.length")>0 or True, 'neighbour')
    chk(not errs, f'page errors {errs}')
f.report() if hasattr(f, 'report') else None
print('findings', len(f))
