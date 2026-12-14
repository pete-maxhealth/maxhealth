"""Persona 721 (Pete's phone screenshot, 14 Dec 2026): "Ask AI to read this comparison and timing advice" was answered "I did not catch that". Now Max routes "read this comparison" and "timing advice" phrases.
Free: handled, sheet closes, the tile's own inline answer runs. Premium (preview): handled, sheet stays, the question goes to Max with the screen figures. Unrelated phrases still miss. AI stubbed. NOT covered: voice, a phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._prompts=[]; window.callHealthAI=async (p)=>{window._prompts.push(p); return {ok:true,text:'STUB ANSWER '+window._prompts.length}}; localStorage.removeItem('mh_ai_coach'); localStorage.setItem('mh_premium_preview','0')})()")
    for ph in ['Ask AI to read this comparison and timing advice', 'read this comparison', 'explain my comparison', 'ask ai to read this comparison']:
        r = ev("(()=>{const o=mhMaxRoute(%r); return {h:o.handled,c:o.closeSheet}})()" % ph); chk(r['h'] and r['c'], f'1: free "{ph}" gave {r}')
    pg.wait_for_timeout(900); chk(any('Compare my recent period' in p for p in ev("window._prompts")), '2: free comparison did not run its own AI')
    ev("window._prompts=[]"); r = ev("(()=>{const o=mhMaxRoute('timing advice'); return {h:o.handled,c:o.closeSheet}})()"); chk(r['h'] and r['c'], f'3: free timing advice gave {r}')
    pg.wait_for_timeout(900); chk(any('WHEN THEY EAT' in p for p in ev("window._prompts")), '4: free timing advice did not run its own AI')
    for ph in ['when should I eat', 'advice on meal timing']:
        chk(ev("mhMaxRoute(%r).handled" % ph), f'5: "{ph}" not handled')
    chk(not ev("mhMaxRoute('purple monkey dishwasher').handled"), '6: nonsense is now handled')
    ev("localStorage.setItem('mh_premium_preview','1'); window._mhMaxThread=[]; window._prompts=[]")
    r = ev("(()=>{const o=mhMaxRoute('ask ai to read this comparison'); return {h:o.handled,c:o.closeSheet}})()"); pg.wait_for_timeout(900)
    chk(r['h'] and not r['c'], f'7: premium comparison {r}'); th = ev("window._mhMaxThread"); chk(any('Read this comparison' in m['t'] for m in th), f'7b: not in the Max conversation {th}')
    ev("window._mhMaxThread=[]; window._prompts=[]"); r = ev("(()=>{const o=mhMaxRoute('timing advice'); return {h:o.handled,c:o.closeSheet}})()"); pg.wait_for_timeout(1200)
    chk(r['h'] and not r['c'] and any('meal-time pattern' in m['t'] for m in ev("window._mhMaxThread")), '8: premium timing advice did not go to Max')
    ev("localStorage.setItem('mh_premium_preview','0')"); chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
