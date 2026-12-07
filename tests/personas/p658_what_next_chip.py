"""Persona 658 (v3.10.1658): one 'What next?' chip replaces Meal idea / Balance macros / Snacks. It says the day's gap once, offers the three ways (I choose, You choose, My snacks) with a line each, each reaches its own unchanged flow, buttons lock after one tap, and the Log chip row no longer overflows at 360px."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; page = b.new_context(viewport={'width': 360, 'height': 640}, service_workers='block').new_page(); ev = page.evaluate
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev("state.onboarded=true; saveState()"); ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("switchTab&&switchTab('log')"); page.wait_for_timeout(400)
    chips = ev("[...document.querySelectorAll('#quickBtnsLog .quick-btn')].map(c=>c.innerText)")
    if chips[0] != 'What next?' or any(c in chips for c in ('Meal idea', 'Balance macros', 'Snacks', 'Keto check', 'Target check', 'Summary')): f.add('BUG', f'1: chips {chips}')
    if ev("(()=>{const r=document.getElementById('quickBtnsLog');return r.scrollWidth>r.clientWidth+1})()"): f.add('BUG', '2: chip row still overflows at 360px')
    ev("state.todayLog=[]; window._calls=[]; ['startNextMealFlow','startBalanceMacrosFlow','startTreatFlow'].forEach(n=>{const o=window[n]; window[n]=function(){window._calls.push(n)}})")
    ev("startWhatNextFlow()"); page.wait_for_timeout(300)
    t = ev("document.getElementById('chatScroll').textContent")
    for w in ('left today', 'I choose', 'You choose', 'My snacks', 'Pick the categories', 'fits what is left', 'close a gap'):
        if w not in t: f.add('BUG', f'3: missing {w!r}')
    if t.count('left today') != 1: f.add('BUG', '4: gap should be said once')
    for i, name in enumerate(('startNextMealFlow', 'startBalanceMacrosFlow', 'startTreatFlow')):
        ev("startWhatNextFlow()"); page.wait_for_timeout(200); ev("window._calls=[]")
        ev(f"[...document.querySelectorAll('#chatScroll .chat-bubble')].pop().querySelectorAll('button')[{i}].click()")
        if ev("window._calls") != [name]: f.add('BUG', f'5: option {i} did not reach {name}: {ev("window._calls")}')
        if not ev("[...document.querySelectorAll('#chatScroll .chat-bubble')].pop().querySelectorAll('button')[0].disabled"): f.add('BUG', f'6: buttons stay live after a tap ({i})')
    ev("state.todayLog=[]; logFoods([{name:'Big',amount:'1',kcal:99999,protein:0,carbs:0,fat:0,fibre:0}],'Big'); startWhatNextFlow()"); page.wait_for_timeout(300)
    if 'Today is full' not in ev("document.getElementById('chatScroll').textContent"): f.add('BUG', '7: full day')
    if errs: f.add('BUG', f'errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
