"""Persona 717 (one door, step 1, 14 Dec 2026, Pete: "tiles now generating prompts"): Explain on a Statistics tile and "What does this mean for me?" on What moves what.
Premium (preview switch): the Max sheet opens, the question is the first turn, the AI prompt carries what the screen shows, a follow-up works, and no inline answer is written in the tile.
Free: unchanged, the answer is written inline in the tile and the Max sheet stays shut. AI is stubbed. NOT covered: a real AI answer, or a phone."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("(()=>{window._prompts=[]; window.callHealthAI=async (p)=>{window._prompts.push(p); return {ok:true,text:'STUB ANSWER '+window._prompts.length}}})()")
    ev("localStorage.removeItem('mh_ai_explain')")
    sid = ev("(mhStatLoad()[0]||{}).id")
    chk(sid, '0: demo has no statistic to explain')
    ev("switchTab('insights', document.getElementById('maintab-insights')); switchSubTab('insights','stats',document.getElementById('insightstab-stats')); mhStatRenderList()"); pg.wait_for_timeout(600)
    chk(ev("!!document.getElementById('stcard-'+%s)" % json.dumps(sid)), '0b: the statistic card is not on the Statistics screen')
    # free: inline
    ev("mhStatExplain(%s)" % json.dumps(sid)); pg.wait_for_timeout(600)
    chk(ev("document.getElementById('mhMaxModal').style.display") != 'flex', '1: free Explain opened the Max sheet')
    chk('STUB ANSWER' in (ev("(document.getElementById('stExplain-'+%s)||{}).textContent||''" % json.dumps(sid))), '1b: free Explain did not write its answer in the tile')
    # premium: Max
    ev("localStorage.setItem('mh_premium_preview','1'); window._mhMaxThread=[]; localStorage.removeItem('mh_ai_explain'); window._prompts=[]")
    ev("document.getElementById('stExplain-'+%s).textContent=''" % json.dumps(sid))
    ev("mhStatExplain(%s)" % json.dumps(sid)); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex', '2: Premium Explain did not open the Max sheet')
    th = ev("window._mhMaxThread")
    chk(len(th) == 2 and th[0]['r'] == 'you' and 'Explain what this screen shows' in th[0]['t'], f'3: thread is {th}')
    chk(th and th[-1]['t'].startswith('STUB ANSWER'), '3b: Max did not show the answer')
    pr = ev("window._prompts[0]||''"); st = ev("mhStatText(mhStatLoad()[0])")
    chk(st and st[:30] in pr and 'looking at on screen' in pr, '4: the AI prompt does not carry what the screen shows')
    chk('STUB ANSWER' not in (ev("(document.getElementById('stExplain-'+%s)||{}).textContent||''" % json.dumps(sid))), '5: Premium also wrote an inline answer')
    ev("document.getElementById('mhMaxInput').value='does any of this look like a problem for me?'; mhMaxSubmit()"); pg.wait_for_timeout(900)
    th = ev("window._mhMaxThread"); chk(len(th) == 4 and 'does any of this look like a problem' in th[2]['t'], f'6: follow-up not in the conversation: {len(th)}')
    chk('Conversation so far' in ev("window._prompts[1]||''"), '6b: follow-up did not carry the conversation')
    ev("mhMaxClose()")
    # What moves what
    ev("window._mhMaxThread=[]; window._prompts=[]; mhExplainOutcomes()"); pg.wait_for_timeout(900)
    chk(ev("document.getElementById('mhMaxModal').style.display") == 'flex' and 'What seems to move what' in ev("window._prompts[0]||''"), '7: What moves what did not go through Max with its findings')
    ev("mhMaxClose(); localStorage.setItem('mh_premium_preview','0')")
    chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
