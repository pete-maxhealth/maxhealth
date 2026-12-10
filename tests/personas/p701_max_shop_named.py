"""Persona 701 (Premium Max decision 1, 10 Dec 2026): on FREE Max, a spoken shop files the item under that shop: "add X to the Tesco list" and "add tesco X to the list"; an unknown shop says so and adds nothing; no shop named uses the default. Invented foods.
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
    ev("(function(){const s=mhShopLoad(); s.shops=['Asda','Tesco']; s.def='Asda'; s.items=[]; mhShopSave(s)})()")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
    shop_of = lambda n: ev("(function(){const it=mhShopLoad().items.find(i=>i.name.toLowerCase()==="+repr(n)+"); return it?it.shop:null})()")
    say('add zzqx beans to the tesco list'); chk(shop_of('zzqx beans') == 'Tesco', '1: named shop after the food: ' + str(shop_of('zzqx beans')))
    say('add tesco zzqx peas to the list'); chk(shop_of('zzqx peas') == 'Tesco', '2: shop in front of the food: ' + str(shop_of('zzqx peas')))
    say('add zzqx rice to my shopping list'); chk(shop_of('zzqx rice') == 'Asda', '3: no shop named should use the default: ' + str(shop_of('zzqx rice')))
    n = ev("mhShopLoad().items.length"); say('add zzqx corn to the lidl list')
    chk(ev("mhShopLoad().items.length") == n, '4: unknown shop must add nothing')
    chk('do not have a shop' in ev("document.getElementById('mhMaxOut').innerText").lower(), '5: unknown shop message: ' + ev("document.getElementById('mhMaxOut').innerText")[:100])
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
