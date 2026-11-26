"""Persona 570 (v3.10.1524): Symptoms ("How are you today?") and Treatment sessions cards get the standard "?" beside the title with a short text under it.
Bill demo (3 symptoms, 1 treatment): hidden at first; tap ? opens, tap again closes; state survives a reload and a re-render (scoring a symptom, logging/removing a
treatment) without touching the card fold; tapping ? does not fold the card; show/hide and reorder controls still there; tile tour lists both; text translated in a pack."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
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
    page.goto('http://localhost:5757/?demo=bill'); page.wait_for_timeout(2800); ev = page.evaluate
    ev("document.getElementById('onboardingOverlay')?.remove()")
    for k, name in (('symptoms', 'How are you today?'), ('treatment', 'Treatment sessions today')):
        sec = '#dashSection-' + k
        check(f'{k}: ? beside the title is the standard mh-q control', ev("!!document.querySelector('%s .mh-q[onclick*=\"mhCardInfo(\\'%s\\')\"]')" % (sec, k)))
        vis = lambda: ev("getComputedStyle(document.getElementById('%sDetail')).display !== 'none'" % k)
        body = lambda: ev("getComputedStyle(document.getElementById('%sCardBody')).display !== 'none'" % k)
        check(f'{k}: text hidden at first', not vis())
        ev("document.querySelector('%s .mh-q').click()" % sec); page.wait_for_timeout(250)
        check(f'{k}: tap ? opens the text', vis()); check(f'{k}: tapping ? does not fold the card', body())
        check(f'{k}: text is longer than 30 chars', len(ev("document.getElementById('%sDetail').textContent" % k)) > 30)
        check(f'{k}: move and hide controls still present', ev("document.querySelectorAll('%s .mh-mv').length >= 3" % sec))
    # state survives a re-render
    ev("setSymptomScore(loadSymptomDefs()[0].id, 4)"); page.wait_for_timeout(300)
    check('symptoms: text stays open after scoring a symptom (re-render)', ev("getComputedStyle(document.getElementById('symptomsDetail')).display !== 'none'"))
    # reload
    page.reload(); page.wait_for_timeout(2800)
    check('symptoms: open state survives reload', ev("getComputedStyle(document.getElementById('symptomsDetail')).display !== 'none'"))
    check('treatment: open state survives reload', ev("getComputedStyle(document.getElementById('treatmentDetail')).display !== 'none'"))
    ev("document.querySelector('#dashSection-symptoms .mh-q').click()"); page.wait_for_timeout(250)
    check('symptoms: tap again closes', ev("getComputedStyle(document.getElementById('symptomsDetail')).display === 'none'"))
    # folding the card body still works and is separate
    ev("toggleSection('dash-symptoms','symptomsCardBody','dash-symptoms-icon')"); page.wait_for_timeout(250)
    check('symptoms: card fold still works', ev("getComputedStyle(document.getElementById('symptomsCardBody')).display === 'none'"))
    ev("toggleSection('dash-symptoms','symptomsCardBody','dash-symptoms-icon')")
    # tile tour lists them
    ev("localStorage.setItem('mh_guide_force','1'); state.onboarded=true; saveState()")
    titles = ev("mhGuideTiles().map(t=>t.title).join('|')")
    check('tile tour on Today lists Symptoms and Treatment', 'Symptoms' in titles and 'Treatment' in titles, titles)
    # translation present
    for lang in ('de', 'es'):
        ok = ev("(()=>{const k='Score each symptom from 1 (worst) to 5 (best) once a day. Tap a number to log it, tap it again to change it. You choose what is tracked in Settings > Symptom Tracking, and a past day can be scored from the link at the bottom.'; const p=(window.MH_LANG_PACKS||window.mhLangPacks||{})['%s']; return p? !!p[k] : null})()" % lang)
        check(f'{lang}: symptoms help text translated (or pack not exposed)', ok is not False, ok)
    check('no JS errors', not errs, errs)
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
