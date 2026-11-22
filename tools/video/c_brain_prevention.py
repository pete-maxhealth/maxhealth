"""Clip: Memory and brain health, the lifestyle angle (Carol demo, prevention). Taps only. Alba. Output /home/claude/voice/clip/out_brain_prevention/c_brain_prevention.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Carol is fifty-four, and keeps her mind sharp on purpose. The same Memory and brain health pack works the other way round, for prevention and lifestyle.",
 "Her habits sit on Today: mind-active time, social time, a walk. One tap each.",
 "A quick score for the day, one to five. How was my memory, how was my focus. Still no typing.",
 "Over weeks, Insights lines her habits up against her scores, so she can see which ones go with her better days.",
 "Harold's story is the carer's angle. Carol's is the lifestyle one. Same app, same pack. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.evaluate("document.getElementById('treatmentCardBody').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.5)
def s1(h): h.tap('#treatmentCardBody button >> nth=0', 1.3); h.tap('#treatmentCardBody button >> nth=1', 1.3)
def s2(h):
    h.page.evaluate("document.querySelector('#symptomTrackerContent').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.2)
    h.tap('#symptomTrackerContent [onclick]:text-is("4")', 1.2)
def s3(h):
    h.page.click('#maintab-insights'); h.wait(0.8); h.page.click('#insightstab-trends'); h.wait(0.8)
    h.tap('#trends-compare-metrics', 1.2)
    h.tap("[onclick*=\"toggleMMGroup('Treatment')\"]", 1.0); h.tap('button[onclick*="toggleMMMetric"]:has-text("Mind-active")', 1.2)
    h.tap("[onclick*=\"toggleMMGroup('Symptoms')\"]", 1.0); h.tap('button[onclick*="toggleMMMetric"]:has-text("Trouble finding")', 1.2)
    h.page.evaluate("document.getElementById('mmChart').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3)
def s4(h): h.wait(3)
run_clip('brain_prevention', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=carol')
