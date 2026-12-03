"""Clip (3 Dec 2026): Tags. Tag a day with an occasion (Day mode, Occasion), then see tags managed in one place (rename, merge, delete) and used. Priya demo persona (sample data only). Taps only. Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_tags/c_tags.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Some days are different. A trip, a bad day, an event, a treatment. Tags let you say so, in one tap, so the numbers get the context they need.",
 "On Today, Day mode has an Occasion button. Tap it, and the tags are right there. Travel, social event, illness, hospital day, treatment. Pick what applies.",
 "That tag stays on the day. Later, when a chart or a report looks odd, you can see why, and compare the tagged days with the rest.",
 "And the tags are yours to look after. Manage tags lets you rename one everywhere it was used, merge two into one, or remove one, without touching anything else you logged. Sample data shown. Not medical advice.",
]
def s0(h): h.wait(3.0)
def s1(h):
    h.tap('.day-mode-btn.occasion', 2.0)
    h.page.evaluate("var e=document.getElementById('occasionPicker'); e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(2.0)
    h.tap('.occasion-tag:has-text("Travel")', 1.5); h.tap('.occasion-tag:has-text("Social event")', 2.5)
def s2(h):
    h.wait(4.0)
def s3(h):
    h.tap('text=Manage tags (rename, merge, delete)', 3.0)
    h.wait(5.0)
run_clip('tags', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=priya')
sheet('tags', [3, 8, 14, 22, 30])
