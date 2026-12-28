"""Persona 801 (27 Dec 2026, Pete): Occasion and Holiday have From and To dates, Targets (Usual, Relaxed, Ignore), pause badges, leave out of weight check. Tags only record. Standard ends it with Undo. Past tag-only days can be put back.
NOT covered: a real midnight rollover."""
import sys, datetime as D; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
fails = []; chk = lambda ok, m: None if ok else fails.append(m)
t = D.date.today(); iso = lambda n: (t + D.timedelta(days=n)).isoformat()
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("mhSocialSave([]); setDayMode('standard',true); updateDashboard()")
    std = ev("getTargets().standard.carbs"); relaxed = ev("getTargets().occasion.carbs")
    mode = lambda: ev("state.dayMode")
    tap = lambda m: (ev("m=>setDayModeAndTogglePicker(m)", m), pg.wait_for_timeout(250))
    # tags only record
    ev("toggleOccasionTag('Treatment')"); chk(mode() == 'standard', '1 a tag changed the day type: ' + mode())
    tap('occasion')
    chk(mode() == 'occasion' and pg.is_visible('#planFrom') and pg.input_value('#planFrom') == iso(0) == pg.input_value('#planTo'), '2 panel/dates')
    chk(pg.is_checked('#planPause') and pg.is_checked('#planWeigh') and ev("document.getElementById('planT_relaxed').getAttribute('aria-pressed')") == 'true', '3 defaults')
    pg.fill('#planCarbs', '90'); pg.dispatch_event('#planCarbs', 'change'); chk(ev("getTargets().occasion.carbs") == 90, '4 relaxed figure')
    pg.click('#planT_usual'); chk(ev("getTargets().occasion.carbs") == std, '5 usual: ' + str(ev("getTargets().occasion.carbs")))
    pg.click('#planT_ignore'); pg.wait_for_timeout(300)
    chk(pg.is_disabled('#planPause') and pg.is_checked('#planPause'), '6 ignore pauses')
    chk('IGNORED' in ev("document.getElementById('ketosisBadge').textContent") and ev("document.body.classList.contains('mh-notargets')"), '7 Today still judges')
    chk(ev("mhDayPaused() && mhDayIgnored()"), '8 helpers')
    ev("document.getElementById('dayPlan').scrollIntoView({block:'center'})"); pg.screenshot(path='/tmp/p801_dark.png')
    # back-date: past days marked, streak freezes rather than breaks
    ev("""()=>{const d=n=>{const x=new Date(); x.setDate(x.getDate()-n); return String(x.getDate()).padStart(2,'0')+'/'+String(x.getMonth()+1).padStart(2,'0')+'/'+String(x.getFullYear()).slice(2)};
      state.history=[1,2,3,4,5].map(n=>({date:d(n),totals:{kcal:2000,protein:150,carbs:n<3?400:10,fat:100},mode:'standard',notes:'',log:[]})); state.todayLog=[]; saveState()}""")
    ev("mhPlanSet('targets','relaxed'); mhPlanSet('carbs','60')")
    before = ev("calcKetosisStreak()")
    ev("v=>mhPlanSet('start',v)", iso(-2)); pg.wait_for_timeout(300)
    chk(ev("state.history.filter(d=>d.mode==='occasion').length") == 2, '9 past days not marked')
    after = ev("calcKetosisStreak()"); chk(before == 0 and after == 3, f'10 streak should freeze over paused days: before {before} after {after}')
    ev("mhPlanSet('pause',false)"); chk(ev("calcKetosisStreak()") == 1, '11 unpaused over-days should break it')
    # weight check, reload
    chk(ev("mhSocialCovers(new Date())"), '12 weigh'); ev("mhPlanSet('noWeigh',false)"); chk(not ev("mhSocialCovers(new Date())"), '13 noWeigh off')
    # standard ends it, undo brings it back
    tap('standard'); chk(mode() == 'standard' and ev("!mhSocialActive()"), '14 standard did not end it')
    pg.get_by_text('Undo', exact=True).first.click(); pg.wait_for_timeout(300); chk(ev("!!mhSocialActive()") and mode() == 'occasion', '15 undo')
    # future dates: planned, today back to standard
    ev("mhSocialSave([]); state.history=[]; setDayMode('standard',true)"); tap('holiday')
    ev("v=>mhPlanSet('end',v)", iso(12)); ev("v=>mhPlanSet('start',v)", iso(10)); pg.wait_for_timeout(300)
    chk(mode() == 'standard' and 'Coming up' in ev("document.getElementById('dayPlan').innerText") and not pg.is_visible('#planFrom'), '16 future: ' + mode())
    # overlap refused
    tap('occasion'); ev("v=>mhPlanSet('end',v)", iso(11)); chk(ev("mhSocialActive().end") == iso(0), '17 overlap accepted')
    # old entry from the Social mode form keeps behaving
    ev("a=>{mhSocialSave([{id:'o1',name:'Wedding',type:'occasion',start:a,end:a,carbs:110}]); localStorage.removeItem('mh_social_day'); setDayMode('standard',true); mhSocialSync(); mhDayPlanRender(); updateDashboard()}", iso(0))
    chk(mode() == 'occasion' and ev("getTargets().occasion.carbs") == 110 and not ev("mhDayPaused()") and ev("mhSocialCovers(new Date())"), '18 old entry')
    # tag-only past days
    ev("mhSocialSave([]); state.history=[{date:'01/12/26',mode:'occasion',notes:'Treatment',totals:{kcal:1,protein:0,carbs:0,fat:0},log:[]}]; saveState(); switchTabById('me'); mhSocialRenderList()")
    pg.wait_for_timeout(300); chk(ev("!!document.getElementById('tagDays')"), '19 review list missing')
    ev("document.querySelector('.tagday-pick').checked=true; mhTagDaysRevert()"); chk(ev("state.history[0].mode") == 'standard', '20 revert')
    pg.get_by_text('Undo', exact=True).first.click(); chk(ev("state.history[0].mode") == 'occasion', '21 revert undo')
    ev("switchTabById('today'); mhSocialSave([]); setDayMode('standard',true)"); tap('occasion'); ev("document.documentElement.setAttribute('data-theme','light'); localStorage.setItem('mh_theme','light'); if(typeof applyTheme==='function')applyTheme('light')")
    ev("document.getElementById('dayPlan').scrollIntoView({block:'center'})"); pg.wait_for_timeout(800); pg.screenshot(path='/tmp/p801_light.png')
    chk(pg.locator('#dayPlan .help-slot').count() == 0 and pg.locator('#help-dayplan').count() == 1, '22 help ? missing')
    chk(not errs, 'page errors: ' + str(errs[:3]))
    b.close()
print('findings', len(fails)); [print(x) for x in fails]; sys.exit(1 if fails else 0)
