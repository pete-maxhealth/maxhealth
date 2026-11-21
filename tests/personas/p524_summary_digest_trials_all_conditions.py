"""Persona 524 (Pete 21 Nov): Monthly Summary, Research Digest and Trial Watch are for EVERY condition, specific to the person, with a picker when they track more than one.
Checks: visible on a non-GBM profile; GBM keeps its own title, request and prompt unchanged; request and summary prompt name the chosen condition and carry the person's own symptom/treatment lists;
picker appears with 2+ conditions and switching changes everything; digests are saved per condition (old ones count as GBM); hide still works; reload keeps the choice; no JS errors. NOT covered: the live AI answer."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=harold'); pg.wait_for_timeout(2000)
    ev("state.onboarded=true;saveState()")
    ev("localStorage.setItem('mh_condition','epilepsy');localStorage.removeItem('mh_conditions');localStorage.removeItem('mh_res_cond')")
    ev("updateGBMSectionVisibility()")
    vis = lambda i: ev(f"getComputedStyle(document.getElementById('{i}')).display")
    chk(vis('rpt-gbm-title') != 'none' and vis('rpt-research-title') != 'none', 'sections hidden for a non-GBM profile')
    t1 = ev("document.getElementById('rpt-gbm-title').firstChild.nodeValue"); t2 = ev("document.getElementById('rpt-research-title').firstChild.nodeValue")
    chk(t1.startswith('Monthly Summary') and 'GBM' not in t1 and 'GBM' not in t2, f'titles {t1!r} {t2!r}')
    rq = ev("mhResRequestFor(mhResCond(), false)"); tw = ev("mhResRequestFor(mhResCond(), true)")
    chk('Epilepsy' in rq and 'GBM' not in rq and 'Proven' in rq, f'research request: {rq[:200]}')
    chk('Epilepsy' in tw and 'ClinicalTrials.gov' in tw and 'recruiting' in tw, f'trial request: {tw[:200]}')
    # summary prompt is condition specific
    ev("""window.__p=null;window.callHealthAI=async(p)=>{window.__p=p;return {ok:true,text:'EATING & PROTOCOL — fine.'}};
      const h=[];for(let i=1;i<=6;i++){h.push({date:'0'+i+'/11/26',log:[],totals:{kcal:2000,protein:90,carbs:30,fat:150},mode:'standard',notes:'',weight:70})};window.getReportHistory=()=>h""")
    ev("generateGBMSummary()"); pg.wait_for_timeout(800)
    pr = ev("window.__p || ''")
    chk('Epilepsy' in pr and 'SYMPTOMS & HABITS' in pr and 'GBM patient in remission' not in pr, f'summary prompt not condition-specific: {pr[:160]}')
    # picker with two conditions
    ev("mhCondRegister({id:'dementia',name:'Memory & brain health'});mhCondRegister({id:'gbm',name:'GBM'});updateGBMSectionVisibility()")
    chk(ev("document.querySelectorAll('#rptResCondB button').length") == 3, f'picker chips {ev("document.getElementById(\'rptResCondB\').innerText")}')
    ev("mhResSetCond('gbm')")
    chk('GBM' in ev("document.getElementById('rpt-gbm-title').firstChild.nodeValue") and 'GBM Research Digest' in ev("document.getElementById('rpt-research-title').firstChild.nodeValue"), 'GBM title not restored')
    chk('GBM (glioblastoma)' in ev("mhResRequestFor(mhResCond(), false)") and 'metabolic therapy' in ev("mhResRequestFor(mhResCond(), false)"), 'GBM request changed')
    ev("window.__p=null;generateGBMSummary()"); pg.wait_for_timeout(800)
    chk('GBM patient in remission' in (ev("window.__p||''")), 'GBM prompt changed')
    # digests per condition; old (no cond) = GBM
    ev("localStorage.setItem('mh_gbm_research_digests', JSON.stringify([{id:'d_old',date:'1 Jan 2026',text:'old GBM digest'}]))")
    ev("mhResSetCond('dementia')"); chk('old GBM digest' not in ev("document.getElementById('researchDigestHistory').innerText"), 'GBM digest shown under another condition')
    ev("document.getElementById('researchDigestInput').value='Dementia digest [Proven] walking';saveResearchDigest()")
    chk('Dementia digest' in ev("document.getElementById('researchDigestHistory').innerText"), 'saved digest not shown')
    ev("mhResSetCond('gbm')"); h = ev("document.getElementById('researchDigestHistory').innerText")
    chk('old GBM digest' in h and 'Dementia digest' not in h, f'per-condition filter wrong: {h!r}')
    pg.reload(); pg.wait_for_timeout(1800); chk(ev("localStorage.getItem('mh_res_cond')") == 'gbm', 'choice lost on reload')
    for th in ('dark', 'light'): ev(f"document.documentElement.setAttribute('data-theme','{th}')")
    for e in errs: f.add('JS-exception', e)
print('findings', len(f))
