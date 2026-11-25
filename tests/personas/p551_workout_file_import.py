"""Persona 551 (workouts step 3): import a workout file from the Workouts card.
A TCX and a GPX of the SAME synthetic walk (invented route) import as ONE session (the richer TCX wins, GPX only fills gaps); a second,
different walk is its own row; a file that is not a workout says so and adds nothing; Undo takes a fresh import back; the imported walk
folds with a Health Connect copy of it and shows Sources differ; it survives a reload."""
import sys, re, json, os, math; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import date, datetime, timedelta, timezone
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
def pts(start, n=60, lat=51.5000, lon=-0.1200):
    out = []
    for i in range(n):
        t = (start + timedelta(seconds=i * 60)).strftime('%Y-%m-%dT%H:%M:%SZ')
        out.append((t, lat + i * 0.0004, lon + i * 0.0004, 100 + (i % 10)))
    return out
def tcx(start, dist, hr):
    tp = ''.join(f'<Trackpoint><Time>{t}</Time><Position><LatitudeDegrees>{la}</LatitudeDegrees><LongitudeDegrees>{lo}</LongitudeDegrees></Position><HeartRateBpm><Value>{h}</Value></HeartRateBpm></Trackpoint>' for t, la, lo, h in pts(start))
    return f'<?xml version="1.0"?><TrainingCenterDatabase xmlns="http://www.garmin.com/xmlschemas/TrainingCenterDatabase/v2"><Activities><Activity Sport="Other"><Notes>Walking</Notes><Lap><TotalTimeSeconds>3540</TotalTimeSeconds><DistanceMeters>{dist}</DistanceMeters><Calories>200</Calories><AverageHeartRateBpm><Value>{hr}</Value></AverageHeartRateBpm><Track>{tp}</Track></Lap></Activity></Activities></TrainingCenterDatabase>'
def gpx(start):
    tp = ''.join(f'<trkpt lat="{la}" lon="{lo}"><time>{t}</time></trkpt>' for t, la, lo, h in pts(start))
    return f'<?xml version="1.0"?><gpx version="1.1" creator="Test watch" xmlns="http://www.topografix.com/GPX/1/1"><trk><name>Walking</name><trkseg>{tp}</trkseg></trk></gpx>'
d1 = (datetime.now(timezone.utc) - timedelta(days=2)).replace(hour=9, minute=0, second=0, microsecond=0)
d2 = d1 - timedelta(days=1)
with fresh_server() as root, sync_playwright() as pw:
    # a Health Connect copy of walk 1 (same device) with a different distance
    json.dump([{'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': d1.strftime('%Y-%m-%dT%H:%M:%SZ'), 'end': (d1 + timedelta(minutes=59)).strftime('%Y-%m-%dT%H:%M:%SZ'), 'distance_m': 3400, 'hr_avg': 111}], open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    tmp = os.path.join(root, 'up'); os.makedirs(tmp)
    open(f'{tmp}/walk1.tcx', 'w').write(tcx(d1, 3000, 110)); open(f'{tmp}/walk1.gpx', 'w').write(gpx(d1))
    open(f'{tmp}/walk2.tcx', 'w').write(tcx(d2, 2500, 105)); open(f'{tmp}/notes.txt', 'w').write('this is not a workout')
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('Import button sits beside Add a session, same style', ev("(()=>{const b=[...document.querySelectorAll('#moveWorkoutsCard button')].filter(x=>/Add a session|Import a workout file/.test(x.textContent)); return b.length==2 && b[0].style.border==b[1].style.border && b[0].style.fontSize==b[1].style.fontSize})()"))
    rows0 = ev("document.querySelectorAll('#woList .mh-wo-row').length")
    check('starts with the one Health Connect walk', rows0 == 1)
    page.set_input_files('#woFile', f'{tmp}/notes.txt'); page.wait_for_timeout(1200)
    check('a non-workout file is refused in words', 'could not read' in ev("document.getElementById('toast').innerText").lower() or 'Could not read' in ev("document.getElementById('toast').innerText"), ev("document.getElementById('toast').innerText"))
    check('and adds nothing', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 1)
    page.set_input_files('#woFile', f'{tmp}/walk1.gpx'); page.wait_for_timeout(1500)
    t = ev("document.getElementById('woList').innerText")
    check('GPX of walk 1 folds with the Health Connect copy (one row)', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 1, t)
    page.set_input_files('#woFile', f'{tmp}/walk1.tcx'); page.wait_for_timeout(1500)
    t = ev("document.getElementById('woList').innerText")
    check('TCX of the same walk is the same session, still one row', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 1, t)
    check('Sources differ is offered (3.4 km vs the watch file 3.00 km)', 'Sources differ' in t and 'distance' in t.lower(), t)
    check('row names both routes', 'Health Connect' in t and 'file' in t, t)
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(400)
    sheet = ev("document.getElementById('woSheet').innerText")
    check('the file copy offers the watch\'s own 3.00 km, not a calculated figure', '3.00 km' in sheet and '3.40 km' in sheet, sheet)
    ev("mhWoClose()")
    page.set_input_files('#woFile', f'{tmp}/walk2.tcx'); page.wait_for_timeout(1500)
    check('a different walk is its own row', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 2)
    page.locator('.toast-undo').first.click(); page.wait_for_timeout(1200)
    check('Undo takes a fresh import back', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 1)
    page.set_input_files('#woFile', f'{tmp}/walk2.tcx'); page.wait_for_timeout(1500)
    page.reload(); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('imports survive a reload', ev("document.querySelectorAll('#woList .mh-wo-row').length") == 2)
    page.locator('#moveWorkoutsCard').scroll_into_view_if_needed(); page.wait_for_timeout(300); page.screenshot(path='/tmp/wo_import.png')
    check('no JS errors', not errs, str(errs))
    br.close()
print('findings', len(bad)); sys.exit(1 if bad else 0)
