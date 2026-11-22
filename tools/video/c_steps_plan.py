"""Clip: typed steps as a plan vs a floor (Daily Steps box + Settings switch). Maria demo. Alba. Output /home/claude/voice/clip/out_steps_plan/c_steps_plan.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "No watch on your wrist all day? Type your steps so far into the Daily Steps box. Five k works.",
 "By default, that number is a floor. If your watch or phone later reports more, it wins. Your own number never gets lower.",
 "But maybe you typed a plan, because the watch sits in a drawer. Open Settings, then Typed Steps Are a Plan.",
 "Switch it on, and your watch replaces your typed number as soon as it reports.",
 "Back on Today, the box says it is a plan, waiting for your watch. With no device at all, it says so honestly and keeps your number.",
 "Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.click('#todaytab-move'); h.wait(0.8)
    h.page.evaluate("document.getElementById('dailyStepsInput').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.5)
    h.tap('#dailyStepsInput', 0.3); h.page.fill('#dailyStepsInput', '5k'); h.page.keyboard.press('Tab'); h.wait(1)
def s1(h): h.wait(3)
def s2(h):
    h.page.click('#maintab-settings'); h.wait(0.8); h.page.click('#settingstab-manage'); h.wait(0.8); h.smooth('#title-set-stepsplan'); h.wait(1)
def s3(h): h.tap('#settingStepsPlan', 1.5)
def s4(h):
    h.page.click('#maintab-today'); h.wait(0.8); h.page.click('#todaytab-move'); h.wait(0.8)
    h.page.evaluate("document.getElementById('dailyStepsInput').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(3)
def s5(h): h.wait(1.5)
run_clip('steps_plan', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=maria')
