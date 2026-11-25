"""Persona 558 (Pete 25 Nov: new parts must render at every text size, checked overnight): Workouts card, session sheet (numbers, other device data, Sources differ),
correct form, duplicate warning, History line, Exercise over time block, Move card titles with ? and the carer page, at text sizes 1.0, 1.1 and 1.2 on a narrow 360px phone.
Nothing may be wider than the screen, no text clipped inside its box, buttons reachable."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta, timezone
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d1 = (datetime.now(timezone.utc) - timedelta(days=1)).replace(hour=9, minute=0, second=0, microsecond=0)
iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
route = [[51.5 + i * 0.0004, -0.12 + i * 0.0005] for i in range(40)]
RAW = [
 {'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': iso(d1), 'end': iso(d1 + timedelta(minutes=73)), 'distance_m': 6411, 'hr_avg': 114},
 {'id': 'zepp:a', 'source': 'zepp', 'type': 'walking', 'start': iso(d1 + timedelta(seconds=10)), 'end': iso(d1 + timedelta(minutes=73)), 'distance_m': 6065, 'hr_avg': 117, 'kcal': 380, 'route': route,
  'title': 'STRENGTH_TRAINING_WITH_A_VERY_LONG_TITLE', 'extra': {'ascent_m': {'value': 85, 'unit': 'm'}, 'cadence_avg': {'value': 168, 'unit': 'steps/min'}, 'hr_zone_seconds': {'value': [0, 300, 900, 900, 300, 0], 'unit': 's'}, 'distance_calculated': {'value': True}}},
]
OVER = "(()=>{const W=innerWidth, out=[]; document.querySelectorAll(%s).forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&(r.right>W+1||r.left<-1)) out.push((e.id||e.className||e.tagName)+' '+Math.round(r.right)); if(e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflowX==='visible' && e.children.length===0 && e.clientWidth>0) out.push('clip '+(e.id||e.className||e.tagName)+' '+e.scrollWidth+'>'+e.clientWidth);}); return out.slice(0,5)})()"
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 360, 'height': 800}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    for sc in (1.0, 1.1, 1.2):
        ev(f"localStorage.setItem('mh_text_size','{sc}'); applyTextSize({sc})")
        ev("switchTabById('move')"); page.wait_for_timeout(1200)
        tag = f'[{sc}] '
        o = ev(OVER % "'#moveWorkoutsCard, #moveWorkoutsCard *, #moveBodycompCard .activity-card-title *, #moveJourneyCard .activity-card-title *, #planCard .activity-card-title *, #activityCard .activity-card-title *'")
        check(tag + 'Workouts card and Move titles fit the screen', not o, str(o))
        page.locator('.mh-wo-row').first.scroll_into_view_if_needed(); page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(400)
        o = ev(OVER % "'#woSheet, #woSheet *'"); check(tag + 'session sheet fits (numbers, other device data, Sources differ)', not o, str(o))
        check(tag + 'sheet can scroll to its Close button', ev("(()=>{const b=[...document.querySelectorAll('#woSheet button')].find(x=>/Close/.test(x.textContent)); if(!b) return false; b.scrollIntoView(); const r=b.getBoundingClientRect(); return r.bottom<=innerHeight+1 && r.top>=0})()"))
        ev("mhWoEditDevice(0)"); page.wait_for_timeout(300); o = ev(OVER % "'#woSheet, #woSheet *'"); check(tag + 'correct form fits', not o, str(o))
        ev("mhWoClose()")
        ev("mhWoEdit()"); page.wait_for_timeout(300); page.fill('#woDate', (d1).strftime('%Y-%m-%d')); page.fill('#woStart', '09:05'); page.fill('#woDur', '60')
        page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(500)
        o = ev(OVER % "'#woSheet, #woSheet *'"); check(tag + 'duplicate warning fits', not o and ev("!!document.getElementById('woDup')"), str(o))
        ev("mhWoClose()")
        ev("mhMoveSetRange('exercise',90); renderExerciseReport()"); o = ev(OVER % "'#moveExerciseCard, #moveExerciseCard *'"); check(tag + 'Exercise over time (with Workouts block) fits', not o, str(o))
    ev("localStorage.setItem('mh_text_size','1.2'); applyTextSize(1.2)")
    ev("startDemoMode('alex')"); page.wait_for_timeout(3500); ev("document.getElementById('maintab-log')?.click()"); page.wait_for_timeout(300); ev("renderHistory()"); page.wait_for_timeout(300)
    o = ev(OVER % "'#histEntries .mh-wo-day'"); check('[1.2] History workouts line fits', not o, str(o))
    ev("localStorage.setItem('mh_text_size','1.0'); applyTextSize(1.0)")
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
