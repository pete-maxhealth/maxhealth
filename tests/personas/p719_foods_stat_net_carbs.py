"""Persona 719 (Pete, 14 Dec 2026, polyols): the Statistics ranking of foods by carbs follows the carb counting method. Net: a food's carbs minus its polyols (never below zero) so a mostly-polyol sweet drops down the list;
Total: label carbs, unchanged. Also averages (agg avg), a food without polyols, and the rendered Statistics tile text in both modes. Demo persona alex. NOT covered: real logged polyol data from a phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(()=>{const d=state.history[1]; d.log=(d.log||[]).concat([
      {name:'ZZ Sugar free sweets', kcal:100, protein:0, carbs:60, polyols:50, fat:0},
      {name:'ZZ Sugar free sweets', kcal:100, protein:0, carbs:60, polyols:50, fat:0},
      {name:'ZZ Plain rice cake', kcal:100, protein:2, carbs:40, fat:0},
      {name:'ZZ All polyol gum', kcal:10, protein:0, carbs:10, polyols:15, fat:0}])})()""")
    def rank(method, agg='sum'):
        ev(f"localStorage.setItem('mh_carb_method','{method}')")
        return ev("(()=>{const r=mhStatRun({subject:'foods',measure:'carbs',agg:%s,period:0,order:'high',top:0,output:'list'}); const o={}; r.rows.filter(x=>/^ZZ/.test(x.label)).forEach(x=>o[x.label]=Math.round(x.value*10)/10); return o})()" % json.dumps(agg))
    n = rank('net'); g = rank('gross')
    chk(n.get('ZZ Sugar free sweets') == 20 and n.get('ZZ Plain rice cake') == 40 and n.get('ZZ All polyol gum') == 0, f'1: net sum should be sweets 20, rice cake 40, gum 0 (never negative), got {n}')
    chk(g.get('ZZ Sugar free sweets') == 120 and g.get('ZZ Plain rice cake') == 40 and g.get('ZZ All polyol gum') == 10, f'2: total sum should be 120, 40, 10, got {g}')
    na = rank('net', 'avg'); chk(na.get('ZZ Sugar free sweets') == 10, f'3: net average per portion should be 10, got {na}')
    order = ev("(()=>{localStorage.setItem('mh_carb_method','net'); return mhStatRun({subject:'foods',measure:'carbs',agg:'sum',period:0,order:'high',top:0,output:'list'}).rows.map(x=>x.label).filter(x=>/^ZZ/.test(x))})()")
    chk(order and order[0] == 'ZZ Plain rice cake', f'4: in Net mode the rice cake should rank above the sweets, got {order}')
    txt = ev("mhStatText({subject:'foods',measure:'carbs',agg:'sum',period:0,order:'high',top:0,output:'list'})")
    chk('ZZ Sugar free sweets' in txt and '20' in txt, '5: the statistic text (what Explain sends) does not show the net figure')
    ev("localStorage.setItem('mh_carb_method','gross')"); chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
