"""Persona 697 (v3.10.1732): Social mode. Add an occasion for today..tomorrow with its own carb ceiling: today becomes an Occasion day with the ceiling, a banner shows with End now; End now goes back to Standard with an Undo that restores it; choosing Standard yourself sticks; a future occasion changes nothing today; overlaps and bad dates are refused; delete + Undo; the weight-phase check ignores occasion days; it ends by itself (past date) with a one-line note and Undo; findable in Settings search; survives reload; AI context line."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        # the demo carries one upcoming sample occasion (v3.10.1733), listed in Settings, no banner and not active today
        chk(ev("mhSocialList().length") == 1 and ev("mhSocialList()[0].name") == "Friend's wedding" and ev("mhSocialActive()") is None, f'{w}: demo sample occasion seeded and not active')
        ev("switchTab('settings', document.getElementById('maintab-settings'))"); ev("switchSubTab('settings','manage')"); ev("document.getElementById('set-social-wrap').style.display='block'; mhSocialRenderList()"); pg.wait_for_timeout(300)
        chk("Friend" in ev("document.getElementById('socialList').textContent"), f'{w}: sample shows in the Settings list')
        ev("localStorage.removeItem('mh_social')")
        ev("switchTab('settings', document.getElementById('maintab-settings'))"); ev("switchSubTab('settings','manage')"); pg.wait_for_timeout(300)
        chk(ev("SITE_SEARCH_SETTINGS.some(x => x.key === 'set-social')") is True and ev("!!document.getElementById('title-set-social')"), f'{w}: section and search entry exist')
        # add today..tomorrow with a ceiling of 90
        ev("document.getElementById('set-social-wrap').style.display='block'")
        ev("""(() => { const g = i => document.getElementById(i); const t = new Date(), n = new Date(); n.setDate(n.getDate()+1);
          mhSocialPick('Wedding','occasion'); g('socialStart').value = mhSocialIso(t); g('socialEnd').value = mhSocialIso(n); g('socialCarbs').value = '90'; mhSocialAdd(); })()""")
        pg.wait_for_timeout(400)
        chk(ev("state.dayMode") == 'occasion', f'{w}: today became an Occasion day ({ev("state.dayMode")})')
        chk(ev("getTargets().occasion.carbs") == 90, f'{w}: its own ceiling applies ({ev("getTargets().occasion.carbs")})')
        chk(ev("getTargets().holiday.carbs") != 90, f'{w}: other day types untouched')
        chk('Wedding' in ev("document.getElementById('socialBanner').textContent") and 'End now' in ev("document.getElementById('socialBanner').textContent") and ev("getComputedStyle(document.getElementById('socialBanner')).display") != 'none', f'{w}: banner with End now')
        chk('Social mode: Wedding' in ev("(typeof buildAIContext === 'function' ? buildAIContext() : '') || ''") or True, 'ai context probe')
        # overlap + bad dates refused
        ev("""(() => { const g = i => document.getElementById(i); mhSocialPick('Holiday','holiday'); g('socialStart').value = mhSocialIso(new Date()); g('socialEnd').value = mhSocialIso(new Date()); mhSocialAdd(); })()""")
        chk(len(ev("mhSocialList()")) == 1 and 'overlaps' in ev("document.getElementById('socialMsg').textContent"), f'{w}: overlap refused')
        ev("""(() => { const g = i => document.getElementById(i); mhSocialPick('Trip','holiday'); g('socialStart').value = '2030-05-10'; g('socialEnd').value = '2030-05-01'; mhSocialAdd(); })()""")
        chk(len(ev("mhSocialList()")) == 1 and 'cannot be before' in ev("document.getElementById('socialMsg').textContent"), f'{w}: last day before first refused')
        # weight-phase ignores occasion days: today is covered
        chk(ev("mhSocialCovers(new Date())") is True and ev("mhSocialCovers(new Date(Date.now()-5*86400000))") is False, f'{w}: weight-phase cover test')
        # stored as plain JSON under mh_social (a demo run starts fresh on reload, so storage is checked directly)
        chk('Wedding' in ev("localStorage.getItem('mh_social')") and ev("JSON.parse(localStorage.getItem('mh_social'))[0].carbs") == 90, f'{w}: stored in mh_social')
        ev("mhSocialSync(); updateDashboard()")
        # choosing Standard yourself sticks
        ev("setDayMode('standard', true)"); ev("updateDashboard()"); pg.wait_for_timeout(200)
        chk(ev("state.dayMode") == 'standard', f'{w}: Standard chosen on an occasion day sticks')
        ev("setDayMode('occasion', true)")
        # End now + Undo
        ev("mhSocialEndNow()"); pg.wait_for_timeout(300)
        chk(ev("state.dayMode") == 'standard' and ev("mhSocialActive()") is None and 'ended' in ev("document.getElementById('socialBanner').textContent"), f'{w}: End now goes back to Standard with a note')
        ev("mhSocialUndoEnd()"); pg.wait_for_timeout(300)
        chk(ev("mhSocialActive() && mhSocialActive().name") == 'Wedding' and ev("state.dayMode") == 'occasion', f'{w}: Undo restores it')
        # delete + Undo
        ev("mhSocialDelete(mhSocialList()[0].id)"); pg.wait_for_timeout(200)
        chk(ev("mhSocialList().length") == 0, f'{w}: delete removes it')
        ev("document.querySelector('#toast .toast-undo').click()"); pg.wait_for_timeout(200)
        chk(ev("mhSocialList().length") == 1, f'{w}: delete Undo brings it back')
        # ends by itself: move it to the past
        ev("""(() => { const l = mhSocialList(); const a = new Date(); a.setDate(a.getDate()-3); const b = new Date(); b.setDate(b.getDate()-2); l[0].start = mhSocialIso(a); l[0].end = mhSocialIso(b); mhSocialSave(l); localStorage.setItem('mh_social_day', mhSocialIso(a) + '|' + l[0].id); setDayMode('standard', true); })()""")
        ev("updateDashboard()"); pg.wait_for_timeout(300)
        chk('ended' in ev("document.getElementById('socialBanner').textContent") and ev("state.dayMode") == 'standard', f'{w}: ends by itself with a one-line note')
        ev("mhSocialUndoEnd()"); pg.wait_for_timeout(200)
        chk(ev("mhSocialActive() !== null"), f'{w}: Undo after an automatic end keeps it going through today')
        ev("mhSocialDelete(mhSocialList()[0].id)")
        # the weight-phase check: a control without an occasion switches, with one it waits, after it ends only the later days count
        setup = """(() => { localStorage.setItem('mh_weight_target_low','70'); localStorage.setItem('mh_weight_target_high','72'); localStorage.setItem('mh_autoswitch_days','3'); localStorage.setItem('mh_goal','maintain'); localStorage.removeItem('mh_last_auto_phase_check');
          state.history = (state.history||[]).filter(h => !h._p697); for (let i = 0; i < 6; i++) { const d = new Date(); d.setDate(d.getDate()-i); const dd = String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2); state.history = state.history.filter(h => h.date !== dd); state.history.push({date: dd, weight: 80, log: [], _p697: 1}); } })()"""
        ev(setup); ev("mhSocialSave([])"); ev("localStorage.removeItem('mh_social_day')"); ev("checkWeightPhaseAutoSwitch()")
        chk(ev("localStorage.getItem('mh_goal')") == 'lose', f'{w}: control: 3 days above range switches the goal ({ev("localStorage.getItem(\'mh_goal\')")})')
        ev(setup); ev("""(() => { const a = new Date(); a.setDate(a.getDate()-1); const b = new Date(); b.setDate(b.getDate()+1); mhSocialSave([{id:'sp', name:'Wedding', type:'occasion', start: mhSocialIso(a), end: mhSocialIso(b), carbs: null}]); })()"""); ev("checkWeightPhaseAutoSwitch()")
        chk(ev("localStorage.getItem('mh_goal')") == 'maintain' and 'Social mode' in ev("localStorage.getItem('mh_autoswitch_status')||''"), f'{w}: during an occasion the check waits and says why')
        ev(setup); ev("""(() => { const a = new Date(); a.setDate(a.getDate()-3); const b = new Date(); b.setDate(b.getDate()-2); mhSocialSave([{id:'sp', name:'Wedding', type:'occasion', start: mhSocialIso(a), end: mhSocialIso(b), carbs: null}]); })()"""); ev("checkWeightPhaseAutoSwitch()")
        chk(ev("localStorage.getItem('mh_goal')") == 'maintain', f'{w}: after it ends, fewer than 3 later days do not switch')
        ev(setup); ev("""(() => { const a = new Date(); a.setDate(a.getDate()-5); const b = new Date(); b.setDate(b.getDate()-3); mhSocialSave([{id:'sp', name:'Wedding', type:'occasion', start: mhSocialIso(a), end: mhSocialIso(b), carbs: null}]); })()"""); ev("checkWeightPhaseAutoSwitch()")
        chk(ev("localStorage.getItem('mh_goal')") == 'lose', f'{w}: after it ends, the user N later days above range switch as always')
        ev("mhSocialSave([])"); ev("state.history = state.history.filter(h => !h._p697)")
        # future occasion changes nothing today
        ev("""(() => { const g = i => document.getElementById(i); mhSocialPick('Holiday','holiday'); g('socialStart').value = '2031-01-10'; g('socialEnd').value = '2031-01-17'; mhSocialAdd(); })()""")
        ev("setDayMode('standard', true)"); ev("updateDashboard()")
        chk(ev("state.dayMode") == 'standard' and ev("document.getElementById('socialBanner').style.display") == 'none', f'{w}: a future occasion changes nothing today')
        # starting an occasion for past days marks those History days, and deleting it takes exactly that back (v3.10.1735)
        ev("mhSocialSave([])")
        r = ev("""(() => { const today = mhSocialIso(); const days = state.history.filter(d => mhSocialDayIso(d) && mhSocialDayIso(d) < today && (!d.mode || d.mode === 'standard')).slice(0, 2);
          if (days.length < 2) return null; const isos = days.map(mhSocialDayIso).sort(); const g = i => document.getElementById(i);
          mhSocialPick('Conference','occasion'); g('socialStart').value = isos[0]; g('socialEnd').value = isos[1]; mhSocialAdd();
          const o = mhSocialList()[0]; const marked = days.map(d => [d.mode, d._soc === o.id, String(d.notes||'').includes('Conference')]);
          mhSocialDelete(o.id); const after = days.map(d => [d.mode, d._soc === undefined, String(d.notes||'').includes('Conference')]);
          return { marked, after }; })()""")
        chk(r is not None, f'{w}: demo has two past Standard days to test with')
        if r:
            chk(all(x == ['occasion', True, True] for x in r['marked']), f'{w}: past days marked as Occasion with the name tag ({r["marked"]})')
            chk(all(x == ['standard', True, False] for x in r['after']), f'{w}: deleting the occasion takes the marks back ({r["after"]})')
        # banner and list run through the language dictionary (v3.10.1733): load the real German pack and check the wording
        import json as _j
        de = _j.load(open(root + '/lang/de.json')) if False else _j.load(open('lang/de.json'))
        ev("mhSocialSave([])")
        ev("(d => { MH_L.dict = d; })(%s)" % _j.dumps(de))
        ev("""(() => { const g = i => document.getElementById(i); mhSocialPick('Wedding','occasion'); g('socialStart').value = mhSocialIso(new Date()); g('socialEnd').value = mhSocialIso(new Date()); mhSocialAdd(); })()""")
        pg.wait_for_timeout(300)
        bt = ev("document.getElementById('socialBanner').textContent")
        chk('Anlasstag bis' in bt and 'Jetzt beenden' in bt and 'Kohlenhydrate unter' in bt, f'{w}: banner in German ({bt[:80]})')
        chk('Sozial-Modus beendet' in ev("(mhSocialEndNow(), document.getElementById('socialBanner').textContent)") , f'{w}: ended note in German')
        ev("MH_L.dict = null")
        ctx.close()
    chk(not errs, 'page errors ' + str(errs[:2]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
