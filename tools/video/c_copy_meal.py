"""Clip (batch B, 27 Nov 2026): Copy a meal from History and paste it into Today. Alex demo persona (sample data only). No nutrition typed: the pasted sheet fills itself from the copied line.
Output /home/claude/voice/clip/out_copy_meal/c_copy_meal.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Had the same breakfast as another day? Do not log it again from scratch. Open History, and find the meal.",
 "Every line has a clipboard icon. Tap it, and the whole meal is copied, with its exact numbers.",
 "Now go back to Log, and tap the clipboard beside the search bar. The sheet fills itself in, with nothing to type.",
 "Check it, change the date if you like, so it can go on today or any day in the past, and add the entry.",
 "It lands in today with the same numbers as the original, not a fresh estimate. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.context.grant_permissions(['clipboard-read', 'clipboard-write'])
    h.tap('#maintab-log', 0.8); h.tap("#logtab-hist", 1.5)
    h.page.evaluate("var e=document.querySelector('.hist-act[title=\"Copy this line\"]');e&&e.scrollIntoView({block:'center'})"); h.wait(1.0)
def s1(h):
    h.page.evaluate("var e=document.querySelector('.hist-act[title=\"Copy this line\"]');var r=e.getBoundingClientRect();window.__ring&&0;e.click()"); h.wait(2.0)
def s2(h):
    h.tap('#logtab-log', 1.0); h.tap('#pasteMealBtn', 3.0)
def s3(h): h.page.evaluate("document.getElementById('pasteMealModal').scrollTo&&0"); h.wait(3.0)
def s4(h):
    h.tap("#pasteMealModal button:has-text('Add entry')", 2.5); h.wait(2.0)
run_clip('copy_meal', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex')
