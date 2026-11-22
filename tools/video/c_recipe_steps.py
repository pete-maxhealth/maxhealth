"""Clip: recipe steps follow the ingredients (swap, amount, remove). Sam demo, sample recipe seeded. Alba. Output /home/claude/voice/clip/out_recipe_steps/c_recipe_steps.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Your recipe steps now keep up with your ingredients. Here is a simple dough, with the method written out.",
 "Swap an ingredient, and every step that names it changes with it. Pick double cream for the butter, and the method follows. There is an Undo if you change your mind.",
 "Change an amount and the amount in the step follows a moment later. Two hundred grams becomes three hundred, in the ingredient and in the method.",
 "Take an ingredient out, and the steps that mention it are flagged, never deleted, so you decide what to do.",
 "Cook Mode scales the step text and the read-aloud too. Sample data shown.",
]
def setup(h):
    p = h.page
    p.evaluate("openRecipeBuilder()"); h.wait(0.6)
    p.evaluate("""_recipeIngredients.push({name:'Butter',amount:200,kcal:717,protein:.5,fat:81,carbs:.5,fibre:0,polyols:0,_base:{kcal:717,protein:.5,carbs:.5,fat:81,fibre:0,polyols:0,baseG:100}});
      _recipeIngredients.push({name:'Plain flour',amount:250,kcal:340,protein:10,fat:1.2,carbs:72,fibre:2.8,polyols:0,_base:{kcal:340,protein:10,carbs:72,fat:1.2,fibre:2.8,polyols:0,baseG:100}});
      _recipeSteps.push({id:1,text:'Melt 200g butter in a pan, then add the butter to the bowl.'},{id:2,text:'Sift in 250g plain flour and mix.'},{id:3,text:'Bake until golden.'});
      mhStepsBaseline(); renderRecipeIngredients(); renderRecipeSteps(); updateRecipeTotals()""")
    p.evaluate("document.getElementById('recipeIngredientsList').scrollIntoView({block:'start'})"); h.wait(0.5)
def s0(h): h.wait(2)
def s1(h): h.tap('[onclick*="substituteBuilderIngredient(0)"]', 1.2); h.tap('text=Double cream', 2.5)
def s2(h):
    b = h.page.locator('#recipeIngredientsList input[type=number]').nth(0)
    h.tap('#recipeIngredientsList input[type=number] >> nth=0', 0.3); b.fill(''); b.type('300', delay=120); h.wait(2.5)
def s3(h): h.tap('[onclick*="removeRecipeIngredient(1)"]', 2.5)
def s4(h): h.wait(2)
run_clip('recipe_steps', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=sam', setup=setup)
