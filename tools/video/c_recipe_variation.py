"""Clip (4 Dec 2026): one-off recipe variation. Log 1 serving opens a review: change an amount, drop an ingredient, log it; the saved recipe is untouched. Doris demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_recipe_variation/c_recipe_variation.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "A saved recipe is also a starting point. Today she wants her aubergine and chickpea bake, but with less aubergine and no tomatoes. Open the Library, find the recipe, and tap Log 1 serving.",
 "Before anything is logged, a review shows every ingredient. Change an amount, and the calories and macros follow. Tap the cross to leave one out. A swap button finds something similar in your library.",
 "Tap Log, and today shows her version. Your saved recipe is exactly as it was, so next time it is one tap again. To change the recipe for good, use Edit instead. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-library', 1.0); h.wait(1.0)
    h.smooth('#recipeList', 'start'); h.wait(2.0)
    h.tap('#recipeList button:has-text("Log 1 serving") >> nth=0', 1.5); h.wait(2.5)
def s1(h):
    h.smooth('[id^=combo-log-btn]', 'center'); h.wait(1.0)
    h.page.fill('input[oninput^="scaleComboItem"] >> nth=0', '90'); h.wait(2.5)
    h.tap('[onclick^="removeComboItem"] >> nth=2', 1.5); h.wait(3.0)
def s2(h):
    h.tap('[id^=combo-log-btn]', 1.5); h.wait(3.0)
    h.tap('#maintab-today', 1.0); h.wait(4.0)
if __name__ == '__main__':
    run_clip('recipe_variation', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=doris')
