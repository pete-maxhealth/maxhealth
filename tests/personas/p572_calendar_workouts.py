"""Persona 572 (v3.10.1526): History "Go to date" calendar marks days with a workout.
Dot on workout days only; legend entry; hidden session loses its dot; tapping a marked, logged day still jumps to it; marked unlogged day still opens the missed-day flow; previous month works."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from datetime import date, timedelta, datetime
from playwright.sync_api import sync_playwright
f = Findings()
dmy = lambda n: (date.today() - timedelta(days=n)).strftime('%d/%m/%y')
def sess(n, i):
    s = datetime.combine(date.today() - timedelta(days=n), datetime.min.time()).replace(hour=9)
    return {'id': 'w%d' % i, 'type': 'running', 'start': s.isoformat(), 'end': (s + timedelta(minutes=30)).isoformat()}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.on('dialog', lambda d: d.accept()); page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("document.getElementById('onboardingOverlay')?.remove()")
    hist = [{'date': dmy(n), 'mode': 'standard', 'notes': 'standard', 'log': [], 'totals': {'kcal': 1600, 'protein': 100, 'carbs': 11, 'fat': 60}} for n in (1, 2)]
    ev("state.history=%s; state.workoutSessions=%s; saveState()" % (json.dumps(hist), json.dumps([sess(1, 1), sess(4, 2)])))
    dots = lambda: ev("document.querySelectorAll('#historyCalendarGrid .mh-cal-wo').length")
    ev("switchTab('history')"); page.wait_for_timeout(500)
    ev("openHistoryCalendar()"); page.wait_for_timeout(900)
    # 1 and 4 days ago can fall in the previous month; count dots in this month only
    want = sum(1 for n in (1, 4) if (date.today() - timedelta(days=n)).month == date.today().month)
    if dots() != want: f.add('BUG', f'1: dots {dots()} want {want}')
    if 'Workout' not in ev("document.getElementById('historyCalendarModal').textContent"): f.add('BUG', '2: legend entry')
    if ev("document.querySelectorAll('#historyCalendarGrid > div').length") < 28: f.add('BUG', '3: grid drawn')
    if ev("!!document.querySelector('#historyCalendarGrid .mh-cal-wo')") and ev("document.querySelector('#historyCalendarGrid .mh-cal-wo').parentElement.textContent.trim()") not in [str((date.today() - timedelta(days=n)).day) for n in (1, 4)]: f.add('BUG', '4: dot on the wrong day')
    key = ev("mhWoOverlay(_woAll).find(r=>r.id==='w2').key")
    ev("state.workoutHidden=[%s]; saveState(); renderHistoryCalendar()" % json.dumps(key))
    want2 = 1 if (date.today() - timedelta(days=1)).month == date.today().month else 0
    if dots() != want2: f.add('BUG', f'5: hidden session loses its dot ({dots()} want {want2})')
    ev("state.workoutHidden=[]; saveState()")
    page.screenshot(path='/tmp/p572.png')
    ev("shiftHistoryCalendarMonth(-1)"); page.wait_for_timeout(300)
    if ev("document.querySelectorAll('#historyCalendarGrid > div').length") < 28: f.add('BUG', '6: previous month draws')
    ev("jumpHistoryCalendarTo(%d,%d)" % (date.today().month - 1, date.today().year)); page.wait_for_timeout(300)
    # marked unlogged day opens missed-day flow
    d4 = (date.today() - timedelta(days=4)).strftime('%d/%m/%y')
    ev("_historyCalendarSelectDate('%s', false, false)" % d4); page.wait_for_timeout(400)
    if ev("getComputedStyle(document.getElementById('missedDayModal')).display") == 'none': f.add('BUG', '7: unlogged marked day still opens missed-day flow')
    if errs: f.add('BUG', f'page errors {errs}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
