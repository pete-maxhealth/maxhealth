"""Clip (17 Dec 2026): Compare Metrics (Insights > Trends). Demo persona Alex, sample data only. Taps only, no typing.
Scenes: open it, pick weight and calories from the groups, calories as bars, steps as dots, scroll the chart and its reading.
Output /home/claude/voice/clip/out_compare_metrics/c_compare_metrics.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Wondering whether your weight really follows what you eat, or how you move? In Insights, open Trends, and tap Compare Metrics. It puts any of your numbers on one chart.",
 "The metrics sit in groups: body composition, exercise, nutrition, vitals and sleep, symptoms, lab results, and even single foods. Tap weight, then calories, and both lines appear together.",
 "Each one can be drawn the way that reads best. Calories as bars, so each day stands on its own.",
 "Add steps, and draw them as dots, so you see every single day without a line joining them up. Line, bar or dots, your choice, for every metric.",
 "Spot a pattern, then ask Max about it. Nothing to type, and your own data stays on your phone. Sample data shown. Not medical advice.",
]
def setup(h):
    h.page.evaluate("""(function(){ try{ var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo); var ov=document.getElementById('mhBadgeOverlay'); if(ov) ov.remove(); }catch(e){}
      try{ _mmSelectedMetrics=[]; _mmExpandedGroups=null; }catch(e){} switchTabById('chat'); })()""")
    h.wait(1.0)
def s0(h):
    h.tap('#maintab-insights', 0.9); h.tap('#insightstab-trends', 1.2)
    h.page.evaluate("document.getElementById('trends-compare-metrics').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.2)
    h.tap('#trends-compare-metrics', 3.0)
def s1(h):
    h.tap("button[onclick=\"toggleMMGroup('Body Composition')\"]", 1.2)
    h.tap("button[onclick=\"toggleMMMetric('weight')\"]", 1.8)
    h.tap("button[onclick=\"toggleMMGroup('Nutrition')\"]", 1.2)
    h.tap("button[onclick=\"toggleMMMetric('calories')\"]", 2.5)
    h.page.evaluate("var c=document.getElementById('mmChart')||document.querySelector('#multiMetricOverlay canvas'); c&&c.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3.0)
def s2(h):
    h.tap('.mh-chart-style-btn[data-metric-key="calories"][data-style="bar"]', 5.0)
def s3(h):
    h.tap("button[onclick=\"toggleMMGroup('Exercise')\"]", 1.2)
    h.tap("button[onclick=\"toggleMMMetric('steps')\"]", 2.0)
    h.tap('.mh-chart-style-btn[data-metric-key="steps"][data-style="point"]', 4.5)
def s4(h):
    h.page.evaluate("var s=document.getElementById('multiMetricScroll'); s&&s.scrollTo({top:s.scrollHeight,behavior:'smooth'})"); h.wait(5.0)
run_clip('compare_metrics', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
