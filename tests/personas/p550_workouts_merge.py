"""Persona 550 (workouts step 2): the Workouts card on Move.
One walk seen by the Zepp file AND Health Connect (6,065 m vs 6,411 m) folds into ONE row; "Sources differ" is shown, a tap chooses
and remembers (survives reload, Undo puts it back); a typed-in session is added/edited/deleted with Undo; the card has show/hide/reorder like its neighbours."""
import sys, re, json, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
from datetime import date, timedelta
d = (date.today() - timedelta(days=1)).isoformat()
RAW = [
 {'id': 'hc-1', 'source': 'zepp', 'type': 'walking', 'start': f'{d}T09:50:00Z', 'end': f'{d}T11:03:00Z', 'distance_m': 6411, 'hr_avg': 114},
 {'id': f'zepp:{d}T09:50:10Z', 'source': 'zepp', 'type': 'walking', 'start': f'{d}T09:50:10Z', 'end': f'{d}T11:03:05Z', 'distance_m': 6065, 'hr_avg': 117, 'hr_max': 150},
]
with fresh_server() as root, sync_playwright() as pw:
    json.dump(RAW, open(os.path.join(root, 'data', 'exercise_sessions.json'), 'w'))
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 430, 'height': 900}, service_workers='block'); page = ctx.new_page()
    errs = []; page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d_: d_.dismiss())
    page.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); page.evaluate("state.onboarded=true; saveState()"); page.reload(); page.wait_for_timeout(1500)
    ev = page.evaluate
    ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('Workouts card exists with the same title bar controls', ev("document.querySelectorAll('#moveWorkoutsCard .activity-card-title .mh-cl > span').length>=3"))
    check('card has its own date range chips', ev("document.querySelectorAll('#moveRange-workouts .trends-filter-btn').length")==5)
    check('title says WORKOUTS', ev("document.querySelector('#moveWorkoutsCard .activity-card-title span').textContent.trim().replace('?','')")=='WORKOUTS')
    check('two copies of one walk fold into ONE row', ev("document.querySelectorAll('#woList .mh-wo-row').length")==1, ev("document.getElementById('woList').innerText"))
    t = ev("document.getElementById('woList').innerText")
    check('row says Sources differ for distance only', 'Sources differ' in t and 'distance' in t.lower() and 'heart' not in t.lower().split('sources differ')[1], t)
    check('row names the source and both routes (no "Zepp + Zepp")', 'Zepp (Health Connect + file)' in t and 'Zepp + Zepp' not in t, t)
    page.locator('#moveWorkoutsCard').scroll_into_view_if_needed(); page.screenshot(path='/tmp/wo_card_light.png')
    ev("document.documentElement.setAttribute('data-theme','dark')") if False else None
    # open, choose the file copy
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(400)
    sheet = ev("document.getElementById('woSheet').innerText")
    check('sheet lists both distances with their source', '6.41 km' in sheet and '6.07 km' in sheet and 'Health Connect' in sheet and 'file' in sheet, sheet)
    page.screenshot(path='/tmp/wo_sheet.png')
    first_chosen = ev("[...document.querySelectorAll('#woSheet button')].filter(b=>/✓/.test(b.innerText)).map(b=>b.innerText.replace(/\\s+/g,' '))")
    page.locator('#woSheet button', has_text='6.07 km').first.click(); page.wait_for_timeout(700)
    check('choosing the file copy shows 6.07 km as chosen', ev("[...document.querySelectorAll('#woSheet button')].some(b=>/6\\.07 km ✓/.test(b.innerText))"), first_chosen)
    check('choice stored in state', ev("Object.values(state.workoutChoices)[0].distance_m")=='zepp/file')
    ev("mhWoClose()"); page.wait_for_timeout(200)
    check('list now shows 6.07 km', '6.07 km' in ev("document.getElementById('woList').innerText"))
    # v3.10.1572 (Pete, 1 Dec): once a number is chosen the row stops warning about it; the sheet still lets you change your mind
    check('after choosing, the row no longer says Sources differ', 'Sources differ' not in ev("document.getElementById('woList').innerText"), ev("document.getElementById('woList').innerText"))
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(300)
    sh = ev("document.getElementById('woSheet').innerText")
    check('sheet says you chose, and still lists both to change', 'You have chosen' in sh and '6.41 km' in sh and 'Sources differ' not in sh, sh)
    ev("mhWoClose()"); page.wait_for_timeout(200)
    page.reload(); page.wait_for_timeout(1500); ev("switchTabById('move')"); page.wait_for_timeout(1500)
    check('choice survives a reload', '6.07 km' in ev("document.getElementById('woList').innerText"))
    # Undo
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(300); page.locator('#woSheet button', has_text='6.41 km').first.click(); page.wait_for_timeout(500)
    check('choose Health Connect copy', '6.41 km' in ev("document.getElementById('woList').innerText"))
    ev("document.querySelector('#toast button, .toast button, [onclick*=\"Undo\"]') && 0")
    btn = page.locator('.toast-undo').first; btn.click(); page.wait_for_timeout(700)
    check('Undo puts the earlier choice back (6.07 km)', '6.07 km' in ev("document.getElementById('woList').innerText"))
    ev("mhWoClose()")
    # add a typed-in session for the same walk
    page.locator('button', has_text='+ Add a session').click(); page.wait_for_timeout(300)
    page.fill('#woDate', d); page.fill('#woStart', '09:50'); page.fill('#woDur', '73'); page.fill('#woDist', '6.437'); page.fill('#woEffort', '5')
    check('minutes fill the end time', ev("document.getElementById('woEnd').value")=='11:03', ev("document.getElementById('woEnd').value"))
    page.screenshot(path='/tmp/wo_add.png')
    page.locator('#woSheet button', has_text='Save').first.click(); page.wait_for_timeout(500)
    page.locator('#woDup button', has_text='Save and merge').click(); page.wait_for_timeout(1200)
    rows = ev("document.querySelectorAll('#woList .mh-wo-row').length"); t = ev("document.getElementById('woList').innerText")
    check('typed-in walk joins the device copies in ONE row (no duplicate)', rows == 1, f'{rows} rows: {t}')
    check('manual wins and says so', 'Typed in' in t and '6.44 km' in t, t)
    # edit then delete with Undo
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Edit this session').click(); page.wait_for_timeout(300)
    page.fill('#woDist', '6.0'); page.locator('#woSheet button', has_text='Save').click(); page.wait_for_timeout(1000)
    check('edit changes the typed distance', '6.00 km' in ev("document.getElementById('woList').innerText"))
    page.locator('.mh-wo-row').first.click(); page.wait_for_timeout(300); page.locator('#woSheet button', has_text='Edit this session').click(); page.wait_for_timeout(300)
    page.locator('#woSheet button', has_text='Delete this session').click(); page.wait_for_timeout(1000)
    check('delete removes the typed row; device walk remains', ev("document.querySelectorAll('#woList .mh-wo-row').length")==1 and 'Typed in' not in ev("document.getElementById('woList').innerText"))
    page.locator('.toast-undo').first.click(); page.wait_for_timeout(900)
    check('Undo brings the typed session back', 'Typed in' in ev("document.getElementById('woList').innerText"))
    # show/hide + reorder like neighbours
    ev("toggleMoveSectionHidden('workouts')"); page.wait_for_timeout(300)
    check('hide works and the restore strip names it', ev("getComputedStyle(document.getElementById('moveWorkoutsCard')).display")=='none' and 'orkouts' in ev("document.getElementById('moveRestoreStrip').innerText"), ev("document.getElementById('moveRestoreStrip').innerText"))
    ev("toggleMoveSectionHidden('workouts')"); page.wait_for_timeout(300)
    ev("moveMoveSection('workouts','up')"); page.wait_for_timeout(300)
    order = ev("getMoveOrder()"); check('reorder moves it up', order.index('workouts') < order.index('exercise'), str(order))
    check('no JS errors', not errs, str(errs))
    br.close()
print('findings', len(bad)); sys.exit(1 if bad else 0)
