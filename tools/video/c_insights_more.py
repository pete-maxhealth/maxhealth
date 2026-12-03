"""Clip (overnight batch, 3 Dec 2026): Insights extras - Weekly workouts, Patterns and routine, Weight vs protocol, Activity credit balance. Alex demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_insights_more/c_insights_more.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Insights is where your logging turns into answers. On Trends, Weekly workouts adds up your exercise minutes, week by week, so you can see whether the habit is holding.",
 "Patterns and routine looks for what goes with what. It shows your usual day, and gives an early warning when something starts to drift. It needs a few weeks of logging first.",
 "On Reports, Weight versus protocol lines your weight trend up against your target, so you can see whether you are on track.",
 "Activity credit balance keeps count of exercise calories you earned but have not eaten back. It never forces you to eat them. It simply shows the room you have. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-insights', 1.2); h.tap('#insightstab-trends', 1.2)
    h.tap('#insightstab-trends >> xpath=following::*[normalize-space(text())="30 Days"][1]', 1.5) if False else h.page.get_by_text('30 Days', exact=True).first.click(); h.wait(2.0)
    h.page.evaluate("var e=document.getElementById('mcWorkouts'); if(e){e.style.display=''; e.scrollIntoView({behavior:'smooth',block:'center'});}"); h.wait(5.0)
def s1(h):
    h.page.evaluate("var c=document.getElementById('patternsCard'); if(c){c.scrollIntoView({behavior:'smooth',block:'start'});}"); h.wait(5.0)
def s2(h):
    h.tap('#insightstab-reports', 1.2)
    h.page.evaluate("var c=document.getElementById('weight-protocol-section'); if(c&&c.style.display!=='none'){c.scrollIntoView({behavior:'smooth',block:'start'});}"); h.wait(5.0)
def s3(h):
    h.page.evaluate("var t=document.getElementById('title-activitycredit'); t.scrollIntoView({behavior:'smooth',block:'center'});"); h.wait(1.2)
    h.tap('#title-activitycredit', 1.0)
    h.page.evaluate("document.getElementById('activity-credit-wrap').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(5.0)
if __name__ == '__main__':
    run_clip('insights_more', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex')
