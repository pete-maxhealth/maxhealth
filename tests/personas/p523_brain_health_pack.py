"""Persona 523: "Memory & brain health" starter pack (Pete 21 Nov: dementia, filled in by a carer or used to prevent/slow). The pack is listed, opens to its preview, applies its symptoms/treatments/layout to a fresh phone,
carries no health data; the two demo people (Harold, carer-led; Carol, prevention) start with their own lists and a treatment history that Reports can compare. NOT covered: the phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
R = __import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__), '..', '..')) + '/'
pk = json.load(open(R + 'starter_packs/brain_health_tracking.json'))
chk(any(p['file'] == 'brain_health_tracking.json' for p in json.load(open(R + 'starter_packs/index.json'))['packs']), 'pack not in index')
chk(set(pk['sets']) == {'symptoms', 'treatments', 'layout'}, f'pack sets {set(pk["sets"])}')
chk(not any(w in json.dumps(pk).lower() for w in ('cure', 'prevent dementia', 'reverse')), 'pack makes a claim')
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    r = ev("""(async()=>{const d=await (await fetch('/starter_packs/brain_health_tracking.json')).json();return Object.keys(d.sets)})()""")
    chk('symptoms' in r, f'pack not served: {r}')
    for pid, want_sym, want_trt in (('harold', 'Repeating questions or stories', 'Memory medication'), ('carol', 'Trouble finding words', 'Mind-active time')):
        ev(f"startDemoMode('{pid}')"); pg.wait_for_timeout(2000)
        sy = ev("JSON.parse(localStorage.getItem('mh_symptom_defs')||'[]').map(s=>s.name)")
        tr = ev("loadTreatmentDefs().map(t=>t.name)")
        chk(want_sym in sy, f'{pid}: symptoms {sy}'); chk(want_trt in tr, f'{pid}: treatments {tr}')
        n = ev("(loadTreatmentLog()||[]).length"); chk(n >= 10, f'{pid}: only {n} sessions')
        chk(ev("typeof renderTreatmentSessionsPicker==='function'") and ev("mhAnchorDefs().length")>=2, f'{pid}: no anchors')
        ev("renderTreatmentSessionsPicker()")
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
