"""p854 (Pete 1 Jan 2027: "Ask Max guide me and build don't seem to be working"): the answer area is above the cards, so tapping a card low down opened it out of sight. Real taps on a phone-sized
screen, scrolled to the bottom: Guide me, each of its steps, Build a question, its Run result and an example chip must all end up on screen."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in ((390, 760), (360, 560)):
        pg = b.new_context(viewport={'width': w, 'height': h}, service_workers='block', has_touch=True, is_mobile=True).new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
        # the top of the thing must be inside the panel, below its header and in the upper part of it
        def seen(sel, label):
            pg.wait_for_timeout(700)
            r = ev("""(s)=>{const e=document.querySelector(s);if(!e)return null;const p=e.closest('.mh-max-panel'),q=e.getBoundingClientRect(),hd=p.querySelector('.mh-max-head').getBoundingClientRect();return [q.top,hd.bottom,innerHeight]}""", sel)
            chk(r and r[0] >= r[1] - 2 and r[0] < r[2] - 100, f'{w}x{h} {label}: not on screen {r}')
        def open_():
            ev("mhMaxClose();window._mhMaxOpenCard=-1;document.getElementById('mhMaxOut').innerHTML='';switchTab('today');mhMaxOpen()"); pg.wait_for_timeout(600)
            ev("document.querySelector('#mhMaxModal .mh-max-panel').scrollTop=99999")
        open_(); pg.locator('#mhMaxModal .mh-max-card', has_text='step by step').tap(); seen('#mhMaxWiz', 'Guide me')
        pg.locator('#mhMaxWiz div[role=button]').last.tap(); seen('#mhMaxWiz', 'Guide me step 2')
        pg.locator('#mhMaxWiz .mh-chip').first.tap(); seen('#mhMaxWiz', 'Guide me step 3')
        open_(); pg.locator('#mhMaxModal .mh-max-card', has_text='a question').tap(); seen('#mhMaxQ', 'Build')
        pg.locator('#mhMaxQ button.run-btn').tap(); seen('#mhMaxQRes', 'Build then Run')
        open_(); pg.locator('#mhMaxModal .mh-max-card', has_text='about today').tap(); pg.wait_for_timeout(300)
        pg.locator('#mhMaxModal .mh-max-card.on .mh-max-chip').first.tap(); seen('#mhMaxOut', 'Ask about today answer')
        pg.context.close()
    chk(not errs, f'page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
