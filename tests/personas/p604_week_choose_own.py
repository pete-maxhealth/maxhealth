"""Persona 604 (v3.10.1564): Plan my week lets you choose your own meal for any slot (✎ My own) from everything with recorded calories/protein/carbs, whether or not it fits; day totals follow; it goes into the plan like a suggestion; Another idea still works after. Demo persona."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1500); ev = page.evaluate
    ev("startDemoMode('doris')"); page.wait_for_timeout(2500)
    ev("mhPlanSave([])"); ev("mhWeekStart()"); page.wait_for_timeout(600)
    check('the week opens', ev("!!document.getElementById('mhWeekModal')") and ev("window._mhWeek.days.length") >= 5)
    n = ev("document.querySelectorAll('#mhWeekModal button[onclick^=\"mhWeekOwnOpen\"]').length")
    check('every slot has a My own button', n >= 5, n)
    di = ev("window._mhWeek.days.findIndex(d=>!d.skipped && d.picks.some(p=>!p.none))"); pi = ev("(d=>d.picks.findIndex(p=>!p.none))(window._mhWeek.days[%d])" % di)
    ev(f"mhWeekOwnOpen({di},{pi})"); page.wait_for_timeout(300)
    allN = ev("window._mhWeekOwn.list.length")
    check('the chooser lists your meals, recipes and foods with figures', allN >= 5 and ev("document.querySelectorAll('#mhWeekOwnList [data-own]').length") >= 5, allN)
    check('it lists more than the suggestions would (not limited by fit)', allN >= ev("window._mhWeek.cands"))
    name = ev("window._mhWeekOwn.list[0].name")
    ev("mhWeekOwnFilter(%s)" % __import__('json').dumps(name[:4].lower())); check('search narrows it', 0 < ev("document.querySelectorAll('#mhWeekOwnList [data-own]').length") <= allN)
    ev("mhWeekOwnFilter('zzzzqq')"); check('no match says so', 'Nothing matches' in ev("document.getElementById('mhWeekOwnList').innerText"))
    ev("mhWeekOwnFilter('')"); before = ev(f"window._mhWeek.days[{di}].kcal")
    pick = ev("window._mhWeekOwn.list[0]"); ev("mhWeekOwnPick(0)"); page.wait_for_timeout(300)
    p = ev(f"window._mhWeek.days[{di}].picks[{pi}]")
    check('the slot now holds your meal, flagged as your choice', p['name'] == pick['name'] and p['own'] and p['why'] == 'your choice' and p['kcal'] == pick['kcal'], p['name'])
    check('the time slot is kept', bool(p['time']) and p['k'] in ('b','l','d','s'))
    d = ev(f"window._mhWeek.days[{di}]"); check('the day totals follow', abs(d['kcal'] - sum(q['kcal'] for q in d['picks'] if not q.get('none'))) < 1)
    check('the week screen shows it and the chooser is gone', pick['name'] in ev("document.getElementById('mhWeekModal').innerText") and not ev("!!document.getElementById('mhWeekOwn')"))
    t0 = ev(f"window._mhWeek.days[{di}].picks[{pi}].time"); ev(f"mhWeekReroll({di},{pi})"); page.wait_for_timeout(200)
    q = ev(f"window._mhWeek.days[{di}].picks[{pi}]")
    check('Another idea still works afterwards (suggestion replaces your pick, same slot)', not q.get('own') and q['time'] == t0 and q['name'] != pick['name'], q['name'])
    ev(f"mhWeekOwnOpen({di},{pi}); mhWeekOwnPick(0)"); page.wait_for_timeout(200)
    ev("mhWeekAdd()"); page.wait_for_timeout(400)
    check('it goes into the plan like any suggestion', ev("mhPlanLoad().some(x=>x.text===%s && x.auto==='week')" % __import__('json').dumps(pick['name'])))
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
