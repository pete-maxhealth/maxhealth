"""Persona 619: Weight Phase History never gets two lines for one day (Pete, 4 Dec 2026). The Goal buttons say "lose" but the history reader expects "loss",
and the auto-switch used to add a second line after setGoal() had already added one. Now: one spelling ("loss") is written, "lose" is read as "loss",
two lines for the same date count once (last wins), and the auto-switch leaves exactly one new line. Demo persona, invented data."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    page = pw.chromium.launch().new_context(viewport={'width': 390, 'height': 900}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: f.add('JS-exception', str(e)[:300])); page.on('dialog', lambda d: d.dismiss())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    # 1: an old history with the two spellings for one date reads as ONE loss phase, and the phase on the next day is loss
    ev("savePhaseHistoryRaw('2026-08-13 maintain\\n2026-10-04 lose\\n2026-10-04 loss\\n2026-10-06 maintain')")
    r = ev("({n:getPhaseHistory().length, g:getPhaseHistory().map(p=>p.goal).join(','), mid:getPhaseForDate('2026-10-05')})")
    if r['n'] != 3 or r['g'] != 'maintain,loss,maintain' or r['mid'] != 'loss': f.add('BUG', f'1: duplicate or "lose" read wrongly: {r}')
    # 2: the Goal button writes "loss" once, and pressing it again adds nothing
    ev("savePhaseHistoryRaw('2026-08-13 maintain'); localStorage.setItem('mh_goal','maintain'); setGoal('lose')"); page.wait_for_timeout(300)
    t1 = ev("getPhaseHistoryRaw().trim().split('\\n')")
    if len(t1) != 2 or not t1[1].endswith(' loss'): f.add('BUG', f'2: setGoal("lose") wrote {t1}')
    ev("setGoal('lose')"); page.wait_for_timeout(300)
    t2 = ev("getPhaseHistoryRaw().trim().split('\\n')")
    if len(t2) != 2: f.add('BUG', f'3: pressing Lose again added a line: {t2}')
    # 3: the Settings box shows the same text
    ev("switchTabById('settings')"); page.wait_for_timeout(600)
    box = ev("(document.getElementById('settingsPhaseHistory')||{}).value")
    if box is None or box.strip() != '\n'.join(t2): f.add('BUG', f'4: Settings box differs from the stored history: {box!r}')
    # 4: gain then maintain still add one line each, none doubled
    ev("setGoal('gain'); setGoal('maintain')"); page.wait_for_timeout(300)
    t3 = ev("getPhaseHistoryRaw().trim().split('\\n')")
    # same-day lines: the reader collapses them to the last one
    ph = ev("getPhaseHistory().map(p=>p.date+' '+p.goal)")
    if ph[-1].split(' ')[1] != 'maintain' or len(set(p.split(' ')[0] for p in ph)) != len(ph): f.add('BUG', f'5: same-day lines not collapsed: {ph}')
print('findings', len(f))
for x in f: print(x)
sys.exit(1 if f else 0)
