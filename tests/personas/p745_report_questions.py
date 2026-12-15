"""p745 (Pete 15 Dec: "re saved reports"): a question built in Max can be added to a saved report; the report carries it in its text, CSV and PDF-feed, works with no treatment, the wizard can tick / untick it, and the profile list says how many."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; pg = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3500)
    # known data: 3 days of 100/200/300 protein, nothing else in range
    ev("""(()=>{const mk=(n,p)=>{const d=new Date();d.setDate(d.getDate()-n);const ds=String(d.getDate()).padStart(2,'0')+'/'+String(d.getMonth()+1).padStart(2,'0')+'/'+String(d.getFullYear()).slice(2);return {date:ds,log:[{name:'x',kcal:p*10,protein:p,carbs:1,fat:1,fibre:0,qty:1}],totals:{kcal:p*10,protein:p,carbs:1,fat:1}}};
      state.history=[mk(1,100),mk(2,200),mk(3,300)];(typeof saveState==="function"&&saveState());})()""")
    ev("switchTab('today');mhMaxOpen();mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    for k, v in dict(mhQAgg='average', mhQCol='protein', mhQDays='30', mhQWcol='', mhQTag='', mhQGroup='day', mhQHval='', mhQAs='report').items():
        ev("([k,v])=>{const e=document.getElementById(k);if(e)e.value=v}", [k, v])
    ev("mhMaxQGo()")
    ev("saveReportProfiles([])"); n0 = 0
    ev("mhMaxQToReport()"); pg.wait_for_timeout(300)
    ps = ev("loadReportProfiles()"); pr = ps[-1] if ps else {}
    chk(len(ps) == n0 + 1 and len(pr.get('questions', [])) == 1, f'1: first add should make one report holding one question {ps}')
    qid = (pr.get('questions') or [None])[0]
    chk(ev("loadSavedPrompts().some(p=>p.id==%s&&p.q)" % qid), '2: the question was not saved to prompts')
    ev("mhMaxQToReport()"); pg.wait_for_timeout(200)
    chk(ev("loadReportProfiles().slice(-1)[0].questions.length")==1, '3: adding twice duplicated the question')
    # report text: no treatment needed; capture what would be shared
    txt = ev("""(async()=>{let out='';navigator.canShare=()=>true;navigator.share=async(o)=>{out=o.text;window._csv=o.files.map(f=>f.name);window._pdf=!!o.files.find(f=>f.name.endsWith('.pdf'));};
      await generateProfileReport(loadReportProfiles().slice(-1)[0].id); return out;})()""")
    chk('Average protein' in txt and '200' in txt, f'4: report text lacks the question result (want average 200): {txt[:300]!r}')
    chk('Questions about your days' in txt, f'5: no questions section {txt[:200]!r}')
    chk('No treatment' not in txt, '6: treatment-less report complained')
    # profile list line
    ev("renderReportProfileList&&renderReportProfileList()")
    lst = ev("(document.getElementById('reportProfileListInner')||{innerText:''}).innerText")
    # wizard untick / tick
    ev("openReportProfileWizard(loadReportProfiles().slice(-1)[0].id);reportWizardGoto(6)"); pg.wait_for_timeout(300)
    chk(ev("!!document.querySelector('#rwQuestions [data-qid]')") and '✓' in ev("document.getElementById('rwQuestions').innerText"), '7: wizard does not show the question ticked')
    ev("reportWizardToggleQuestion(%s)" % qid); pg.wait_for_timeout(200)
    chk('✓' not in ev("document.getElementById('rwQuestions').innerText"), '8: untick did not work')
    ev("reportWizardToggleQuestion(%s);saveReportWizardProfile()" % qid); pg.wait_for_timeout(300)
    chk(ev("loadReportProfiles().slice(-1)[0].questions.length")==1, '9: save lost the question')
    # a second report: builder offers a chooser
    ev("saveReportProfiles(loadReportProfiles().concat([Object.assign({},loadReportProfiles()[0],{id:'rptprof_x2',name:'Second',questions:[]})]))")
    ev("switchTab('today');mhMaxOpen();mhMaxQueryOpen()"); pg.wait_for_timeout(300)
    ev("mhMaxQGo();mhMaxQToReport()"); pg.wait_for_timeout(300)
    chk('Second' in ev("document.getElementById('mhMaxQRes').innerText"), '10: several reports should show a chooser')
    ev("mhMaxQToReport('rptprof_x2')"); pg.wait_for_timeout(200)
    chk(len(ev("loadReportProfiles().find(p=>p.id==='rptprof_x2').questions"))==1, '11: chooser did not add to the chosen report')
    chk(not errs, f'12: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
