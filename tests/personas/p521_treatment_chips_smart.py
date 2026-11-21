"""Persona 521: Treatment Analysis & Sessions chips are smarter (Pete 21 Nov). Near-duplicate tags merge in this view only
(Exercise: Walk = Walking; bare "Resistance Bands" = "Exercise: Resistance Bands"), tags group under their category with counts,
busiest first, long groups fold behind "+N more", selection survives, results still compute, history untouched, light+dark render.
NOT covered: the phone itself."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(1500)
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
    ev("""(()=>{const tags=['Exercise: Walk','Exercise: Walking','Resistance Bands','Exercise: Resistance Bands','Exercise: Yoga','Exercise: Cycling','Exercise: Swim','Exercise: Run','Exercise: Row','Exercise: Hike','Pizza night','Chemo','Exercise: Resistance','Exercise: Cardio','Exercise: Mixed Cardio','Exercise'];
      const h=state.history; tags.forEach((t,i)=>{for(let k=0;k<=(i%4);k++){const d=h[(i*3+k)%h.length]; d.notes=(d.notes?d.notes+', ':'')+t;}});
      state.history=h; saveState();})()""")
    before = ev("JSON.stringify(state.history.map(d=>d.notes))")
    r = ev("""(()=>{const d=mhAnchorDefs().filter(t=>t.isTag).map(t=>t.name);return d})()""")
    chk(sum('Walk' in n for n in r) == 1, f'walk not merged: {r}')
    chk(sum('Resistance Bands' in n for n in r) == 1, f'resistance bands not merged: {r}')
    chk(any(n.endswith('Resistance') for n in r), f'Resistance category missing: {r}')
    chk(not any(n.endswith('Walk') for n in r), f'short form kept: {r}')
    ev("renderTreatmentSessionsPicker()")
    html = ev("document.getElementById('treatment-sessions-content').innerText")
    chk('Exercise' in html and 'Other tags' in html, 'tag groups missing')
    chk('Walking' not in html, 'tag group not folded by default')
    nb = ev("document.querySelectorAll('#treatment-sessions-content button').length")
    ev("toggleTsGroup('exercise')")
    chk('Walking' in ev("document.getElementById('treatment-sessions-content').innerText"), 'group did not expand')
    chk(ev("document.querySelectorAll('#treatment-sessions-content button').length") > nb, 'no extra chips after expand')
    ev("toggleTsGroup('exercise')")
    ev("toggleTsGroup('__real',true)"); chk('PT Session' not in ev("document.getElementById('treatment-sessions-content').innerText"), 'Treatments did not fold')
    ev("toggleTsGroup('__real',true)")
    ev("toggleTsGroup('exercise')")
    ev("_tsOpenGroups['exercise']=true; renderTreatmentSessionsPicker()")
    nest = ev("document.getElementById('treatment-sessions-content').innerText")
    chk('↳ Resistance Bands' in nest and '↳ Mixed Cardio' in nest, f'category members not nested: {nest[:300]!r}')
    res = ev("mhAnchorSessions('tag:exercise: resistance').map(s=>s.date)"); bands = ev("mhAnchorSessions('tag:exercise: resistance bands').map(s=>s.date)")
    chk(set(bands) <= set(res) and len(res) > 0, 'category does not include its members days')
    chk(ev("mhAnchorDefs().filter(t=>t.id==='tag:exercise').length") == 0, 'bare Exercise tag listed beside Any Exercise')
    chk(ev("mhAnchorSessions('tagcat:exercise').length") >= len(set(res)), 'Any Exercise smaller than a member category')
    ev("toggleTsGroup('exercise')")
    ev("toggleTreatmentSessionPill('tagcat:exercise')"); ev("toggleTreatmentMetricPill('weight')")
    ev("renderTreatmentSessionsPicker()")
    chk(ev("_treatmentSessionsSelected.includes('tagcat:exercise')"), 'selection lost on redraw')
    chk(ev("mhAnchorSessions('tagcat:exercise').length")>0, 'category sessions empty')
    chk(ev("JSON.stringify(state.history.map(d=>d.notes))") == before, 'history notes changed')
    t=ev("document.getElementById('treatment-sessions-content').innerText")
    chk('chosen' in t, 'metric group with a chosen metric not flagged')
    ev("_treatmentMetricsSelected=[]; renderTreatmentSessionsPicker()")
    nb=ev("document.querySelectorAll('#treatment-sessions-content button').length")
    ev("toggleTsMetricGroup('Nutrition')"); nb2=ev("document.querySelectorAll('#treatment-sessions-content button').length")
    chk(nb2>nb, f'metric group did not expand {nb}->{nb2}')
    ev("toggleTreatmentMetricPill('calories')"); chk(ev("_treatmentMetricsSelected.includes('calories')"),'metric pick lost')
    for th in ('dark', 'light'):
        ev(f"document.documentElement.setAttribute('data-theme','{th}')")
        ev("document.getElementById('treatment-sessions-content').scrollIntoView()")
        ev("document.getElementById('treatment-sessions-section').style.display='block'")
        pg.screenshot(path=f'/tmp/p521_{th}.png')
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
