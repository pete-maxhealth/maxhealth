"""Persona 705 (Premium Max, 10 Dec 2026, sales story 1): after a cupboard read-out or a shopping add, "add another 2 to my shopping list" adds that same item (raises the amount if already listed, a named shop is respected); free Max adds nothing and explains; with nothing to refer to it asks which item; a stale reference (over 15 min) is not used.
NOT covered: the microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(function(){const s=mhShopLoad(); s.shops=['Asda','Tesco']; s.def='Asda'; s.items=[]; mhShopSave(s); const so=mhStockLoad(); so.enabled=true; so.items['zzqx tomatoes']={name:'Zzqx tomatoes',level:3,unit:'tin'}; mhStockSave(so)})()")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    items = lambda: ev("mhShopLoad().items.map(i=>i.name+'|'+(i.qty||0)+'|'+i.shop)")
    # free: explains, adds nothing
    n = ev("mhShopLoad().items.length"); say('add another 2 to my shopping list')
    chk(ev("mhShopLoad().items.length") == n and 'premium' in out().lower(), '1: free Max should explain and add nothing: ' + out()[:120] + str(items()))
    ev("localStorage.setItem('mh_premium_preview','1')")
    say('add another 2 to my shopping list'); chk(ev("mhShopLoad().items.length") == n and 'which item' in out().lower(), '2: nothing to refer to should ask which item: ' + out()[:120])
    say('add 3 zzqx beans to the tesco list'); chk(any(x.startswith('Zzqx beans|3|Tesco') for x in items()), '3: setup add: ' + str(items()))
    say('add another 2'); chk(any(x.startswith('Zzqx beans|5|') for x in items()), '4: another 2 should raise to 5: ' + str(items()) + out()[:80])
    say('add 2 more to my tesco list'); chk(any(x.startswith('Zzqx beans|7|Tesco') for x in items()), '5: 2 more on the Tesco list: ' + str(items()))
    say('how many zzqx tomatoes do i have'); chk('3' in out() and 'cupboard' in out().lower(), '6: stock read-out: ' + out()[:100] + ' LAST=' + str(ev('window._mhMaxLastItem')))
    say('add another 2 to my shopping list')
    chk(any(x.lower().startswith('zzqx tomatoes|') for x in items()) and not any('another' in x.lower() for x in items()), '7: follow-up after read-out should add the cupboard item: ' + str(items()))
    ev("window._mhMaxLastItem.t = Date.now() - 20*60000"); k = ev("mhShopLoad().items.length"); say('add another 2')
    chk(ev("mhShopLoad().items.length") == k and 'which item' in out().lower(), '8: stale reference must not be used: ' + out()[:100])
    say('add another 2 to my lidl list'); chk('which item' in out().lower() or 'shop called' in out().lower(), '9: unknown shop or stale: ' + out()[:100])
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
