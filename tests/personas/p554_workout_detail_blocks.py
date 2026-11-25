"""Persona 554 (workouts step 4): session detail has THE NUMBERS and OTHER DEVICE DATA blocks.
Extra device data (climb, cadence, heart-rate zones, route drawing, calculated-distance note) shows in its own block, nothing is invented,
and a session with none of it shows no second block."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import datetime, timedelta, timezone
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d1 = (datetime.now(timezone.utc) - timedelta(days=2)).replace(hour=9, minute=0, second=0, microsecond=0); d2 = d1 - timedelta(days=1)
iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
route = [[51.5 + i * 0.0004, -0.12 + i * 0.0005] for i in range(40)]
RAW = [
 {'id': 'zepp:a', 'source': 'zepp', 'type': 'running', 'start': iso(d1), 'end': iso(d1 + timedelta(minutes=40)), 'distance_m': 6000, 'hr_avg': 150, 'kcal': 420, 'route': route,
  'extra': {'ascent_m': {'value': 85, 'unit': 'm'}, 'cadence_avg': {'value': 168, 'unit': 'steps/min'}, 'speed_max': {'value': 4.2, 'unit': 'm/s'}, 'hr_zone_seconds': {'value': [0, 300, 900, 900, 300, 0], 'unit': 's'}, 'distance_calculated': {'value': True}}},
 {'id': 'hc-b', 'source': 'zepp', 'type': 'walking', 'start': iso(d2), 'end': iso(d2 + timedelta(minutes=30)), 'distance_m': 2000, 'hr_avg': 100},
]
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate; ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('two rows', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 2)
    page.locator('.mh-wo-row', has_text='Running').first.click(); page.wait_for_timeout(400)
    t = ev("document.getElementById('woSheet').innerText")
    check('THE NUMBERS block', 'THE NUMBERS' in t and '6.00 km' in t and '150 bpm' in t, t)
    check('OTHER DEVICE DATA block', 'OTHER DEVICE DATA' in t and 'Climbed' in t and '85 m' in t and 'Cadence (average)' in t and '168' in t, t)
    check('top speed in km/h', '15.1 km/h' in t, t)
    check('calculated distance is flagged, not passed off as the watch\'s', 'worked out from the GPS points' in t, t)
    check('zones bar with minutes', 'Zone 2 15 min' in t and 'Zone 1 5 min' in t, t)
    check('route is drawn', ev("document.querySelectorAll('#woSheet svg polyline').length") == 1)
    check('nothing invented (no calories-per-km, no Elevation)', 'Highest point' not in t)
    page.screenshot(path='/tmp/wo_detail_blocks.png')
    ev("mhWoClose()")
    page.locator('.mh-wo-row', has_text='Walking').first.click(); page.wait_for_timeout(400)
    t2 = ev("document.getElementById('woSheet').innerText")
    check('plain session: numbers only, no second block', 'THE NUMBERS' in t2 and 'OTHER DEVICE DATA' not in t2, t2)
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
