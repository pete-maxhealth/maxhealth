"""Clip (18 Dec 2026): Treatment days and recovery days (Maria demo persona, GBM, sample data only). Taps only, no typing.
Scenes: Today treatment card and symptom taps, Reports > Treatment view (treatment v standard days), Compare Metrics (weight, carbs, symptoms), share a report for the care team.
Output /home/claude/voice/clip/out_treatment_days/c_treatment_days.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Treatment changes how you eat and how you feel, and it helps to see that written down. Maria is in remission and follows a low carb plan. On Today, the Treatment card is where a session is logged, a chemotherapy infusion, say, in one tap.",
 "Underneath, How are you today. Nausea, fatigue, numb hands and feet, each one a tap from one to five. Nothing to type.",
 "Then in Insights, open Reports and choose Treatment. Her treatment days sit beside her standard days, with calories, protein, carbs and weight side by side.",
 "The cycles are found from her own tags, so you can see what a cycle did to her eating, and what the recovery days looked like.",
 "Compare Metrics puts her weight, her carbs and her symptoms on one chart, to see what moves together. It shows patterns. It does not say why.",
 "When the appointment comes, a report for her care team, and a preview of exactly what they will see. Nothing is shared unless she chooses. It is a record to talk it through, not a treatment. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("""(function(){ try{ var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo); var ov=document.getElementById('mhBadgeOverlay'); if(ov) ov.remove(); }catch(e){}
      try{ _mmSelectedMetrics=[]; _mmExpandedGroups=null; }catch(e){} })()""")
    h.wait(0.8)
def s0(h):
    h.tap('#maintab-today', 0.9)
    h.page.evaluate("document.getElementById('treatmentTodayContent').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(4.0)
def s1(h):
    h.page.evaluate("document.getElementById('symptomTrackerContent').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.5)
    h.tap('#symptomTrackerContent [onclick]:text-is("4") >> nth=0', 1.0); h.tap('#symptomTrackerContent [onclick]:text-is("4") >> nth=1', 1.0); h.wait(1.5)
def s2(h):
    h.tap('#maintab-insights', 0.9); h.tap('#insightstab-reports', 1.5)
    h.tap('[onclick*="mhTogglePills"] >> visible=true', 0.9); h.tap('[onclick*="mhTopicSet(\'reports\',\'treat\')"] >> visible=true', 2.5)
    h.page.evaluate("document.getElementById('title-rpt-treatment').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(3.5)
def s3(h):
    h.page.evaluate("var e=document.getElementById('treatment-cycles-info'); e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
    h.page.evaluate("var e=document.getElementById('treatment-days-list'); e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s4(h):
    h.tap('#insightstab-trends', 0.6)
    h.page.evaluate("document.getElementById('trends-compare-metrics').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(0.5)
    h.tap('#trends-compare-metrics', 1.2)
    h.tap("button[onclick=\"toggleMMGroup('Body Composition')\"]", 0.6); h.tap("button[onclick=\"toggleMMMetric('weight')\"]", 0.8)
    h.tap("button[onclick=\"toggleMMGroup('Nutrition')\"]", 0.6); h.tap("button[onclick=\"toggleMMMetric('carbs')\"]", 0.9)
    h.page.evaluate("var c=document.getElementById('mmChart')||document.querySelector('#multiMetricOverlay canvas'); c&&c.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s5(h):
    h.page.evaluate("closeMultiMetricOverlay()"); h.wait(1.0)
    h.tap('#maintab-settings', 0.8); h.tap('#settingstab-manage', 0.8)
    h.page.evaluate("var w=document.getElementById('set-carer-wrap'); if(w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')")
    h.page.evaluate("document.getElementById('title-set-carer').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.5)
    h.tap('#shareRoles >> text=Oncology team', 1.5)
    h.tap('button:has-text("GENERATE CARER VIEW LINK")', 2.0); h.tap('#carerPreviewBtn', 4.5)
run_clip('treatment_days', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=maria', setup=setup, trim_lead=True)
