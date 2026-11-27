"""Persona 589 (v3.10.1547): Workouts, Pete 27 Nov: the watch's heart rate / track decides start and end of a workout; no two sessions may overlap.
Merged typed+device row shows the DEVICE times (and says so); a typed session that only partly overlaps a device or typed one is not saved, the app says why and offers the fixed times with one tap (then Save works);
editing is checked too; back-to-back is fine; a late device upload overlapping a typed entry flags both rows; reload keeps it. Invented data, demo-safe fresh server."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import date, timedelta
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d = (date.today() - timedelta(days=1)).isoformat()
RAW = [{'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': f'{d}T09:50:00Z', 'end': f'{d}T11:03:00Z', 'distance_m': 6411, 'hr_avg': 114}]
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); page = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block').new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("switchTabById('move')"); page.wait_for_timeout(1500)
    loc = ev(f"(()=>{{const f=t=>{{const x=new Date(t);return String(x.getHours()).padStart(2,'0')+':'+String(x.getMinutes()).padStart(2,'0')}};const x=new Date('{d}T09:50:00Z');return [f('{d}T09:50:00Z'), f('{d}T11:03:00Z'), x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')]}})()")
    def hm_add(mins, h, m): t = h * 60 + m + mins; return f'{(t // 60) % 24:02d}:{t % 60:02d}'
    sh, sm = map(int, loc[0].split(':')); eh, em = map(int, loc[1].split(':'))
    def add(st, en, kind='Walking', date_=None):
        ev("mhWoEdit()"); page.wait_for_timeout(300)
        page.select_option('#woType', kind); page.fill('#woDate', date_ or loc[2]); page.fill('#woStart', st); page.fill('#woEnd', en)
        page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(500)
    dup = lambda: ev("document.getElementById('woDup') ? document.getElementById('woDup').innerText : ''")
    # 1. typed walk, mostly the same time as the watch's: merge, watch times win
    add(hm_add(5, sh, sm), hm_add(-5, eh, em)); check('mostly the same as the watch: asks to merge', 'Save and merge' in dup(), dup())
    page.locator('#woDup button', has_text='Save and merge').click(); page.wait_for_timeout(1000)
    row = ev("(()=>{const r=_woRows.find(x=>x.origin==='manual');return r?[r.start,r.end,r.times_from||'']:null})()")
    check('merged row carries the device start and end, not the typed ones', row and row[0].startswith(f'{d}T09:50') and row[1].startswith(f'{d}T11:03') and row[2] == 'Zepp', row)
    check('list says where the times came from', 'Start and end from Zepp' in ev("document.getElementById('woList').innerText"))
    # 2. a second typed session that overlaps the merged walk: blocked, with a one-tap fix
    add(hm_add(-20, eh, em), hm_add(30, eh, em), 'Cycling')
    w = dup(); check('partly overlapping the watch session is blocked with the reason', 'overlaps' in w.lower() and 'cannot be at the same time' in w and "heart rate decides" in w, w)
    check('nothing saved', ev("state.workoutSessions.length") == 1)
    fixbtn = page.locator('#woDup button', has_text='Use ')
    check('fixed times are offered', fixbtn.count() == 1, w)
    fixbtn.click(); page.wait_for_timeout(200)
    check('the fix fills start at the end of the watch session', ev("document.getElementById('woStart').value") == loc[1], ev("document.getElementById('woStart').value"))
    page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(900)
    check('after the fix it saves, no overlap (2 typed)', ev("state.workoutSessions.length") == 2 and not ev("!!document.getElementById('woDup')"), dup())
    # 3. back-to-back is fine
    add(hm_add(30, eh, em), hm_add(60, eh, em), 'Strength training')
    check('back-to-back with no gap saves', ev("state.workoutSessions.length") == 3, dup())
    # 4. editing is checked too: stretch the cycling into the strength session
    cyc = ev("state.workoutSessions.find(x=>/cycl/i.test(x.type)).id")
    ev(f"mhWoEdit('{cyc}')"); page.wait_for_timeout(300); page.fill('#woEnd', hm_add(40, eh, em))
    page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(500)
    check('editing into another session is blocked too', 'overlaps' in dup().lower(), dup())
    ev("mhWoClose()")
    # 5. survives reload, list has no overlap flags
    page.reload(); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('after reload still 3 typed sessions and no overlap warnings in the list', ev("state.workoutSessions.length") == 3 and 'Overlaps your' not in ev("document.getElementById('woList').innerText"), ev("document.getElementById('woList').innerText")[:300])
    # 6. late upload: a device session partly overlapping a typed entry flags both
    json.dump(RAW + [{'id': 'hc-9', 'source': 'ringconn', 'type': 'strength_training', 'start': f'{d}T13:00:00Z', 'end': f'{d}T14:00:00Z', 'hr_avg': 110}], open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    ev(f"state.workoutSessions.push({{id:'m-late',type:'Yoga',start:new Date('{d}T13:40:00Z').toISOString(),end:new Date('{d}T14:30:00Z').toISOString()}}); saveState()")
    ev("mhWoRender()"); page.wait_for_timeout(1500)
    check('late device upload that only partly overlaps a typed entry is flagged', ev("document.getElementById('woList').innerText").count('Overlaps your') >= 1, ev("document.getElementById('woList').innerText")[:400])
    if errs: check('no page errors', False, str(errs))
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
