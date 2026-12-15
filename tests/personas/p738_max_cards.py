"""Persona 738 (Max, 15 Dec 2026, Pete: "the background is white and not in the same style as the rest of the app"; "open this / open that should be 'open' whatever"): the Max sheet takes the app's own background (not the flat white
--surface slab) in light and dark, and 'what I can do' is verb cards: one Open card whose slots cover every screen Max knows, Log/Add fill the start of a sentence, How much has nutrient slots, and the old phrases stay reachable.
Chip and card text must read at WCAG AA in both themes. NOT covered: a real microphone; the build of the query constructor (stage 2)."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
LUM = """(c)=>{const m=c.match(/[\\d.]+/g).map(Number);const a=m.slice(0,3).map(v=>{v/=255;return v<=0.03928?v/12.92:Math.pow((v+0.055)/1.055,2.4)});return 0.2126*a[0]+0.7152*a[1]+0.0722*a[2]}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for th in ['aurora', 'light']:
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
        ev("t=>{try{applyTheme(t)}catch(e){document.documentElement.setAttribute('data-theme',t)}}", th)
        pg.wait_for_timeout(900)  # theme colours fade over 0.3s: read them after
        ev("mhMaxOpen()"); pg.wait_for_timeout(900)
        bg = ev("(()=>{const p=document.querySelector('#mhMaxModal .mh-max-panel');if(!p)return null;const c=getComputedStyle(p);return {col:c.backgroundColor,img:c.backgroundImage,surf:getComputedStyle(document.documentElement).getPropertyValue('--surface').trim(),bg:getComputedStyle(document.body).backgroundColor}})()")
        chk(bg and 'gradient' in bg['img'], f'1 {th}: sheet has no accent glow (flat slab)')
        chk(bg and bg['col'] == bg['bg'], f'1b {th}: sheet colour {bg and bg["col"]} is not the app background {bg and bg["bg"]}')
        cards = ev("document.querySelectorAll('#mhMaxSayings .mh-max-card').length"); chk(cards >= 6, f'2 {th}: only {cards} cards')
        ev("mhMaxCardTap(0)"); pg.wait_for_timeout(900)
        n = ev("document.querySelectorAll('#mhMaxSayings .mh-max-slots .mh-max-chip').length"); sc = ev("MH_MAX_SCREENS.length")
        chk(n == sc, f'3 {th}: Open card shows {n} slots, Max knows {sc} screens')
        # contrast of a slot chip and of the card caption on their own backgrounds
        for sel, what in [('#mhMaxSayings .mh-max-slots .mh-max-chip', 'slot chip'), ('#mhMaxSayings .mh-max-card .e', 'card caption'), ('#mhMaxSayings .mh-max-card .v i', 'card slot word')]:
            r = ev("(sel)=>{const e=document.querySelector(sel);const c=getComputedStyle(e);let n=e,bgc='rgba(0, 0, 0, 0)';while(n&&/rgba\\(0, 0, 0, 0\\)|transparent/.test(bgc)){bgc=getComputedStyle(n).backgroundColor;n=n.parentElement}return [c.color,bgc]}", sel)
            L = lambda c: ev(f"({LUM})('{c}')"); l1, l2 = L(r[0]), L(r[1]); ratio = (max(l1, l2) + .05) / (min(l1, l2) + .05)
            chk(ratio >= 4.5, f'4 {th}: {what} contrast {ratio:.2f} (<4.5)')
        ev("window._lastGo=null;(()=>{window.__go=window.mhMaxGo;window.mhMaxGo=function(sc){window._lastGo=sc&&sc.name;return window.__go(sc)}})()")
        ev("[...document.querySelectorAll('#mhMaxSayings .mh-max-chip')].find(c=>c.textContent==='Library').click()"); pg.wait_for_timeout(300)
        chk(ev("window._lastGo") == 'Library', f'5 {th}: tapping Library in the Open card did not open Library')
        ev("mhMaxOpen();mhMaxCardTap(1)"); pg.wait_for_timeout(200)
        chk(ev("document.getElementById('mhMaxInput').value") == 'Log ', f'6 {th}: Log card did not start the sentence')
        ev("document.getElementById('mhMaxInput').value='';mhMaxCardTap(3)"); pg.wait_for_timeout(200)
        ev("[...document.querySelectorAll('#mhMaxSayings .mh-max-chip')].find(c=>c.textContent==='fat').click()"); pg.wait_for_timeout(300)
        chk('Fat:' in ev("document.getElementById('mhMaxOut').innerText"), f'7 {th}: How much > fat gave no answer')
        # the old phrases are still reachable somewhere in the cards
        allslots = ev("mhMaxVerbs().flatMap(v=>(v.slots||[]).map(s=>s[1]))"); old = ev("MH_MAX_SAYINGS.flatMap(g=>g.items)")
        miss = [t for t in old if t not in allslots and not any(t.lower().startswith(x.lower()) for x in ['Open ', 'Go to'])]
        chk(not miss, f'8 {th}: old phrases no longer reachable: {miss}')
        ctx.close()
    chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
