"""Clip (batch D, 28 Nov 2026): Check a food across three AIs, and the sanity checks on its numbers. Harold demo persona (sample data only). Nothing typed.
Output /home/claude/voice/clip/out_verify_foods/c_verify_foods.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Not sure a food's numbers are right? Open it in your Library. Every food has an edit screen, with its numbers, and a button that says Verify across three AIs.",
 "Tap it, and Claude, Gemini and ChatGPT each look up the same food on their own, and the answers are put side by side.",
 "Where they agree, you can be confident. Where they differ, the app says so, and offers the middle figure with one tap. It never changes a number without you.",
 "The same sanity checks run on every meal you log, so a typo like fifty grams of fat in a slice of toast is caught before it spoils your day. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.page.evaluate("var l=loadLibrary();var i=l.findIndex(f=>f.name==='Cheddar cheese');openLibraryEdit(i<0?0:i)"); h.wait(3.5)
def s1(h):
    h.tap('button:has-text("Verify across 3 AIs")', 0.5); h.wait(8.0)
def s2(h):
    h.page.evaluate("var e=document.querySelector('[id^=lib-edit-aicheck]');e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(6.0)
def s3(h): h.wait(6.0)
run_clip('verify_foods', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=harold')
