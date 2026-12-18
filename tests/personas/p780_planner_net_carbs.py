"""p780 (18 Dec 2026): the Plan my week breakfast stacks count carbs the way the carb method says (Net takes polyols off), like the meals and the day total."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width':390,'height':700}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=sam'); pg.wait_for_timeout(3000)
    Q = "()=>{const F=[{name:'Egg',kcal:200,protein:15,carbs:2,fat:10,_kind:'protein'},{name:'Sweet oats',kcal:200,protein:5,carbs:30,polyols:28,fat:3,_kind:'base'}];return mhWeekBreakfastStacks(F,400,40).length}"
    ev("localStorage.setItem('mh_carb_method','gross');0")
    g = ev(Q)
    ev("localStorage.setItem('mh_carb_method','net');0")
    n = ev(Q)
    if g != 0: f.add('BUG', f'Total mode: stack of 32 g carbs against a 20 g half-ceiling should be refused, got {g}')
    if n < 1: f.add('BUG', f'Net mode: the same stack counts 4 g and should be allowed, got {n}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
