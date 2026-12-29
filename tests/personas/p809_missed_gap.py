"""Persona 809 (v3.10.1920): Missed day can fill a whole gap; logged days are left alone, Undo and reload behave."""
import sys, re, os; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
SETUP = """(()=>{const k=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
state.onboarded=true;state.history=[];
for(let n=12;n<=30;n++)state.history.push({date:k(n),log:[{id:n,description:'meal',kcal:1800,protein:120,carbs:20,fat:130}],totals:{kcal:1800,protein:120,carbs:20,fat:130},mode:'standard'});
state.history.unshift({date:k(8),log:[{id:999,description:'real',kcal:900,protein:50,carbs:10,fat:60}],totals:{kcal:900,protein:50,carbs:10,fat:60},mode:'standard'});
state.history.unshift({date:k(6),log:[],totals:{kcal:0,protein:0,carbs:0,fat:0},weight:80,mode:'standard'});
state.history.unshift({date:k(5),log:[{id:998,description:'Black coffee',kcal:0,protein:0,carbs:0,fat:0}],totals:{kcal:0,protein:0,carbs:0,fat:0},mode:'standard'});
saveState();document.getElementById('onboardingOverlay')?.remove();switchTab('log');switchSubTab('log','hist');return [k(11),k(2),k(8),k(6)]})()"""
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); errs = []
    for scheme in ('light', 'dark'):
        pg = br.new_context(viewport={'width': 360, 'height': 740}, service_workers='block', color_scheme=scheme).new_page()
        pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
        pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
        ev(f"applyTheme('{scheme}')")
        a, z, real, weighed = ev(SETUP); n0 = ev("state.history.length")
        iso = lambda d: '20' + d[6:] + '-' + d[3:5] + '-' + d[:2]
        ev("openMissedDayModal()"); pg.fill('#missedDayDatePick', iso(a)); pg.fill('#missedDayToPick', iso(z)); pg.wait_for_timeout(300)
        box = pg.inner_text('#missedEstResult')
        check(f'{scheme}: says 9 days to fill, 1 left alone', 'fill: 9.' in box and 'left as they are: 1.' in box, box)
        check(f'{scheme}: button counts them', pg.inner_text('#missedSaveBtn') == 'Save 9 days', pg.inner_text('#missedSaveBtn'))
        check(f'{scheme}: single-day boxes hidden', not pg.is_visible('#missedEstKcal'))
        pg.screenshot(path=f'/tmp/gap_{scheme}.png')
        ev("setMissedMode('manual')"); check(f'{scheme}: typed mode has no range and normal button', not pg.is_visible('#missedDayToPick') and pg.inner_text('#missedSaveBtn') == 'Save to History')
        ev("setMissedMode('est')"); pg.click('#missedSaveBtn'); pg.wait_for_timeout(300)
        check(f'{scheme}: no day type, not saved, warning shown', ev("state.history.filter(h=>h.estimated).length") == 0 and pg.is_visible('#missedTypeWarn'))
        pg.click('#missedType-holiday'); check(f'{scheme}: warning goes when picked', not pg.is_visible('#missedTypeWarn')); pg.click('#missedSaveBtn'); pg.wait_for_timeout(500)
        check(f'{scheme}: days saved as holiday', ev("state.history.filter(h=>h.estimated&&h.mode==='holiday'&&/^holiday/.test(h.notes)).length") == 9)
        est = ev("state.history.filter(h=>h.estimated).length")
        check(f'{scheme}: 9 estimated days saved', est == 9, est)
        check(f'{scheme}: lands on History with the days lit up', ev("[...document.querySelectorAll('.hist-day')].filter(e=>e.style.outline).length") == 9 and pg.is_visible('.hist-filter-btn.active'))
        ev("openMissedDayModal()"); pg.fill('#missedDayDatePick', iso(a)); pg.fill('#missedDayToPick', iso(z)); pg.wait_for_timeout(200)
        check(f'{scheme}: nothing left so Save is off', pg.inner_text('#missedSaveBtn') == 'Nothing to save' and pg.is_disabled('#missedSaveBtn'))
        ev("closeMissedDayModal()")
        ev(f"openMissedDayModal('{real}')"); check(f'{scheme}: a day with food keeps its own type ready', pg.get_attribute('#missedType-standard','aria-pressed') == 'true'); ev("closeMissedDayModal()")
        ev("openPasteMealModal()"); check(f'{scheme}: paste a meal uses a date picker set to today', pg.get_attribute('#pasteMealDatePick','type')=='date' and pg.input_value('#pasteMealDatePick')==ev("new Date().toLocaleDateString('en-CA')"))
        pg.fill('#pasteMealDatePick','2026-12-01'); check(f'{scheme}: picked date is used', ev("document.getElementById('pasteMealDate').value")=='01/12/26'); ev("closePasteMealModal()")
        check(f'{scheme}: logged day untouched', ev(f"state.history.find(h=>h.date==='{real}').totals.kcal") == 900)
        check(f'{scheme}: weight kept on filled day', ev(f"state.history.find(h=>h.date==='{weighed}').weight") == 80)
        check(f'{scheme}: a day with only a 0 kcal drink is filled and keeps the drink', ev("state.history.some(h=>h.estimated&&h.log.some(e=>e.id===998)&&h.totals.kcal>0)"))
        pg.get_by_text('Undo', exact=True).last.click(); pg.wait_for_timeout(400)
        check(f'{scheme}: undo puts it all back', ev("[state.history.length, state.history.filter(h=>h.estimated).length]") == [n0, 0], ev("state.history.length"))
        ev("openMissedDayModal()"); check(f'{scheme}: reopens with no range', pg.input_value('#missedDayToPick') == '' and pg.is_visible('#missedEstKcal'))
        pg.fill('#missedDayDatePick', iso(z)); pg.fill('#missedDayToPick', iso(a)); pg.wait_for_timeout(200)
        check(f'{scheme}: backwards range explained', 'before the first' in pg.inner_text('#missedEstResult'))
        pg.fill('#missedDayDatePick', iso(a)); pg.fill('#missedDayToPick', iso(z)); pg.wait_for_timeout(200); pg.click('#missedType-standard'); pg.click('#missedSaveBtn'); pg.wait_for_timeout(500)
        pg.reload(); pg.wait_for_timeout(1500); check(f'{scheme}: kept after reload', ev("state.history.filter(h=>h.estimated).length") == 9)
        pg.context.close()
    check('no JS errors', not errs, errs[:2]); br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
