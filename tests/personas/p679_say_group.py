"""Persona 679 (v3.10.1691): Saved prompts shows a "Things you can say to Max" group. Collapsed by default, stays open/shut where left (also after reload), Run opens Max and says the phrase, search filters it (and opens it), it also shows when no saved prompt matches, saved prompts themselves are untouched.
NOT covered: translations, a real phone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    n0 = ev("loadSavedPrompts().length"); j0 = ev("JSON.stringify(loadSavedPrompts())")
    ev("switchTab('log', document.getElementById('maintab-log')); openSavedPromptsManager('quickPrompt')"); pg.wait_for_timeout(500)
    chk(ev("!!document.getElementById('mhSayGroup')"), '1: group missing')
    chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == 0, '2: should start collapsed')
    chk('show' in ev("document.getElementById('mhSayGroup').innerText"), '3: should say show')
    ev("document.querySelector('#mhSayGroup > div').click()"); pg.wait_for_timeout(300)
    total = sum(len(g['items']) for g in ev("MH_MAX_SAYINGS"))
    chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == total, '4: every phrase should be listed (%d)' % total)
    # stays open after re-render and reload
    ev("renderSavedPromptsManagerList('')"); chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == total, '5: re-render reset the group')
    ev("closeSavedPromptsManager()"); ev("openSavedPromptsManager('quickPrompt')"); pg.wait_for_timeout(300)
    chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == total, '6: reopening reset the group')
    # search
    ev("document.getElementById('savedPromptsSearch').value='water'; filterSavedPromptsManager('water')"); pg.wait_for_timeout(300)
    rows = ev("[...document.querySelectorAll('#mhSayGroup .mh-say-row')].map(e=>e.innerText.replace(/\\s+/g,' '))")
    chk(len(rows) == 2 and all('water' in r.lower() for r in rows), '7: search should keep only the water phrases: %s' % rows)
    ev("document.getElementById('savedPromptsSearch').value='zzzzqq'; filterSavedPromptsManager('zzzzqq')"); pg.wait_for_timeout(300)
    chk(ev("!document.getElementById('mhSayGroup')"), '8: no matching phrase should hide the group')
    ev("document.getElementById('savedPromptsSearch').value=''; filterSavedPromptsManager('')"); pg.wait_for_timeout(300)
    # run
    ev("document.querySelector('#mhSayGroup .mh-say-row button').click()"); pg.wait_for_timeout(900)
    chk(ev("getComputedStyle(document.getElementById('savedPromptsManagerModal')).display") == 'none', '9: manager should close on Run')
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") != 'none' or ev("document.querySelector('#mainTabRow .tab.active').id") == 'maintab-insights', '10: Run did not say the phrase to Max (sheet open or screen changed)')
    chk(ev("JSON.stringify(loadSavedPrompts())") == j0, '11: saved prompts changed')
    pg.reload(); pg.wait_for_timeout(3000)
    ev("switchTab('log', document.getElementById('maintab-log')); openSavedPromptsManager('quickPrompt')"); pg.wait_for_timeout(400)
    chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == total, '12: open state lost on reload')
    ev("document.querySelector('#mhSayGroup > div').click()"); chk(ev("document.querySelectorAll('#mhSayGroup .mh-say-row').length") == 0, '13: tapping again should collapse')
    # app-wide search
    ev("closeSavedPromptsManager(); openSiteSearch(); filterSiteSearch('talk to max')"); pg.wait_for_timeout(300)
    chk('Talk to Max' in ev("document.getElementById('siteSearchResults').innerText"), '14: search "talk to max" has no Max row')
    ev("document.querySelector('#siteSearchResults [onclick*=mhMaxOpen]').click()"); pg.wait_for_timeout(500)
    chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") != 'none', '15: Talk to Max row did not open the sheet')
    ev("mhMaxClose(); openSiteSearch(); filterSiteSearch('water card')"); pg.wait_for_timeout(300)
    chk(ev("document.querySelectorAll('#siteSearchResults [onclick*=mhSayRun]').length") == 2, '16: "water card" should find the two water-card phrases')
    ev("document.querySelector('#siteSearchResults [onclick*=mhSayRun]').click()"); pg.wait_for_timeout(700)
    chk(ev("getComputedStyle(document.getElementById('siteSearchModal')).display") == 'none' and ev("document.getElementById('mhMaxOut').innerText.length") > 0, '17: search phrase did not run in Max')
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
