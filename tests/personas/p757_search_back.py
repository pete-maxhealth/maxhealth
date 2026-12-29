"""p757 (Pete C4): a search jump leaves a way back. From a scrolled screen, jumping to a section remembers the screen AND the scroll place; the top-left back arrow shows and takes you back to that place (also when the jump stays on the same screen)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    # same-screen jump: Settings > Manage scrolled part-way, then jump to another section on it
    ev("switchTab('settings');switchSubTab('settings','manage')"); pg.wait_for_timeout(700)
    ev("(()=>{const e=document.getElementById(window._activeScrollContainerId);e.scrollTo(0,e.scrollHeight)})()"); pg.wait_for_timeout(500)
    before = ev("Math.round(document.getElementById(window._activeScrollContainerId).scrollTop)")
    chk(before > 100, f'0: test setup could not scroll (got {before})')
    ev("siteSearchOpenSettings('set-premium','manage','settings','')"); pg.wait_for_timeout(1200)
    prev = ev("window._navPrev")
    chk(prev and prev.get('tab') == 'settings' and abs(prev.get('scroll', -1) - before) < 6, f'1: back place not remembered ({prev}, scrolled {before})')
    after = ev("Math.round(document.getElementById(window._activeScrollContainerId).scrollTop)")
    chk(after != before, '2: jump did not move (test cannot prove going back)')
    chk(ev("getComputedStyle(document.getElementById('globalBackBtn')).display")=='flex', '3: back arrow not shown after the jump')
    ev("mhNavBack()"); pg.wait_for_timeout(1500)
    now = ev("Math.round(document.getElementById(window._activeScrollContainerId).scrollTop)")
    chk(abs(now - before) < 12, f'4: back did not return to the place ({now} vs {before})')
    # cross-screen jump still returns to the first screen
    ev("switchTab('today')"); pg.wait_for_timeout(600)
    ev("siteSearchOpenSettings('set-premium','manage','settings','')"); pg.wait_for_timeout(900)
    ev("mhNavBack()"); pg.wait_for_timeout(900)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id")=='maintab-today', '5: back did not return to Today')
    # v3.10.1919: a jump into another tab's sub-tab must still go back to where you searched from, not the screen in between
    ev("switchTab('settings');switchSubTab('settings','manage')"); pg.wait_for_timeout(700)
    ev("(()=>{const e=document.getElementById(window._activeScrollContainerId);e.scrollTo({top:e.scrollHeight,behavior:'instant'})})()"); pg.wait_for_timeout(300)
    top="Math.round(document.getElementById(window._activeScrollContainerId).scrollTop)"; before=ev(top)
    ev("siteSearchOpenSettings('rpt-askai','insights','reports','')"); pg.wait_for_timeout(1000)
    ev("mhNavBack()"); pg.wait_for_timeout(1800)
    chk(ev("document.querySelector('#mainTabRow .tab.active').id")=='maintab-settings', '7: back did not return to Settings')
    chk(abs(ev(top)-before)<12, f'8: back landed short ({ev(top)} vs {before})')
    chk(not errs, f'6: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
