"""p756 (Pete A5): Statistics has ONE Explain box. It reads the statistics currently shown (filter and search change what it sends), shows the answer in the box, and shows a cached answer again after a re-render without asking the AI twice."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("window._calls=[];window.mhAskMax=()=>false;window.callHealthAI=async(p)=>{if(String(p).includes('looking at'))window._calls.push(p);return {ok:true,text:'ANSWER '+window._calls.length}}")
    ev("switchTab('insights');switchSubTab('insights','stats');mhStatsOpen()"); pg.wait_for_timeout(600)
    chk(ev("document.querySelectorAll('#stExplainAllBox').length")==1, '1: want exactly one Explain box')
    chk(ev("document.getElementById('stExplainAllBtn').innerText").strip().lower().endswith('explain'), '2: box button label')
    bx = ev("(()=>{const r=document.getElementById('stExplainAllBox').getBoundingClientRect(),t=document.getElementById('stExplainAllBox').firstElementChild.getBoundingClientRect(),k=document.getElementById('stExplainAllBtn').getBoundingClientRect();return {h:r.height,w:r.width,tw:t.width,kt:k.top,tb:t.bottom}})()")
    chk(bx['h'] < 160 and bx['tw'] > bx['w']*0.8 and bx['kt'] >= bx['tb']-1, f'2b: box layout off (tall or squeezed text, button not below it): {bx}')
    ev("mhStatsExplainAll()"); pg.wait_for_timeout(500)
    chk(ev("document.getElementById('stExplainAll').innerText")=='ANSWER 1', '3: answer not shown in the box')
    n_all = ev("(window._calls[0].match(/---/g)||[]).length")
    ev("mhStatRenderList()"); pg.wait_for_timeout(200)
    chk(ev("document.getElementById('stExplainAll').innerText")=='ANSWER 1' and ev("window._calls.length")==1, '4: cached answer not re-shown after re-render (or asked again)')
    ev("_stUI.q='zzzz-nothing';mhStatRenderList()")
    chk(ev("document.querySelectorAll('#stExplainAllBox').length")==0, '5: box shown with nothing to explain')
    ev("_stUI.q='';_stUI.sec=Object.keys(MH_ST_SECTIONS).find(k=>mhStatLoad().some(d=>!d.hidden&&mhStatSection(d)===k));mhStatRenderList()")
    ev("mhStatsExplainAll()"); pg.wait_for_timeout(500)
    chk(ev("window._calls.length")==2, '6: changed filter should ask again')
    n_sec = ev("(window._calls[1].match(/---/g)||[]).length")
    chk(n_sec <= n_all, f'7: filtered text should not be longer ({n_sec} vs {n_all})')
    chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
