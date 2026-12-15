"""p747 (Pete 14 Dec: research output has no hide / minimise / scroll, same for all conditions): a long saved research entry gets Minimise / Expand on its output bar, a very long list scrolls inside itself, a short output gets no Minimise, and editing an entry works while minimised."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
LONG = ('Proven: a long paragraph about metabolic therapy and what the evidence shows so far. ' * 8)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    ev("switchTab('insights');switchSubTab('insights','reports');['rpt-research-title','rpt-research-wrap'].forEach(i=>{const e=document.getElementById(i);if(e){e.style.display='';e.hidden=false}})"); pg.wait_for_timeout(500)
    ev("""t=>{saveResearchDigests([{id:'d1',date:'15/12/26',text:t,cond:'gbm'}]);renderResearchDigestHistory();}""", LONG); pg.wait_for_timeout(900)
    H = "document.getElementById('researchDigestHistory')"
    bar = "(" + H + ".nextElementSibling)"
    chk(ev("!!%s&&%s.classList.contains('mh-outtools')" % (bar, bar)), '1: no output bar under the research entries')
    chk(ev("getComputedStyle(%s.querySelector('[data-a=min]')).display" % bar) != 'none', '2: Minimise missing for a long entry')
    chk(not ev(H + ".classList.contains('mh-out-min')"), '3: starts minimised')
    ev("%s.querySelector('[data-a=min]').click()" % bar); pg.wait_for_timeout(700)
    h = ev(H + ".getBoundingClientRect().height")
    chk(ev(H + ".classList.contains('mh-out-min')") and h < 140, f'4: Minimise did not shrink the entries (height {h})')
    chk('Expand' in ev("%s.querySelector('[data-a=min]').textContent" % bar), '5: label did not change to Expand')
    ev("%s.querySelector('[data-a=min]').click()" % bar); pg.wait_for_timeout(700)
    chk(not ev(H + ".classList.contains('mh-out-min')") and ev(H + ".getBoundingClientRect().height") > 140, '6: Expand did not restore the entry')
    # very long list scrolls inside itself
    ev("""t=>{saveResearchDigests([1,2,3,4,5,6].map(i=>({id:'d'+i,date:'1'+i+'/12/26',text:t,cond:'gbm'})));renderResearchDigestHistory();}""", LONG); pg.wait_for_timeout(900)
    ev("document.getElementById('researchDigestHistory').scrollIntoView()")
    sc = ev("(()=>{const e=document.getElementById('researchDigestHistory');return {long:e.classList.contains('mh-out-long'),oy:getComputedStyle(e).overflowY,ch:e.clientHeight,sh:e.scrollHeight,vh:innerHeight}})()")
    chk(sc['long'] and sc['oy'] == 'auto' and sc['sh'] > sc['ch'] and sc['ch'] <= sc['vh'] * 0.62, f'7: a very long list does not scroll inside itself {sc}')
    # edit while minimised
    ev("%s.querySelector('[data-a=min]').click()" % bar); pg.wait_for_timeout(500)
    ev("editResearchDigest('d1')"); pg.wait_for_timeout(900)
    ok = ev("(()=>{const t=document.getElementById('digest-edit-input-d1');if(!t)return false;const r=t.getBoundingClientRect();return r.height>80&&!document.getElementById('researchDigestHistory').classList.contains('mh-out-min')})()")
    chk(ok, '8: edit box is clipped while minimised')
    # a short output gets no Minimise
    ev("""saveResearchDigests([{id:'s1',date:'15/12/26',text:'Short note.',cond:'gbm'}]);renderResearchDigestHistory();"""); pg.wait_for_timeout(900)
    chk(ev("getComputedStyle(%s.querySelector('[data-a=min]')).display" % bar) == 'none', '9: Minimise shown for a short entry')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
