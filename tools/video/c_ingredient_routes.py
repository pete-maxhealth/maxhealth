"""Clip (2 Dec 2026, Pete): Ways to add an ingredient to a recipe, with almost no typing. Maria demo persona (keto pool), sample data only.
My Foods (a few letters), Online Search then Try AI for a food the library lacks (twice), Voice add (stand-in microphone), the barcode, label and two-photo routes named, the method by voice, Save.
The Try Something New route is its own clip (c_keto_tiramisu). Output /home/claude/voice/clip/out_ingredient_routes/c_ingredient_routes.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Five ways to put an ingredient into a recipe, and hardly any typing. In Library, tap New Recipe. First, from your own foods. A few letters, one tap, and its numbers come with it.",
 "A food you have not got yet? Tap Online Search. And if the open food database has nothing, tap Try AI. You get an estimate, clearly marked as one, and one tap on the amount adds it.",
 "The same again for a sweetener. Search, Try AI, and the amount. No numbers typed by hand.",
 "It also takes a barcode, a photo of the label, or two photos of the pack, and typing the numbers is the last resort. Or just say it. Tap Voice add, and say, raspberries.",
 "Then the method, a step at a time, by voice if you like. Say save the recipe, and it is in your library. Sample data shown. Not medical advice.",
]
STUB = """window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); }; 0;"""
def setup(h): h.page.evaluate(STUB)
def pick(h, term):
    h.tap('#recipeBuilderModal button:has-text("My Foods")', 0.9)
    h.page.type('#recipeLibSearch', term, delay=220); h.wait(0.9)
    h.tap('#recipeLibPickerList > * >> nth=0', 1.2)
def add_ai(h, term, chip=None, amt=None):
    h.tap('#recipeBuilderModal button:has-text("Online Search")', 0.8); h.page.keyboard.type(term, delay=70); h.wait(1.3)
    h.tap('text=Try AI >> nth=0', 2.2); h.tap('text=Use these values >> nth=0', 1.5)
    if chip: h.tap('button:has-text("%s")' % chip, 0.8)
    else:
        h.page.locator('input[type=number]:visible').last.click(); h.page.keyboard.press('Control+a'); h.page.keyboard.type(amt, delay=120); h.wait(0.6)
    h.tap('button:has-text("LOG →")', 1.8)
def js(h, code): h.page.evaluate(code)
def click_id(h, i):
    js(h, "var b=document.getElementById('%s');b.scrollIntoView({block:'center'})" % i); h.wait(1.0); js(h, "document.getElementById('%s').click()" % i); h.wait(1.0)
def hear(h, t, pause=1.2):
    d = h.speak('alan', t); h.wait(d + 0.2); h.page.evaluate("t=>window.__say(t)", t.lower().rstrip(".")); h.wait(pause)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0); h.tap('button:has-text("New Recipe")', 1.5)
    h.tap('#recipeName', 0.3); h.page.type('#recipeName', 'Keto tiramisu, my way', delay=70); h.wait(0.4)
    pick(h, 'cream chee'); pick(h, 'double cr')
def s1(h):
    h.wait_narr(); add_ai(h, 'espresso coffee', '50g')
def s2(h):
    h.wait_narr(); add_ai(h, 'sweetener erythritol', None, '20')
def s3(h):
    h.wait_narr(); click_id(h, 'recipeVoiceBtn'); hear(h, 'Raspberries.', 1.6); hear(h, 'Done.', 1.2)
def s4(h):
    h.wait_narr(); click_id(h, 'recipeStepVoiceBtn')
    hear(h, 'Whisk the cream cheese and double cream until smooth.', 1.0); hear(h, 'Chill for four hours.', 1.0); hear(h, 'Save the recipe.', 2.0)
    js(h, "[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.innerText.trim()==='Save Recipe')?.click()"); h.wait(1.5)
    js(h, "if(typeof closeFoodSearch==='function')closeFoodSearch()"); h.wait(0.8)
    js(h, "document.getElementById('logtab-library').click()"); h.wait(1.5)
    js(h, "var e=[...document.querySelectorAll('#view-library *')].find(x=>x.children.length<3&&x.innerText&&/^Keto tiramisu, my way/.test(x.innerText.trim()));e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.5)
    js(h, "if(typeof closeFoodSearch==='function')closeFoodSearch()"); h.wait(2.0)
run_clip('ingredient_routes', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=maria', setup=setup, trim_lead=True)
