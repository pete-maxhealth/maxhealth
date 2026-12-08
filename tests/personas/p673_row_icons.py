"""Persona 673 (v3.10.1679): meal-row icons (copy line, delete, ate out) on Today and the delete icon in History follow the chosen icon pack; Classic keeps emoji; switching pack redraws; the row templates use the helper (no fixed emoji left in them).
NOT covered: seeing a rendered row in the demo persona by script (the demo has no meals logged at this hour; checked by eye on a render instead), deleting."""
import sys, re; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
src = open('maxhealth.html', encoding='utf-8').read()
for needle in ("title=\"Copy this line\" style=\"padding:2px 6px;color:var(--text3);font-size:14px;cursor:pointer;\">${mhRowIcon('copy')}", "${mhRowIcon('ateout')}</div>", "title=\"Delete entry\" style=\"padding-top:2px;\">${mhRowIcon('bin')}", "title=\"Delete entry\">${mhRowIcon('bin')}</span>"):
    chk(needle in src, '1: row template no longer uses the pack icon: ' + needle[:50])
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    for pack in ('classic', 'outline', 'organic', 'bold', 'neon', 'mono'):
        ev(f"setIconPack('{pack}')"); pg.wait_for_timeout(200)
        got = ev("['copy','ateout','bin'].map(mhRowIcon)")
        if pack == 'classic': chk(got == ['📋', '🍽', '🗑'], f'2: classic lost its emoji {got}')
        else: chk(all(g.startswith('<svg') for g in got), f'3: {pack} not drawn in the pack: {[g[:12] for g in got]}')
    ev("setIconPack('outline')"); pg.wait_for_timeout(300)
    chk(ev("mhRowIcon('bin')").startswith('<svg'), '4: pack choice not picked up after switching')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
