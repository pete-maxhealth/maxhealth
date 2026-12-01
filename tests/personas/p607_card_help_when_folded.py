"""Persona 607: the "?" on a Today card opens its text even when the card is folded (Pete, 1 Dec: Nutrients "?" did nothing).
For every Today card that has a folding body and a "?" text: fold it, tap "?", the text is visible and the card stays folded; tap again hides it; on an
unfolded card the "?" still works; the open state survives a reload. Demo person, so nothing real is touched."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("startDemoMode('sam')"); pg.wait_for_timeout(2500)
    keys = ev("MH_CARD_FOLDS.filter(k=>document.getElementById(k+'Body')&&document.getElementById(k+'Detail'))")
    chk(len(keys) >= 6, f'expected several cards with body and ?, got {keys}')
    H = lambda k: ev(f"(()=>{{const d=document.getElementById('{k}Detail');return d&&d.style.display!=='none'&&d.getBoundingClientRect().height>0}})()")
    tested = []
    for k in keys:
        card = ev(f"(()=>{{const q=document.getElementById('{k}Body');const c=q.closest('.card-unit,.water-card,[id^=dashSection-]');return c&&c.id||''}})()")
        if not ev(f"!!document.querySelector('[onclick*=\"mhCardInfo(\\'{k}\\')\"]')"): continue
        if not ev(f"(()=>{{const q=document.querySelector('[onclick*=\"mhCardInfo(\\'{k}\\')\"]');return !!q&&q.getBoundingClientRect().width>0}})()"): continue
        tested.append(k)
        ev(f"document.querySelector('[onclick*=\"mhCardInfo(\\'{k}\\')\"]').scrollIntoView({{block:'center'}})")
        if not ev(f"mhCardClosed('{k}')"): ev(f"mhCardBody('{k}')")
        pg.locator(f'[onclick*="mhCardInfo(\'{k}\')"]').first.click(); pg.wait_for_timeout(250)
        chk(H(k), f'{k}: "?" shows nothing when the card is folded')
        chk(ev(f"mhCardClosed('{k}')"), f'{k}: tapping "?" unfolded the card')
        pg.locator(f'[onclick*="mhCardInfo(\'{k}\')"]').first.click(); pg.wait_for_timeout(250)
        chk(not H(k), f'{k}: second tap did not hide the text')
        ev(f"mhCardBody('{k}')"); pg.locator(f'[onclick*="mhCardInfo(\'{k}\')"]').first.click(); pg.wait_for_timeout(250)
        chk(H(k), f'{k}: "?" broken on an open card')
        ev(f"mhCardInfo('{k}')")
    chk(len(tested) >= 5, f'only {tested} had a visible "?" to test')
    print('tested', tested)
    # the open state survives a reload
    ev("mhCardInfo('fibre')") if not ev("localStorage.getItem('mh_cardinfo_fibre')==='open'") else None
    pg.reload(); pg.wait_for_timeout(2500)
    chk(ev("localStorage.getItem('mh_cardinfo_fibre')")=='open', 'open state lost on reload')
    chk(not errs, f'JS errors: {errs[:2]}')
    b.close()
print('findings', len(f))
