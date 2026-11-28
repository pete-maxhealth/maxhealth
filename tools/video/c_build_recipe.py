"""Clip (batch C, 28 Nov 2026): Build a recipe from your own foods, then log a serving. Raj demo persona (sample data only). No nutrition typed.
Output /home/claude/voice/clip/out_build_recipe/c_build_recipe.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Build a recipe from foods you already trust. Open Library, and tap New Recipe.",
 "Give it a name, then add ingredients from My Foods. Type a few letters, and pick the food from your own library. The numbers come with it.",
 "Each ingredient keeps its own amount, and the totals and the per serving figures update as you go. You can also add ingredients by barcode, online search, or just by saying them.",
 "Add the method a step at a time, or say the steps out loud. Then test cook the draft before you save it.",
 "Save, and the recipe sits in your library, ready to log in one tap. Sample data shown. Not medical advice.",
]
def pick(h, term, first=0):
    h.tap('#recipeBuilderModal button:has-text("My Foods")', 1.0)
    h.page.type('#recipeLibSearch', term, delay=300); h.wait(1.0)
    h.tap('#recipeLibPickerList > * >> nth=%d' % first, 1.5)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0); h.tap('button:has-text("New Recipe")', 1.5)
def s1(h):
    h.tap('#recipeName', 0.3); h.page.type('#recipeName', 'Chicken and broccoli bowl', delay=70); h.wait(0.5)
    pick(h, 'chick')
def s2(h):
    pick(h, 'broc'); h.wait(2.0)
def s3(h):
    h.tap('#recipeStepInput', 0.3); h.page.type('#recipeStepInput', 'Grill the chicken, steam the broccoli.', delay=60); h.tap('#recipeBuilderModal button:has-text("ADD STEP")', 1.2)
    h.tap('#recipeBuilderModal button:has-text("Test Cook")', 3.0); h.page.evaluate("try{closeCookMode()}catch(e){}"); h.wait(1.0)
def s4(h):
    h.tap('#saveRecipeBtn', 2.0)
    h.page.evaluate("var c=[...document.querySelectorAll('#view-library button')].find(b=>/LOG 1 SERVING/.test(b.innerText)&&/Chicken and broccoli/.test(b.closest('div[style*=\"border\"]')?.parentElement?.innerText||''));window.__c=!!c")
    h.page.evaluate("var e=[...document.querySelectorAll('*')].filter(x=>x.children.length<3&&x.innerText&&x.innerText.trim()=='Chicken and broccoli bowl')[0];e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(2.5)
run_clip('build_recipe', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=raj')
