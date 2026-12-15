"""Persona 729 (v3.10.1789, Pete Spence 15 Dec 2026: contrast must be accessible every time): in the five base themes (Midnight, Aurora, Carbon, Slate, Light) every visible piece of text on the main screens meets WCAG AA (4.5:1, 3:1 for large text), measured on the colour it really sits on. See contrast_lib.py for what is and is not measured. Also checks the custom-accent safety: any picked accent is nudged to be readable, and text on an accent fill picks black or white."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from contrast_lib import *
from playwright.sync_api import sync_playwright
f = Findings()
run_contrast(['midnight', 'aurora', 'carbon', 'slate', 'light'], ['none'], f, wait=320)
# custom accent: any pick is made readable (5.2:1 on the theme surface) and the on-accent text is the better of black / white
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate; errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:120])); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500)
    for theme, surf in (('midnight', '#121418'), ('light', '#ffffff')):
        ev("(t)=>{applyTheme(t)}", theme)
        for pick in ('#38bdf8', '#f59e0b', '#a78bfa', '#2deb8f', '#fb923c', '#0a3d2e', '#ffffff', '#101010'):
            ev("(h)=>applyCustomAccent(h)", pick)
            acc = ev("getComputedStyle(document.documentElement).getPropertyValue('--accent').trim()"); on = ev("getComputedStyle(document.documentElement).getPropertyValue('--on-accent').trim()")
            r = ev("(a)=>mhContrastHex(a[0],a[1])", [acc, surf])
            if r < 5.1: f.add('BUG', f'{theme}: picked {pick} gave accent {acc} with only {r:.2f}:1 on the surface')
            if on not in ('#000000', '#ffffff') or ev("(a)=>mhContrastHex(a[0],a[1])", [acc, on]) < 4.5: f.add('BUG', f'{theme}: text on accent {acc} is {on}, contrast {ev("(a)=>mhContrastHex(a[0],a[1])", [acc, on]):.2f}')
            if ev("localStorage.getItem('mh_custom_accent')") != pick: f.add('BUG', f'{theme}: the pick {pick} was not what got saved')
    if errs: f.add('BUG', f'page errors {errs}')
    b.close()
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if any(v[0] == 'BUG' for v in f) else 0)
