"""Clip: Memory and brain health (Harold demo, carer-led). Low typing, taps only. Alba. Output /home/claude/voice/clip/out_brain_health/c_brain_health.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Harold is seventy-eight, and his daughter keeps his diary with him. MaxedHealth has a Memory and brain health pack, so it starts with things like repeating questions, sleep and mood.",
 "Each day is a quick tap. How was today, one to five. No typing.",
 "Treatments sit beside it: his memory medication, a walk, a hearing check. Over time you can see what goes with better days.",
 "In Insights, the research digest now works for any condition, not just one.",
 "A research request is a ready-made question you can copy into any AI, aimed at his pack, with sources to check.",
 "Sample data shown. Not medical advice. Talk to his care team about anything that changes.",
]
def s0(h):
    h.page.evaluate("document.querySelector('#symptomTrackerContent').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.5)
def s1(h): h.tap('#symptomTrackerContent [onclick]:text-is("4")', 1.0); h.tap('#symptomTrackerContent [onclick]:text-is("2")', 1.0)
def s2(h): h.page.evaluate("document.querySelector('#symptomTrackerContent').scrollIntoView({behavior:'smooth',block:'end'})"); h.wait(3)
def s3(h):
    h.page.click('#maintab-insights'); h.wait(0.8); h.page.click('#insightstab-reports'); h.wait(0.8); h.page.evaluate("document.getElementById('gbmSummaryBtn').scrollIntoView({block:'start'}); window.scrollBy(0,330)"); h.wait(1)
def s4(h):
    h.page.context.grant_permissions(['clipboard-read','clipboard-write']); h.tap('text=Copy Research Request', 1.5)
def s5(h): h.wait(2)
run_clip('brain_health', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=harold')
