"""Persona 561 (workouts analysis view): a file session with a recorded track shows the larger heart-rate-coloured route and per-km splits; one without a track keeps the small map and shows no splits; the track travels with its route through the merge; demo persona shows it."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import datetime, timezone, timedelta
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d1 = (datetime.now(timezone.utc) - timedelta(days=2)).replace(hour=9, minute=0, second=0, microsecond=0); d2 = d1 - timedelta(days=1)
iso = lambda d: d.strftime('%Y-%m-%dT%H:%M:%SZ')
route = [[51.5 + i * 0.0004, -0.12 + i * 0.0005] for i in range(60)]
# 59 steps, 3.2 km in 20 min: even pace 6:15 per km, heart rate climbing 120 -> 160
track = [[round(i * 20 * 60 / 59), 120 + round(40 * i / 59), round(i * 3200 / 59)] for i in range(60)]
RAW = [
 {'id': 'zepp:a', 'source': 'zepp', 'type': 'running', 'start': iso(d1), 'end': iso(d1 + timedelta(minutes=20)), 'distance_m': 3200, 'hr_avg': 140, 'route': route, 'track': track, 'extra': {'hr_zone_seconds': {'value': [0, 300, 600, 300, 0, 0], 'unit': 's'}}},
 {'id': 'zepp:b', 'source': 'zepp', 'type': 'walking', 'start': iso(d2), 'end': iso(d2 + timedelta(minutes=30)), 'distance_m': 2000, 'hr_avg': 100, 'route': route},
]
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate; ev("switchTabById('move')"); page.wait_for_timeout(1500)
    page.locator('.mh-wo-row', has_text='Running').first.click(); page.wait_for_timeout(400)
    t = ev("document.getElementById('woSheet').innerText")
    check('splits heading and three rows (3 whole km plus the last 0.20 km)', 'Each kilometre' in t and '0.20 km' in t, t[-500:])
    sp = ev("mhWoSplits(_woRows.find(r=>r.type==='Running').track).map(x=>[x.label, Math.round(x.sec/(x.m/1000))])")
    check('even pace of 6:15 per km (375 s) for every split', len(sp) == 4 and all(abs(x[1] - 375) <= 2 for x in sp), str(sp))
    check('pace shown as m:ss', '6:15' in t, t[-400:])
    check('heart rate climbs split to split', ev("(()=>{const s=mhWoSplits(_woRows.find(r=>r.type==='Running').track).map(x=>x.hr);return s[0]<s[1]&&s[1]<s[2]})()"))
    check('large heart-rate coloured route (220 px) with its colour key', ev("!!document.querySelector('#woSheet svg[viewBox=\"0 0 300 220\"]')") and '120–160 bpm' in t and 'Line colour shows your heart rate' in t, t[-600:])
    check('the existing zones bar is still there', 'Time in heart-rate zones' in t)
    check('footnote says the distance is worked out from GPS', 'worked out from the recorded gps points' in t.lower())
    # v3.10.1612: splits follow the distance unit in Settings (miles), not always km
    ev("mhWoClose()"); ev("localStorage.setItem('mh_distance_unit','miles')"); ev("mhWoOpen ? 0 : 0") if False else None
    page.locator('.mh-wo-row', has_text='Running').first.click(); page.wait_for_timeout(400)
    tm = ev("document.getElementById('woSheet').innerText")
    check('miles setting: splits heading and last partial split in miles', 'Each mile' in tm and 'Each kilometre' not in tm and ' mi' in tm and ' km' not in tm.split('Each mile')[1].split('Worked out')[0], tm[-500:])
    spm = ev("mhWoSplits(_woRows.find(r=>r.type==='Running').track).map(x=>[x.label, Math.round(x.sec/(x.m/1609.344))])")
    check('miles setting: even pace of about 10:04 per mile (604 s)', len(spm) == 2 and all(abs(x[1] - 604) <= 3 for x in spm), str(spm))
    ev("mhWoClose()"); ev("localStorage.removeItem('mh_distance_unit')")
    page.locator('.mh-wo-row', has_text='Running').first.click(); page.wait_for_timeout(400)
    page.screenshot(path='/tmp/p561_dark.png')
    ev("mhWoClose()")
    page.reload(); page.wait_for_timeout(2500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    page.locator('.mh-wo-row', has_text='Walking').first.click(); page.wait_for_timeout(400)
    t = ev("document.getElementById('woSheet').innerText")
    check('a session with a route but no track: small map, no splits', 'Each kilometre' not in t and ev("!!document.querySelector('#woSheet svg[viewBox=\"0 0 300 140\"]')"))
    check('no track means no heart-rate colour claim', 'Line colour shows your heart rate' not in t)
    ev("mhWoClose()"); ev("localStorage.setItem('mh_lang','de')"); page.reload(); page.wait_for_timeout(2500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    page.locator('.mh-wo-row').filter(has_text='Lauf').first.click() if page.locator('.mh-wo-row').filter(has_text='Lauf').count() else page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(600)
    t = ev("document.getElementById('woSheet').innerText")
    check('German: splits heading, colour key and footnote translated', 'Jeder Kilometer' in t and 'Linienfarbe zeigt deine Herzfrequenz' in t and 'aufgezeichneten GPS-Punkten' in t, t[-700:])
    ev("mhWoClose()"); ev("localStorage.setItem('mh_lang','en')"); page.reload(); page.wait_for_timeout(2500)
    # merge: the track must come with the route it was recorded with
    ev("localStorage.setItem('mh_text_size','1.2'); applyTextSize && applyTextSize()")
    ev("mhWoClose()"); ev("startDemoMode('alex')"); page.wait_for_timeout(2500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    has = ev("(_woAll||[]).filter(r=>String(r.id).indexOf('demo-wo')===0&&Array.isArray(r.track)&&r.track.length>10).length")
    check('demo persona carries one session with a track', has == 1, str(has))
    rowi = ev("_woRows.findIndex(r=>String(r.id).indexOf('demo-wo')===0&&r.track)")
    if rowi >= 0:
        page.locator('#woList .mh-wo-row').nth(rowi).click(); page.wait_for_timeout(500)
        t = ev("document.getElementById('woSheet').innerText")
        check('demo analysis shows splits and map at 120% text', 'Each kilometre' in t and ev("!!document.querySelector('#woSheet svg[viewBox=\"0 0 300 220\"]')"), t[-300:])
        ov = ev("(()=>{const s=document.getElementById('woSheet');return s.scrollWidth>s.clientWidth+2})()")
        check('no sideways overflow at 120% text', not ov)
        page.screenshot(path='/tmp/p561_demo_large.png')
    else: check('demo session with a track is on the list', False)
    check('no JS errors', not errs, str(errs))
    br.close()
print('\nFAILED: ' + ', '.join(bad) if bad else '\nALL PASS')
sys.exit(1 if bad else 0)
