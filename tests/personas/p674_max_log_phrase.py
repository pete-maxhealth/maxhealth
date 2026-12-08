"""Persona 674 (v3.10.1680): Max slice 2 part: "log <part of a food name>" finds foods in the person's OWN library and opens the amount screen (the confirm step); nothing is logged until confirmed; several matches give a pick list; no match says so and invents nothing; screen words are not mistaken for foods.
NOT covered: spoken date ranges, the phone microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(function(){const l=loadLibrary(); l.push({name:'Zzqx Toast',kcal:80,protein:3,carbs:14,fat:1,portion:'100g',per100g:true},{name:'Zzqx Tomato',kcal:18,protein:1,carbs:3,fat:0,portion:'100g',per100g:true},{name:'Zzqx Tomato Soup',kcal:40,protein:1,carbs:6,fat:1,portion:'100g',per100g:true}); saveLibrary(l)})()")
    n0 = ev("state.todayLog.length")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
    say('log zzqx toast')
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')"), '1: one match did not open the amount screen')
    chk(ev("_selectedFoodItem && _selectedFoodItem.name") == 'Zzqx Toast', '2: wrong food selected')
    chk(ev("state.todayLog.length") == n0, '3: logged before confirming')
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '4: sheet should close')
    ev("closeFoodSearch()"); pg.wait_for_timeout(200)
    say('I had some zzqx tom')
    chk(ev("document.querySelectorAll('.mh-max-row').length") == 2, '5: two matches should give a pick list')
    ev("document.querySelector('.mh-max-row').click()"); pg.wait_for_timeout(300)
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')"), '6: picking from the list did not open the amount screen')
    chk(ev("state.todayLog.length") == n0, '7: logged before confirming (pick)')
    ev("closeFoodSearch()"); pg.wait_for_timeout(200)
    ev("document.getElementById('foodAmountView').classList.remove('open')"); say('log zzqx nothing here')
    o = ev("document.getElementById('mhMaxOut').innerText"); chk('could not find' in o.lower(), '8: no-match message: ' + o[:100])
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')") is False, '9: opened an amount screen for a food that is not in the library')
    say('log 2 zzqx toast')
    chk(ev("_selectedFoodItem && _selectedFoodItem.name") == 'Zzqx Toast', '10: leading amount word broke the match')
    ev("closeFoodSearch()"); pg.wait_for_timeout(200)
    say('show the history screen'); chk('could not find' not in ev("document.getElementById('mhMaxOut').innerText").lower(), '11: screen phrase mistaken for a food')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
