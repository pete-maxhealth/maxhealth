"""p760 (Pete C4, 16 Dec): when a search jump changes something for you (re-shows a hidden card, clears a topic filter) the toast carries an Undo that puts it back."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    TOAST = "(()=>{const t=document.getElementById('toast');return {on:t.classList.contains('show'),txt:t.innerText,undo:!!t.querySelector('.toast-undo')}})()"
    # 1: hidden card re-shown, then hidden again by Undo
    ev("switchTab('insights');switchSubTab('insights','trends')"); pg.wait_for_timeout(500)
    ev("if(!getGenericHidden('trends').includes('trends-digest')) toggleGenericSectionHidden('trends','trends-digest')")
    chk(ev("getGenericHidden('trends').includes('trends-digest')"), '0: setup could not hide the card')
    ev("siteSearchOpenSettings('trends-digest','trends','insights','')"); pg.wait_for_timeout(500)
    chk(not ev("getGenericHidden('trends').includes('trends-digest')"), '1: card not re-shown')
    t = ev(TOAST); chk(t['on'] and t['undo'] and 'Hide it again' in t['txt'], f'2: no Undo on the re-shown toast: {t}')
    ev("document.querySelector('#toast .toast-undo').click()"); pg.wait_for_timeout(300)
    chk(ev("getGenericHidden('trends').includes('trends-digest')"), '3: Undo did not hide the card again')
    # 2: topic filter cleared, then put back by Undo
    ev("if(getGenericHidden('trends').includes('trends-digest')) toggleGenericSectionHidden('trends','trends-digest')")
    ev("switchTab('insights');switchSubTab('insights','reports')"); pg.wait_for_timeout(500)
    ev("localStorage.setItem('mh_topic_reports','treat');mhTopicApply('reports')")
    ev("siteSearchOpenSettings('rpt-summary','reports','insights','')"); pg.wait_for_timeout(500)
    chk(ev("mhTopicGet('reports')")=='all', '4: topic filter not cleared by the search')
    t = ev(TOAST); chk(t['on'] and t['undo'] and 'Put it back' in t['txt'], f'5: no Put-it-back on the topic toast: {t}')
    ev("document.querySelector('#toast .toast-undo').click()"); pg.wait_for_timeout(300)
    chk(ev("mhTopicGet('reports')")=='treat', '6: Put it back did not restore the topic filter')
    # 3: nothing changed -> no toast offering undo
    ev("localStorage.setItem('mh_topic_reports','all');mhTopicApply('reports');document.getElementById('toast').classList.remove('show')")
    ev("siteSearchOpenSettings('rpt-summary','reports','insights','')"); pg.wait_for_timeout(500)
    t = ev(TOAST); chk(not (t['on'] and t['undo']), f'7: an undo was offered though nothing changed: {t}')
    chk(not errs, f'8: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
