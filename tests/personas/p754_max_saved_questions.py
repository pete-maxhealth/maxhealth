"""Persona 754 (v3.10.1824): the Max sheet lists your saved questions and a tap runs one. No card until there is one; appears on Save; survives reload; gone when deleted."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 360, 'height': 760}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("saveSavedPrompts(loadSavedPrompts().filter(p=>!p.q)); mhMaxOpen()"); pg.wait_for_timeout(300)
    card = "[...document.querySelectorAll('#mhMaxSayings .mh-max-card')].find(c=>/saved questions/.test(c.textContent))"
    chk(not ev("!!" + card), '1: card shown with nothing saved')
    ev("mhMaxQueryOpen(); document.getElementById('mhQDays').value='90'; mhMaxQSave()"); pg.wait_for_timeout(300)
    chk(ev("!!" + card), '2: card did not appear on Save')
    ev("mhMaxQBack()"); ev(card + ".click()"); pg.wait_for_timeout(300)
    chips = ev("[...document.querySelectorAll('#mhMaxSayings [data-qid]')].map(c=>c.textContent)"); chk(len(chips) == 1 and 'last 90 days' in chips[0], f'3: list {chips}')
    ev("document.querySelector('#mhMaxSayings [data-qid]').click()"); pg.wait_for_timeout(500)
    chk(ev("!!document.getElementById('mhMaxQRes') && document.getElementById('mhMaxQRes').innerText.includes('(')") and ev("document.getElementById('mhQDays').value") == '90', '4: tapping did not run it')
    seen = "(()=>{const r=document.getElementById('mhMaxQRes');if(!r||r.offsetParent===null)return false;const b=r.getBoundingClientRect();return b.height>0&&b.top>=0&&b.top<innerHeight-60})()"
    # type it: "run" plus words of the name, from another screen, lands on the answer
    ev("mhMaxClose(); switchTab('today'); mhMaxOpen(); document.getElementById('mhMaxOut').innerHTML=''; document.getElementById('mhMaxInput').value='Hey Max, run protein 90 days'; mhMaxSubmit()"); pg.wait_for_timeout(900)
    chk(ev(seen), '6: typed name did not land on the answer')
    # from the saved-prompts manager path (Log / Reports): same landing
    qid = ev("loadSavedPrompts().find(p=>p.q).id"); ev("mhMaxClose(); document.getElementById('mhMaxOut').innerHTML=''; runSavedPromptTrackedById(%d)" % qid); pg.wait_for_timeout(900)
    chk(ev(seen), '7: running from the prompt list did not land on the answer')
    ev("document.getElementById('mhMaxInput').value='my saved questions'; mhMaxSubmit()"); pg.wait_for_timeout(300); chk(ev("document.querySelectorAll('#mhMaxSayings [data-qid]').length") == 1, '8: "my saved questions" did not open the list')
    ev("mhMaxQSave(); mhMaxQueryOpen(); document.getElementById('mhQDays').value='30'; mhMaxQSave(); document.getElementById('mhMaxInput').value='run protein'; mhMaxSubmit()"); pg.wait_for_timeout(300)
    chk('More than one' in ev("document.getElementById('mhMaxOut').innerText"), '9: two matches should ask which')
    ev("document.getElementById('mhMaxInput').value='how much protein have i had today'; mhMaxSubmit()"); pg.wait_for_timeout(400)
    chk(not ev("!!document.getElementById('mhMaxQ')") and 'protein' in ev("document.getElementById('mhMaxOut').innerText").lower(), '10: an ordinary question was taken over')
    chk(not errs, f'5: page errors {errs[:2]}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
