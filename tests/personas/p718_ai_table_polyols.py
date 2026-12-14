"""Persona 718 (Pete, 14 Dec 2026: "has it accounted for polyols?"): the table every AI prompt reads (Ask AI, Max, Coach) follows the carb counting method, carries polyols_g, and says which method is in use.
Net: carbs_g = total minus polyols (what the app counts), polyols_g shown, note says NET. Total: carbs_g = label total, polyols_g shown, note says TOTAL. A day with no polyols recorded keeps its total and an empty polyols_g.
A day with no carbs stays empty. Same in the Coach prompt. AI stubbed. NOT covered: what a real AI makes of it."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{const h=state.history; h[1].totals.carbs=50; h[1].totals.polyols=20; h[2].totals.carbs=40; delete h[2].totals.polyols; h[3].totals.carbs=null; h[3].totals.polyols=5;})()")
    def rows(method):
        ev(f"localStorage.setItem('mh_carb_method','{method}')")
        return ev("(()=>{const h=state.history; const b=mhAiDataBlock(h); const lines=b.dataRows.split('\\n'); const idx=r=>lines.findIndex(l=>l.startsWith(r.date+','));"
                  "const col=(r)=>{const l=lines[idx(r)]; return l?l.split(',').slice(3,5):null}; return {schema:b.schema, d1:col(h[1]), d2:col(h[2]), d3:col(h[3])}})()")
    n = rows('net'); g = rows('gross')
    chk('NET' in n['schema'] and 'polyols_g' in n['schema'] and 'carbs_g,polyols_g,fat_g' in n['schema'], f'1: net schema {n["schema"][:160]!r}')
    chk(n['d1'] == ['30', '20'], f'2: net day with polyols should be 30 and 20, got {n["d1"]}')
    chk(n['d2'] == ['40', ''], f'3: net day without polyols should keep 40 and empty, got {n["d2"]}')
    chk('TOTAL' in g['schema'] and g['d1'] == ['50', '20'], f'4: total method day should be 50 and 20, got {g["d1"]} / {g["schema"][:60]!r}')
    chk(g['d3'] is None or g['d3'][0] == '', f'5: a day without carbs should stay empty, got {g["d3"]}')
    # Coach prompt
    ev("localStorage.setItem('mh_carb_method','net')")
    cp = ev("(()=>{const h=state.history; const p=mhCoachBuildPrompt(h.slice(0,7), h); return typeof p==='string'?p:(p.prompt||JSON.stringify(p))})()")
    chk('Carb counting: NET' in cp and 'carbs_g,polyols_g,fat_g' in cp, '6: the Coach prompt does not carry the method and polyols column')
    # Max conversation prompt
    ev("(()=>{window._p=[]; window.callHealthAI=async (p)=>{window._p.push(p); return {ok:true,text:'ok'}}; window._mhMaxThread=[]})()")
    ev("localStorage.setItem('mh_premium_preview','1')"); ev("mhMaxOpen(); mhMaxConverse('how are my carbs?')"); pg.wait_for_timeout(700)
    chk('Carb counting: NET' in ev("window._p[0]||''"), '7: the Max conversation prompt lacks the carb counting note')
    ev("localStorage.setItem('mh_premium_preview','0'); localStorage.setItem('mh_carb_method','gross'); mhMaxClose()")
    chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
