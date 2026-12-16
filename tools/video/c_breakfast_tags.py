"""Clip (4 Dec 2026): Breakfast and light-lunch tags - Plan my week > Breakfast & lunch foods: the app suggests which foods and recipes look like breakfast or a light lunch, one tap tags them, Undo reverses. Tom demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_breakfast_tags/c_breakfast_tags.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Plan my week builds breakfasts and light lunches from foods you have tagged for them. Inside Plan my week, tap Breakfast and lunch foods, and the app looks through your library for you.",
 "It lists the foods and recipes that look like breakfast or a light lunch, already ticked. Untick anything that is wrong, then tap Tag. Nothing is typed.",
 "The week rebuilds straight away with your tagged foods, and Undo puts every tag back as it was. You can also set Meal type on any food or recipe yourself. Sample data shown. Not medical advice.",
]
def s0(h):
    h.page.click('#maintab-today'); h.wait(0.8)
    h.page.evaluate("document.getElementById('mhPlanBlock').scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(0.8)
    h.tap('button:has-text("Plan my week")', 1.5)
    h.tap('button:has-text("Breakfast & lunch foods")', 2.0)
def s1(h):
    h.wait(1.0)
    h.page.evaluate("document.querySelector('#mhBfModal > div').scrollTo({top:240,behavior:'smooth'})"); h.wait(2.5)
    h.tap('.mh-bf-cb >> nth=2', 1.0); h.wait(1.0)
    h.page.evaluate("document.querySelector('#mhBfModal > div').scrollTo({top:0,behavior:'smooth'})"); h.wait(1.5)
def s2(h):
    h.tap('#mhBfGo', 2.5); h.wait(1.0)
    h.page.evaluate("document.querySelector('#toast .toast-undo').click()"); h.wait(1.5); h.wait(2.5)
if __name__ == '__main__':
    run_clip('breakfast_tags', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=tom')
