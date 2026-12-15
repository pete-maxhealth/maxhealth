"""Persona 736 (v3.10.1795): a report profile can add a written summary. The wizard's last step has the Yes/No choice and offers "Which day?" for fortnightly and monthly too (the report-due reminder uses that day); with Yes the shared report text starts with the system summary (days logged, averages, targets, 'nothing is estimated'); with No it does not; no logged days says so; German text."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
    ev("switchTab('settings', document.getElementById('maintab-settings')); switchSubTab('settings','manage')"); pg.wait_for_timeout(300)
    ev("openReportProfileWizard(); window._reportWizardDraft.schedule.frequency='fortnightly'; reportWizardGoto(6)"); pg.wait_for_timeout(300)
    t = ev("document.getElementById('reportWizardScroll').innerText")
    chk('Which day?' in t, f'fortnightly should ask which day: {t[:200]!r}')
    chk('Add a written summary at the top?' in t and 'Yes' in t, 'summary choice missing from the last step')
    ev("window._reportWizardDraft.schedule.frequency='monthly'; renderReportWizardStep()"); chk('Which day?' in ev("document.getElementById('reportWizardScroll').innerText"), 'monthly should ask which day')
    ev("window._reportWizardDraft.schedule.frequency='none'; renderReportWizardStep()"); chk('Which day?' not in ev("document.getElementById('reportWizardScroll').innerText"), "'none' must not ask which day")
    ev("window._reportWizardDraft.includeSummary=true; renderReportWizardStep()"); chk(ev("window._reportWizardDraft.includeSummary") is True, 'Yes not kept')
    ev("closeReportProfileWizard()")
    # summary text, from real logged days
    ev("state.history = state.history || []; (function(){ const d = new Date(); const s = n => { const x = new Date(d); x.setDate(x.getDate() - n); return String(x.getDate()).padStart(2,'0') + '/' + String(x.getMonth()+1).padStart(2,'0') + '/' + String(x.getFullYear()).slice(2); }; state.history = [1,2,3].map(n => ({ date: s(n), log: [{name:'Egg', kcal: 100*n, protein: 10, carbs: 2, fat: 5, qty: 1, grams: 50}], totals: { kcal: 1000 + n*100, protein: 80 + n, carbs: 20, fat: 60 } })); })()")
    lines = ev("mhProfileSummaryLines({schedule:{frequency:'weekly'}})")
    chk(lines and 'Summary of the last 7 days' in lines[0] and '3 of 7 days logged' in lines[1] and 'Average per logged day: 1200 kcal' in lines[2] and 'Nothing is estimated' in lines[-1], f'summary lines {lines}')
    ev("state.history = []"); l2 = ev("mhProfileSummaryLines({schedule:{frequency:'monthly'}})"); chk('last 30 days' in l2[0] and 'No days were logged' in l2[1], f'empty summary {l2}')
    # shared text with and without
    ev("state.history = [1].map(n => { const x = new Date(); x.setDate(x.getDate() - 1); return { date: String(x.getDate()).padStart(2,'0') + '/' + String(x.getMonth()+1).padStart(2,'0') + '/' + String(x.getFullYear()).slice(2), log: [{name:'Egg', kcal: 300, protein: 20, carbs: 3, fat: 10, qty: 1, grams: 50}], totals: { kcal: 300, protein: 20, carbs: 3, fat: 10 } }; })")
    ev("window.__shared = null; navigator.canShare = () => true; navigator.share = async o => { window.__shared = o; }")
    ev("saveTreatmentDefs([{id:'t1',name:'Acupuncture',active:true}])")
    anchor = ev("(mhAnchorDefs()[0] || loadTreatmentDefs()[0] || {}).id"); chk(bool(anchor), 'no treatment or tag available in the demo')
    for yes in (True, False):
        ev("saveReportProfiles([{id:'rptprof_9', name:'Dr Lee', orgName:'', orgColor:'#336699', treatmentId:'%s', metrics:['weight'], includeSymptoms:false, symptomIds:[], includeSummary:%s, schedule:{frequency:'weekly',dayOfWeek:1}, lastSent:null}])" % (anchor, 'true' if yes else 'false'))
        ev("window.__shared = null; generateProfileReport('rptprof_9')"); pg.wait_for_timeout(1500)
        sh = ev("window.__shared && window.__shared.text")
        if sh is None: chk(False, f'nothing shared (yes={yes}) toast={ev("(document.getElementById(\"toast\")||{innerText:\"\"}).innerText")!r}'); continue
        chk(('Summary of the last 7 days' in sh) == yes, f'summary presence wrong for includeSummary={yes}: {sh[:200]!r}')
    de = json.load(open('lang/de.json')); pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
    chk('Zusammenfassung' in ev("mhLangF('Summary of the last {0} days', 7)"), 'German text')
    chk(not errs, f'page errors: {errs[:3]}')
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
