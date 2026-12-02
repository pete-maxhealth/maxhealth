"""Clip (2 Dec 2026, Pete's brief): Two routes to the same recipe, a keto tiramisu. Maria demo persona (keto pool), sample data only.
Route one: build it yourself (My Foods, Online Search then Try AI for a food the library lacks, Voice add, voice steps).
Route two: Try something new, ask for "Keto Tiramisu", every ingredient and step arrives at once; the two foods the library lacks are flagged and fixed with one search.
Voices: narrator (male), Maria (the persona, quieter, via h.speak 'alan') and, in the cook clip, the phone's read-aloud (device). The demo's on-device AI answers (v3.10.1589); figures are sample figures.
Output /home/claude/voice/clip/out_recipe_two_ways/c_recipe_two_ways.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Two routes to the same recipe. Maria wants a keto tiramisu. Route one: build it herself. In Library, tap New Recipe, and pick the first ingredients from her own foods, a few letters at a time.",
 "A food she has not got yet? Online Search checks the open food database. Or tap Try AI, and an estimate appears, clearly marked as an estimate and not a verified entry. One tap adds it, with an amount.",
 "A barcode, a label photo, or two photos of the pack work here too, and typing numbers is the last resort. Or Maria can simply say it.",
 "Then the method, a step at a time, again by voice if she likes. Save it, and it is in her library.",
 "Route two: ask for it. In Library, tap Try Something New, and say what you want. Keto Tiramisu.",
 "The recipe arrives with every ingredient, every amount and every step. Tap Create Recipe from this.",
 "And everything is already there, matched to her own foods, with the method. The two foods her library did not know are flagged. One tap searches online, or asks the AI, and it joins the recipe.",
 "Two routes, one goal. Build it piece by piece, or ask for it and adjust. Either way it ends as a recipe card with its numbers, ready to cook. Sample data shown. Not medical advice.",
]
STUB = """window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); }; 0;"""
def setup(h): h.page.evaluate(STUB)
def pick(h, term):
    h.tap('#recipeBuilderModal button:has-text("My Foods")', 0.9)
    h.page.type('#recipeLibSearch', term, delay=220); h.wait(0.9)
    h.tap('#recipeLibPickerList > * >> nth=0', 1.2)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0); h.tap('button:has-text("New Recipe")', 1.5)
    h.tap('#recipeName', 0.3); h.page.type('#recipeName', 'Keto tiramisu, my way', delay=70); h.wait(0.4)
    pick(h, 'cream chee'); pick(h, 'double cr')
def s1(h):
    h.wait_narr()
    h.tap('#recipeBuilderModal button:has-text("Online Search")', 0.8); h.page.keyboard.type('espresso coffee', delay=60); h.wait(1.5)
    h.tap('text=Try AI >> nth=0', 2.5); h.tap('text=Use these values >> nth=0', 1.5)
    h.tap('button:has-text("50g")', 1.0); h.tap('button:has-text("LOG →")', 1.8)
def s2(h):
    h.wait_narr()
    h.tap('#recipeVoiceBtn', 1.0)
    d = h.speak('alan', 'Raspberries.'); h.page.evaluate("t=>window.__say(t)", 'raspberries'); h.wait(1.8)
    d = h.speak('alan', 'Done.'); h.page.evaluate("t=>window.__say(t)", 'done'); h.wait(1.2)
def s3(h):
    h.tap('#recipeStepVoiceBtn', 1.0)
    for words in ['Whisk the cream cheese and double cream until smooth.', 'Spoon over the almonds and chill for four hours.']:
        d = h.speak('alan', words); h.wait(d + 0.2); h.page.evaluate("t=>window.__say(t)", words); h.wait(1.0)
    d = h.speak('alan', 'Save the recipe.'); h.wait(d + 0.2); h.page.evaluate("t=>window.__say(t)", 'save the recipe'); h.wait(2.0)
def s4(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(0.5)
    h.tap('button:has-text("Try something new")', 1.2)
    h.tap('#recipeDiscoverInput', 0.3); d = h.speak('alan', 'Keto Tiramisu.'); h.page.type('#recipeDiscoverInput', 'Keto Tiramisu', delay=90); h.wait(max(0.5, d - 1.2))
    h.tap('button:has-text("GET RECIPE IDEA")', 3.5)
def s5(h):
    h.wait(2.0); h.tap('button:has-text("Create Recipe from this") >> nth=-1', 2.5)
def fix_flag(h, chip, amt=None):
    h.tap('#recipeBuilderModal >> text=Search online >> nth=0', 1.2); h.tap('text=Try AI >> nth=0', 2.2); h.tap('text=Use these values >> nth=0', 1.5)
    if chip: h.tap('button:has-text("%s")' % chip, 0.8)
    else:
        h.page.locator('input[type=number]:visible').last.click(); h.page.keyboard.type(amt, delay=120); h.wait(0.6)
    h.tap('button:has-text("LOG →")', 1.8)
def s6(h):
    h.wait_narr()
    h.page.evaluate("var m=document.querySelector('#recipeBuilderModal > div');m&&m.scrollTo({top:420,behavior:'smooth'})"); h.wait(1.2)
    fix_flag(h, '100g'); fix_flag(h, None, '20')
def s7(h):
    h.tap('#saveRecipeBtn', 2.0) if False else h.tap('button:has-text("Save Recipe")', 2.2)
    h.tap('#logtab-library', 1.2)
    h.page.evaluate("var e=[...document.querySelectorAll('#view-library *')].find(x=>x.children.length<3&&x.innerText&&/^Keto tiramisu/.test(x.innerText.trim()));e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.0)
run_clip('recipe_two_ways', LINES, [s0, s1, s2, s3, s4, s5, s6, s7], 'http://localhost:5757/?demo=maria', setup=setup, trim_lead=True)
