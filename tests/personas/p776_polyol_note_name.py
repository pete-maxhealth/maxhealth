"""Persona 776 (v3.10.1866): the "no polyols figure" warning also fires when the product name says sugar free / keto, even with no ingredients text (Pete's Sula barcode record).
NOT covered: a real barcode scan."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_context(service_workers='block').new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    n = lambda *a: pg.evaluate("a => mhPolyolNote(...a)", list(a))
    chk('No polyols figure' in n(0, '', 'Sula Sugar Free Rhubarb and custard sweets'), '1: sugar-free name with no ingredients not flagged')
    chk('No polyols figure' in n(None, None, 'Keto granola bar'), '2: keto name not flagged')
    chk('No polyols figure' in n(0, 'sweetener (isomalt)', 'Sweets'), '3: ingredients route lost')
    chk(n(0, '', 'Plain digestive biscuits') == '' and n(0, 'flour, butter', 'Oat flapjack') == '', '4: ordinary food flagged')
    chk('Contains 88g polyols' in n(88, '', 'Sugar free sweets'), '5: polyols present should show the figure, not the warning')
    chk(not errs, f'6: errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
