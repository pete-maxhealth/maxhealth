"""Persona 685 (v3.10.1698): free Max and the shopping list / My cupboards: add with a quantity, already-on-list, remove asks first, cupboard read-out (own number, no guess, not-found, no amount set).
NOT covered: a named shop moving the item to that shop's list; the real microphone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(900); return ev("document.getElementById('mhMaxOut').innerText")
    items = lambda: ev("mhShopLoad().items.map(i=>i.name+'|'+(i.qty||1))")
    o = say('Hi Max, add 2 zzqx chopped tomatoes to my Asda shopping list')
    chk('Added' in o and 'Zzqx chopped tomatoes' in o, '1: added message: ' + o[:140])
    chk('Zzqx chopped tomatoes|2' in items(), '2: on the list with quantity 2: ' + str(items())[-120:])
    o = say('add zzqx chopped tomatoes to my shopping list'); chk('already' in o.lower(), '3: second add says already on list: ' + o[:100])
    o = say('remove zzqx chopped tomatoes from my shopping list'); pg.wait_for_timeout(500)
    chk(ev("!!document.querySelector('.app-modal-overlay')") and any('zzqx chopped tomatoes' in x.lower() for x in items()), '4: remove asks first and the item is still there')
    btns = ev("[...document.querySelectorAll('.app-modal-overlay button')].map(b=>b.textContent.trim())")
    ev("(()=>{const b=[...document.querySelectorAll('.app-modal-overlay button')].find(x=>/^(remove|yes|ok|confirm|delete)$/i.test(x.textContent.trim())); if(b) b.click();})()"); pg.wait_for_timeout(500)
    chk(not any('zzqx chopped tomatoes' in x.lower() for x in items()), '5: confirmed removal took it off: ' + str(btns))
    o = say('remove zzqx nothing from my shopping list'); chk('could not find' in o.lower(), '6: not-found message: ' + o[:100])
    ev("localStorage.setItem('mh_shopping_stock_v1', JSON.stringify({enabled:true, items:{'zzqx chickpeas':{name:'Zzqx chickpeas',key:'zzqx chickpeas',base:'each',level:4},'zzqx beans':{name:'Zzqx beans',key:'zzqx beans',base:'each',level:null}}, ledger:[], imports:[], rev:1}))")
    o = say('how many tins of zzqx chickpeas do I have in my cupboard'); chk('4' in o and 'Zzqx chickpeas' in o, '7: read-out gives 4: ' + o[:120])
    o = say('how many zzqx beans do I have'); chk('no amount is set' in o, '8: no amount says so: ' + o[:120])
    o = say('how many zzqx lentils do I have'); chk('do not have' in o.lower(), '9: not found says so: ' + o[:120])
    o = say('how is my protein average this week'); chk('average' in o.lower(), '11: other questions unchanged: ' + o[:80])
    chk(not errs, '12: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
