"""Persona 802 (v3.10.1918): editing a logged drink moves today's water with it; deleting and unrelated saves behave as before."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove(); switchTab('today')")
    def make(items, water):
        ev("(([it,w])=>{state.todayLog=[{id:1,description:it.map(x=>x.name).join(', '),time:'09:00',kcal:0,protein:0,fat:0,carbs:0,items:it,waterMl:w}];state.waterToday=w;saveState();updateDashboard()})", [items, water])
    def save(amounts):
        ev("editLogEntry(1)"); pg.wait_for_timeout(300)
        for i, a in enumerate(amounts): pg.fill(f'#log-edit-amt-1-{i}', a)
        ev("saveLogEditItems(1)"); pg.wait_for_timeout(300)
        return ev("[state.waterToday, state.todayLog[0].waterMl||0]")
    water = {'name': 'Water', 'amount': '500ml', 'kcal': 0, 'protein': 0, 'fat': 0, 'carbs': 0}
    def one(pct=None):
        ev("editLogEntry(1)"); pg.wait_for_timeout(300)
        if pct: pg.fill('#edit-pct-1', pct)
        ev("saveLogEdit(1)"); pg.wait_for_timeout(300)
        return ev("[state.waterToday, state.todayLog[0].waterMl||0, state.todayLog[0].amount||state.todayLog[0].items[0].amount]")
    def single():
        make([water], 500); ev("state.todayLog[0].amount='500ml';saveState();updateDashboard()")
    single(); r = one('50'); check('one drink at 50% halves its water', r == [250, 250, '250ml'], r)
    r = one('200'); check('then 200% doubles it, still in ml', r == [500, 500, '500ml'], r)
    r = one(); check('saving with no change leaves water alone', r == [500, 500, '500ml'], r)
    ev("state.waterToday=750"); r = one('50'); check('water added by hand is kept', r[:2] == [500, 250], r)
    ev("_doDeleteLogEntry(1)"); check('delete still takes the water away', ev("state.waterToday") == 250, ev("state.waterToday"))
    two = [water, {'name': 'Tea', 'amount': '250ml', 'kcal': 0, 'protein': 0, 'fat': 0, 'carbs': 0}]
    make(two, 750); r = save(['250ml', '250ml']); check('per-ingredient edit moves water', r == [500, 500], r)
    pg.reload(); pg.wait_for_timeout(1500); check('kept after reload', ev("[state.waterToday, state.todayLog[0].waterMl]") == [500, 500], ev("state.waterToday"))
    ev("document.getElementById('onboardingOverlay')?.remove(); switchTab('today')")
    make([water, {'name': 'Toast', 'amount': '40g', 'kcal': 100, 'protein': 3, 'fat': 1, 'carbs': 18}], 500)
    ev("editLogEntry(1); removeLogEditItem(1,0); saveLogEditItems(1)"); pg.wait_for_timeout(300)
    check('removing the drink from a meal removes its water', ev("state.waterToday") == 0 and not ev("state.todayLog[0].waterMl"), ev("state.waterToday"))
    check('no JS errors', not errs, errs[:2]); br.close()
print('\nALL PASS' if not bad else '\nFAILED: ' + ', '.join(bad)); sys.exit(1 if bad else 0)
