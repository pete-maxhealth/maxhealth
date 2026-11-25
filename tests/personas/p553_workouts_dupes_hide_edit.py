"""Persona 553 (workouts step 3b): adding a session that is already on file warns loudly (typed twice, or a device already has it);
a device session can be hidden (Undo, Restore) and its numbers corrected (Undo, Restore original) without touching the original; all survive a reload."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
from datetime import date, timedelta
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
d = (date.today() - timedelta(days=1)).isoformat(); d2 = (date.today() - timedelta(days=2)).isoformat()
RAW = [{'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': f'{d}T09:50:00Z', 'end': f'{d}T11:03:00Z', 'distance_m': 6411, 'hr_avg': 114},
       {'id': 'hc-2', 'source': 'zepp', 'type': 'running', 'start': f'{d2}T07:00:00Z', 'end': f'{d2}T07:40:00Z', 'distance_m': 5000, 'hr_avg': 150}]
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    def go():
        ev("switchTabById('move')"); page.wait_for_timeout(1500)
    go()
    txt = lambda: ev("document.getElementById('woList').innerText")
    nrows = lambda: ev("document.querySelectorAll('#woList .mh-wo-row').length")
    check('two device sessions show', nrows() == 2, txt())
    # --- device already has it: add overlapping walk
    def add(date_, st, en, kind='Walking'):
        ev("mhWoEdit()"); page.wait_for_timeout(300)
        page.select_option('#woType', kind); page.fill('#woDate', date_); page.fill('#woStart', st); page.fill('#woEnd', en)
        page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(500)
    # device times are UTC; use local time of the device row to build an overlapping window
    loc = ev(f"[new Date('{d}T09:50:00Z').toTimeString().slice(0,5), new Date('{d}T11:03:00Z').toTimeString().slice(0,5), (()=>{{const x=new Date('{d}T09:50:00Z');return x.getFullYear()+'-'+String(x.getMonth()+1).padStart(2,'0')+'-'+String(x.getDate()).padStart(2,'0')}})()]")
    add(loc[2], loc[0], loc[1])
    w = ev("document.getElementById('woDup') ? document.getElementById('woDup').innerText : ''")
    check('overlap with a device session warns and offers to merge', 'already has a session' in w and 'Save and merge' in w, w)
    check('nothing saved yet', ev("state.workoutSessions.length") == 0)
    page.locator('#woDup button', has_text='Change it').click(); page.wait_for_timeout(200)
    check('Change it clears the warning and keeps the form', ev("!document.getElementById('woDup') && !!document.getElementById('woDate')"))
    page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(400)
    page.locator('#woDup button', has_text='Save and merge').click(); page.wait_for_timeout(1000)
    check('merge: still ONE row for that walk (2 rows total)', nrows() == 2 and ev("state.workoutSessions.length") == 1, txt())
    # --- typed twice
    add(loc[2], loc[0], loc[1])
    w = ev("document.getElementById('woDup') ? document.getElementById('woDup').innerText : ''")
    check('typing the same session again warns that it is a second copy', 'already typed in' in w and 'Save anyway' in w, w)
    page.locator('#woDup button', has_text='Change it').click(); page.wait_for_timeout(200); ev("mhWoClose()")
    check('cancelling leaves exactly one typed session', ev("state.workoutSessions.length") == 1)
    # --- a different time does not warn
    add(loc[2], '04:00', '04:30')
    check('a clearly different time saves without a warning', ev("state.workoutSessions.length") == 2 and not ev("!!document.getElementById('woDup')"))
    # --- hide with Undo and Restore (device run on d2)
    run = ev("_woRows.findIndex(r=>/unning/.test(r.type))"); check('running row found', run > -1)
    ev(f"mhWoOpen({run})"); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Hide this session').click(); page.wait_for_timeout(900)
    check('hidden session is gone from the list', 'Running' not in txt())
    check('a Restore link says how many are hidden', '1 hidden' in txt())
    page.locator('.toast-undo').first.click(); page.wait_for_timeout(900)
    check('Undo brings it back', 'Running' in txt() and '1 hidden' not in txt())
    ev(f"mhWoOpen(_woRows.findIndex(r=>/unning/.test(r.type)))"); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Hide this session').click(); page.wait_for_timeout(900)
    page.reload(); page.wait_for_timeout(1500); go()
    check('hidden survives a reload', 'Running' not in txt() and '1 hidden' in txt())
    page.locator('#woList div', has_text='hidden · Restore').last.click(); page.wait_for_timeout(900)
    check('Restore shows it again', 'Running' in txt())
    # --- correct the numbers, Undo, Restore original
    ev("mhWoOpen(_woRows.findIndex(r=>/unning/.test(r.type)))"); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Correct the numbers').click(); page.wait_for_timeout(300)
    page.fill('#woeDist', '4.5'); page.locator('#woSheet button', has_text='Save').click(); page.wait_for_timeout(900)
    t = txt(); check('corrected distance shows, marked as corrected', '4.50 km' in t and 'Corrected by you' in t, t)
    check('original is untouched on the server copy', ev("_woAll.find(r=>/unning/.test(r.type)).distance_m") == 5000)
    page.locator('.toast-undo').first.click(); page.wait_for_timeout(900)
    check('Undo puts the original back', '5.00 km' in txt() and 'Corrected by you' not in txt())
    ev("mhWoOpen(_woRows.findIndex(r=>/unning/.test(r.type)))"); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Correct the numbers').click(); page.wait_for_timeout(300)
    page.fill('#woeHr', '140'); page.locator('#woSheet button', has_text='Save').click(); page.wait_for_timeout(900)
    page.reload(); page.wait_for_timeout(1500); go()
    check('correction survives a reload', '140 bpm' in txt())
    ev("mhWoOpen(_woRows.findIndex(r=>/unning/.test(r.type)))"); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Restore the original numbers').click(); page.wait_for_timeout(900)
    check('Restore original brings back 150 bpm', '150 bpm' in txt() and 'Corrected by you' not in txt())
    check('no JS errors', not errs, str(errs))
    br.close()
print('findings', len(bad)); sys.exit(1 if bad else 0)
