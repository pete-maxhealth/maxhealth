"""Clip (batch D, 28 Nov 2026): Full Summary, your coach, and saved prompts, in Reports. Alex demo persona (sample data only). The AI answer is the app's own on-device demo answer.
Output /home/claude/voice/clip/out_coach_summary/c_coach_summary.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Want the whole picture in one go? Open Insights, then Reports, and tap Generate Full Summary. It reads your food, weight, sleep and activity together, day by day.",
 "The summary cites your own days, labels what is proven, early stage or speculative, and ends with things to try. Take it to an appointment, or copy it.",
 "Pick who is looking at your data. A coach, a personal trainer, a dietitian, or a diabetes team, and the advice is written from that point of view, with timing advice for when you eat.",
 "Questions you ask often can be saved as prompts, so next time it is one tap. The same sourced, labelled answer, every time. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-insights', 0.8); h.tap('#insightstab-reports', 1.2)
    h.page.evaluate("document.getElementById('rptFullSummaryBtn').scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap('#rptFullSummaryBtn', 0.5); h.wait(4.5)
def s1(h):
    h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(3.5); h.page.evaluate("window.scrollBy({top:450,behavior:'smooth'})"); h.wait(3.0)
def s2(h):
    h.page.evaluate("document.getElementById('wheneatCoachBtn').scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    h.tap('button:has-text("Dietitian")', 1.5); h.tap('button:has-text("PT / sports")', 1.5); h.tap('button:has-text("Coach") >> nth=0', 1.5)
def s3(h):
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(b=>/Browse saved prompts/.test(b.innerText)&&b.offsetParent);b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    h.tap('button:has-text("Browse saved prompts") >> nth=0', 4.0)
run_clip('coach_summary', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex')
