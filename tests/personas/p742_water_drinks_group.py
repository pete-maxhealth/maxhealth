"""Persona 742 (C3 second half, Pete 14 Dec: "Water and drinks sit together but stay separately controlled"): Water and Drinks are joined into one block while both show and sit next to each other (no gap, joined corners); each keeps its own hide, move and fold controls; hiding either, or moving one away, splits the block back.
NOT covered: the water+drinks pool setting (existing, unchanged)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    G = "(()=>{const w=document.getElementById('dashSection-water'),d=document.getElementById('dashSection-drinks');return {top:w.classList.contains('mh-grp-top'),bot:d.classList.contains('mh-grp-bot'),gap:Math.round(d.getBoundingClientRect().top-w.getBoundingClientRect().bottom)}})()"
    g = ev(G); chk(g['top'] and g['bot'] and g['gap'] == 0, f'1: not joined by default {g}')
    ev("toggleDashboardSectionHidden('drinks')"); pg.wait_for_timeout(300); g = ev(G); chk(not g['top'] and not g['bot'], f'2: hiding Drinks left the join {g}')
    chk(not ev("getClientRects=document.getElementById('dashSection-drinks').getClientRects().length>0") and ev("document.getElementById('dashSection-water').getClientRects().length>0"), '2b: hiding Drinks hid Water too (not separately controlled)')
    ev("toggleDashboardSectionHidden('drinks')"); pg.wait_for_timeout(300); g = ev(G); chk(g['top'] and g['bot'] and g['gap'] == 0, f'3: unhide did not rejoin {g}')
    ev("moveDashboardSection('drinks','down')"); pg.wait_for_timeout(300); g = ev(G); chk(not g['top'] and not g['bot'], f'4: moving Drinks away left the join {g}')
    ev("moveDashboardSection('drinks','up')"); pg.wait_for_timeout(300); g = ev(G); chk(g['top'] and g['bot'], f'5: moving back did not rejoin {g}')
    ev("toggleDashboardSectionHidden('water')"); pg.wait_for_timeout(300)
    chk(not ev("document.getElementById('dashSection-water').getClientRects().length>0") and ev("document.getElementById('dashSection-drinks').getClientRects().length>0"), '6: hiding Water hid Drinks too')
    chk(not errs, f'7: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
