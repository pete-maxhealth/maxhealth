"""Persona 606 (v3.10.1835): "log Heylo breakfast" finds a food called Heylo (Pete, 16 Dec): a meal word said with the food no longer stops the match; a food genuinely named with that word still matches first; no match offers the clean name, not the meal word."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(function(){const l=loadLibrary(); l.push({name:'Heylo',kcal:200,protein:20,carbs:20,fat:5,portion:'100g',per100g:true},{name:'Zzqy Breakfast Bar',kcal:150,protein:3,carbs:20,fat:6,portion:'50g',per100g:false}); saveLibrary(l);})()")
    n0 = ev("state.todayLog.length")
    def say(t):
        ev("document.getElementById('foodAmountView').classList.remove('open')"); ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
    for phrase in ('log Heylo breakfast', 'log heylo for breakfast', 'I had Heylo at lunch'):
        say(phrase)
        chk(ev("document.getElementById('foodAmountView').classList.contains('open')"), f'{phrase!r}: did not open the amount screen')
        chk(ev("_selectedFoodItem && _selectedFoodItem.name") == 'Heylo', f'{phrase!r}: wrong food {ev("_selectedFoodItem && _selectedFoodItem.name")}')
        chk(ev("state.todayLog.length") == n0, f'{phrase!r}: logged before confirming')
        ev("closeFoodSearch()"); pg.wait_for_timeout(200)
    say('log zzqy breakfast bar')
    chk(ev("_selectedFoodItem && _selectedFoodItem.name") == 'Zzqy Breakfast Bar', 'a food named with the meal word no longer matches')
    ev("closeFoodSearch()"); pg.wait_for_timeout(200)
    say('log Wibblex breakfast')
    o = ev("document.getElementById('mhMaxOut').innerText")
    chk('could not find' in o.lower() and '(wibblex)' in o.lower(), 'no-match message should show the clean name: ' + o[:120])
    chk('Add Wibblex as a new food' in o, 'the add button should offer "Wibblex", not "Wibblex breakfast": ' + o[:200])
    chk(ev("document.getElementById('foodAmountView').classList.contains('open')") is False, 'opened an amount screen for a food that is not in the library')
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
