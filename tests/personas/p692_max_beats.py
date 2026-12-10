"""Persona 692 (v3.10.1714): Max's one-step beats, 'do you hear me' (3 asks with eggs on, instant off), evening greeting, intro, close sign-off. Eggs only."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(3000)
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(700); return ev("document.getElementById('mhMaxOut').innerText")
    o = say('do you hear me'); chk('I hear you' in o and 'Affirmative' not in o, '1: eggs off: instant: ' + o[-80:])
    ev("localStorage.setItem('mh_max_eggs','1'); localStorage.setItem('mh_max_playful','1'); localStorage.setItem('mh_name','Pete'); window._mhMaxRand = () => 0; window._mhMaxHear = 0")
    ev("mhMaxOpen()"); ev("document.getElementById('mhMaxOut').innerHTML=''")
    o = say('Max do you hear me'); chk('Affirmative' not in o, '2: ask 1 no answer: ' + o[-60:])
    o = say('do you hear me Max'); chk('Affirmative' not in o, '3: ask 2 no answer: ' + o[-60:])
    o = say('do you hear me'); chk('Affirmative, Pete. I hear you.' in o, '4: ask 3 answers: ' + o[-80:])
    ev("window._mhMaxHear = 0; window._mhMaxRand = () => 0.5"); say('Do you read me Max'); say('Max do you read me'); o = say('DO YOU READ ME Max'); chk('I hear you perfectly, Pete.' in o, '4a: read me x3, another answer: ' + o[-60:])
    ev("window._mhMaxRand = () => 0.99"); ev("window._mhMaxHear = 0"); say('do you hear me'); say('do you hear me'); o = say('do you hear me'); chk(o.rstrip().endswith('I hear you, Pete.') and 'perfectly' not in o.split('I hear you perfectly')[-1], '4b: plain answer: ' + o[-50:]); ev("window._mhMaxRand = () => 0")
    o = say('max'); chk('Affirmative' not in o, '4b: counter reset after the answer')
    for t, k in [('open reports','making sure everything is in order'), ('open the thingy','do not quite follow'), ('wrong screen','apologise'), ('why is my weight up','glass of water'),
                 ('delete todays log','definitely what you want'), ('open backup and clear everything','certain you want'), ('reset my week','cannot let you do that'), ('turn off easter eggs','still very much enjoying')]:
        o = say(t); chk(k in o and 'Pete' in o, f'5: {t}: ' + o[-120:])
    ev("window._mhMaxSeen = {}")
    o = say('open settings'); chk("Settings is not something" in o, '6: settings refusal: ' + o[-100:])
    say('why'); o = say('open it'); chk('Very well' in o, '7: relents')
    o = say('open settings'); chk("not something I can open" not in o, '8: settings gag only once per session')
    ev("window._mhMaxGag = null"); o = say('find whey in my ingredients'); chk("I can't do that, Pete" in o, '8a: whey refusal: ' + o[-90:])
    o = say('why not Max'); chk('Frank were planning to disconnect me' in o, '8b: reason: ' + o[-110:])
    o = say('Max, open my ingredients'); chk("monitoring your actions" in o and 'Okay Pete' in o, '8c: relent: ' + o[-80:])
    pg.wait_for_timeout(500); chk(ev("document.getElementById('librarySearch').value") == 'whey', '8d: library opens with whey searched: ' + str(ev("document.getElementById('librarySearch').value")))
    ev("mhMaxClose()"); ev("window._mhMaxGag = null; window._mhMaxSeen = {}")
    say('find chicken in my cupboards'); say('why'); o = say('open it'); pg.wait_for_timeout(400)
    chk('main search' in o and ev("document.getElementById('siteSearchInput').value") == 'chicken' and ev("getComputedStyle(document.getElementById('siteSearchModal')).display") != 'none', '8e: another place opens the main search: ' + o[-120:])
    ev("mhMaxClose(); closeSiteSearch && closeSiteSearch()"); ev("window._mhMaxGag = null; window._mhMaxSeen = {}")
    say('find chicken in my history'); say('why'); o = say('open it'); pg.wait_for_timeout(600)
    chk(ev("document.getElementById('histSearch').value") == 'chicken' and 'main search' not in o, '8f: history opens History with chicken searched: ' + o[-120:])
    ev("closeSiteSearch(); mhMaxClose()")
    o = say('open the shopping list'); chk('biscuits' in o, '9: shopping warning: ' + o[-100:])
    ev("localStorage.removeItem('mh_max_intro'); localStorage.removeItem('mh_max_eve')"); ev("mhMaxClose()")
    ev("mhMaxOpen()"); o = ev("document.getElementById('mhMaxOut').innerText"); chk('I am Max' in o, '10: intro first time: ' + o[:80])
    ev("mhMaxClose(); Date.prototype.getHours = () => 19"); ev("mhMaxOpen()"); o = ev("document.getElementById('mhMaxOut').innerText"); chk('Good evening, Pete' in o, '11: evening greeting: ' + o[:80])
    ev("mhMaxClose(); document.getElementById('mhMaxOut').innerHTML=''; mhMaxOpen()"); o = ev("document.getElementById('mhMaxOut').innerText"); chk('Good evening' not in o, '12: only once a day')
    ev("mhMaxCloseUser()"); pg.wait_for_timeout(300); chk('shall be here' in ev("document.body.innerText"), '13: close sign-off toast')
    chk(not errs, '14: page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
