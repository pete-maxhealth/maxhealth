"""Persona 806 (Pete Spence, 28 Dec 2026): Max gave wrong days for "last week". The app now computes the calendar, daily figures, totals and averages and puts them in what Max and Ask AI are sent.
Seeds known history around today, stubs fetch, reads the prompt. NOT covered: what the real AI does with it, a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
SEED = """(()=>{
  const now=new Date(), today=new Date(now.getFullYear(),now.getMonth(),now.getDate(),12), mon=new Date(today); mon.setDate(mon.getDate()-((today.getDay()+6)%7));
  const ds=d=>String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2);
  const at=n=>{const d=new Date(mon); d.setDate(d.getDate()+n); return ds(d);};
  state.history=[]; state.todayLog=[];
  // last week: carbs 10,20,30,40,50,60 Mon-Sat, Sunday missed; the week before: 99
  for(let i=0;i<6;i++) state.history.push({date:at(i-7), totals:{kcal:2000,protein:100+i,carbs:10*(i+1)}, mode:'standard'});
  state.history.push({date:at(-8), totals:{kcal:2000,protein:90,carbs:99}, mode:'standard'});
  localStorage.setItem('mh_carb_method','gross');
  return {mon:at(-7), sun:at(-1), sat:at(-2), before:at(-8)};
})()"""
full = lambda s: s[:6] + '20' + s[6:]
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    d = ev(SEED)
    blk = ev("mhAiDataBlock(_historyIncludingToday()).schema")
    last = blk.split('LAST WEEK')[1].split('Carb counting')[0] if 'LAST WEEK' in blk else ''
    chk('TODAY IS ' in blk, '1: today not stated')
    chk(d['mon'][:6] in last and d['sun'][:6] in last, f'2: last week range wrong {last[:120]}')
    chk(d['before'][:6] not in last, '3: a day from the week before is in last week')
    chk('Sunday ' + d['sun'][:6] in last and last.count('not logged') == 1, f'4: missed Sunday not shown as not logged {last}')
    chk('Completed logged days: 6. Totals: 210g carbs' in last and 'Daily averages: 35g carbs' in last, f'5: sums wrong {last}')
    ev("(()=>{window._reqs=[]; window.callHealthAI=async (p)=>{window._reqs.push(p); return {ok:true,text:'ok'}}; return 1;})()")
    ev("localStorage.setItem('mh_premium_preview','1'); localStorage.setItem('mh_max_speak','0'); window._mhMaxThread=[]; mhMaxOpen()")
    ev("mhMaxConverse('how many carbs did I have last week')"); pg.wait_for_timeout(800)
    r = ev("window._reqs"); chk(r and 'LAST WEEK (Monday ' in r[0] and 'Totals: 210g carbs' in r[0], '6: Max is not sent the week figures')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'7: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
