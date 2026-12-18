"""Clip (18 Dec 2026): Chemotherapy side effects, appetite and energy (Colin demo persona, sample data only). Taps only, no typing.
Output /home/claude/voice/clip/out_chemo_symptoms/c_chemo_symptoms.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Mid-way through chemotherapy, appetite and energy can swing from day to day. Colin keeps a short daily check-in, so he has more than a memory to take to his oncology team.",
 "Nausea, loss of appetite, fatigue, numb fingers and toes. One to five, one tap each. No typing, so it is quick even on a bad day.",
 "Over the weeks the scores become a trend. Which days were worst, and whether they are easing, in a chart, not a guess.",
 "His blood results can sit alongside, from the lab panel, so liver and kidney figures sit with how he felt.",
 "Before the appointment, a report he can open on his phone or share, with only what he chooses. Sample data shown. Not medical advice. It is a record to help the conversation with his care team.",
]
def setup(h):
    h.page.evaluate("""(function(){ try{ var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo); var ov=document.getElementById('mhBadgeOverlay'); if(ov) ov.remove(); }catch(e){}
      try{ _mmSelectedMetrics=[]; _mmExpandedGroups=null; }catch(e){} })()""")
    h.wait(0.8)
def s0(h):
    h.tap('#maintab-today', 0.9)
    h.page.evaluate("document.getElementById('symptomTrackerContent').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(4.0)
def s1(h):
    for i in range(4): h.tap('#symptomTrackerContent [onclick]:text-is("%d") >> nth=%d' % (3 if i < 2 else 4, i), 0.9)
    h.wait(2.0)
def s2(h):
    h.tap('#maintab-insights', 0.9); h.tap('#insightstab-trends', 1.2)
    h.page.evaluate("document.getElementById('trends-compare-metrics').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.0)
    h.tap('#trends-compare-metrics', 2.5)
    h.tap("button[onclick=\"toggleMMGroup('Symptoms')\"]", 1.2)
    h.page.evaluate("var b=[...document.querySelectorAll('[onclick^=\"toggleMMMetric\"]')].filter(x=>/nausea|fatigue|appetite/i.test(x.innerText)); window._sy=b; b.slice(0,2).forEach(x=>x.click())"); h.wait(2.0)
    h.page.evaluate("var c=document.getElementById('mmChart')||document.querySelector('#multiMetricOverlay canvas'); c&&c.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.5)
def s3(h):
    h.page.evaluate("closeMultiMetricOverlay()"); h.wait(1.0)
    h.tap('#insightstab-reports', 1.5)
    h.page.evaluate("var e=[...document.querySelectorAll('#view-insights *')].find(x=>/lab/i.test(x.textContent)&&x.children.length<2&&x.textContent.length<60); e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(4.0)
def s4(h):
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 0.8)
    h.page.evaluate("var w=document.getElementById('set-carer-wrap'); if(w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')")
    h.page.evaluate("document.getElementById('title-set-carer').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.5)
    h.tap('#shareRoles >> text=Clinician', 1.5); h.tap('button:has-text("GENERATE CARER VIEW LINK")', 2.0); h.tap('#carerPreviewBtn', 4.0)
run_clip('chemo_symptoms', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=colin', setup=setup, trim_lead=True)
