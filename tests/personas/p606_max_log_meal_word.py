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
    # the meal word also sets the time it is logged at (never later than now), once, and only for that pick
    def logit(phrase, grams=50):
        say(phrase); ev(f"document.getElementById('foodAmountGrams').value={grams}; updateFoodAmountScaled(); logFoodFromDatabase()"); pg.wait_for_timeout(400)
        return ev("state.todayLog[state.todayLog.length-1]")
    nowt = ev("nowTime()"); want = lambda t: t if t < nowt else nowt
    e = logit('log Heylo breakfast'); chk(e and e['time'] == want('08:30'), f"breakfast time: got {e and e['time']}, want {want('08:30')}")
    e = logit('log Heylo for lunch'); chk(e and e['time'] == want('13:00'), f"lunch time: got {e and e['time']}, want {want('13:00')}")
    e = logit('log Heylo'); chk(e and e['time'] == nowt or (e and e['time'][:2] == nowt[:2]), f"plain log should use the time now: got {e and e['time']}, now {nowt}")
    say('log Heylo breakfast'); ev("closeFoodSearch()"); chk(ev("window._mhMaxSlot") is None, 'the meal word is dropped when the amount screen is closed')
    e = logit('log Zzqy Breakfast Bar'); chk(e and e['time'][:2] == nowt[:2], f"a food named with the word keeps the time now: got {e and e['time']}")
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
