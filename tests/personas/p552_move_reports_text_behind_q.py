"""Persona 552: Move and Reports keep explainer text behind a "?" (Pete, 25 Nov 2026: "Text is starting to take over").
Exercise today, What if, Workouts, Body composition and Your journey (Move) and Include today / Query builder (Reports) show a short screen;
the "?" in the title opens the text, the choice survives a reload, and Workouts' empty state is one short line."""
import sys, re, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("switchTabById('move')"); page.wait_for_timeout(1500)
    vis = lambda i: ev("(()=>{const e=document.getElementById('%s');return !!e&&e.offsetParent!==null&&getComputedStyle(e).display!=='none'})()" % i)
    for i in ['exQ', 'wiQ', 'woQ', 'bcQ', 'jnQ']:
        check(f'{i}: text starts hidden', ev("!!document.getElementById('%s')" % i) and not vis(i))
    check('each Move card title has a ?', ev("['moveWorkoutsCard','moveBodycompCard','moveJourneyCard','activityCard','planCard'].every(c=>document.querySelector('#'+c+' .activity-card-title .mh-q'))"))
    ev("document.querySelector('#planCard .activity-card-title .mh-q').click()"); page.wait_for_timeout(300)
    check('tapping ? opens the What if text', vis('wiQ'))
    ev("mhWiSet('effort','Hard')"); page.wait_for_timeout(300)
    check('What if text stays open after the card redraws', vis('wiQ'))
    check('tapping ? did not fold the card', ev("document.getElementById('dash-plan-wrap').style.display!=='none'"))
    page.reload(); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(1200)
    check('open state survives a reload', vis('wiQ'))
    ev("document.querySelector('#planCard .activity-card-title .mh-q').click()"); page.wait_for_timeout(300)
    check('tapping again closes it', not vis('wiQ'))
    wo = ev("document.getElementById('woList').innerText.trim()")
    check('Workouts empty state is one short line', len(wo) < 45 and wo.count('\n') == 0, wo)
    page.click('#maintab-insights'); page.wait_for_timeout(800); page.click('#insightstab-reports'); page.wait_for_timeout(1500)
    t = ev("document.getElementById('view-reports').innerText")
    check('Reports: Include today label is short', 'Include today' in t and 'incomplete day' not in t, t[:300])
    check('Reports: no "Automated analysis" line', 'Automated analysis of patterns' not in t)
    check('Reports: Query builder second blurb gone from the screen', 'Keep a question you use' not in t, t[:200])
    check('no page errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
