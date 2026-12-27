"""Clip (27 Dec 2026, Pete): tell Max your recipe (Premium). Alex demo persona. A woman says the recipe (h.speak 'alan', swapped voices), a stand-in recogniser hands the app the same words,
the app's own spoken replies are h.speak('device', ...), and a man narrates. The AI that sorts the words is a stand-in returning what a correct sort of those words gives. No eggs or toast.
Output /home/claude/voice/clip/out_max_recipe/c_max_recipe.mp4"""
import sys, os, json; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "Cooked something good and want to keep it? With Premium Max, coming soon, you just tell it the recipe. Tap the round Max button and speak.",
 "Say it the way you would tell a friend. Max lists what it heard, and finds your own foods in your library.",
 "No weight for the walnuts? Max does not make one up. It asks. Tell it, and add a step while you are there.",
 "Say done, and it opens in the recipe builder. Check it over, and only then tap save. Sample data shown.",
]
ING = [{'name': 'Greek yoghurt', 'amount': 300, 'unit': 'grams'}, {'name': 'blueberries', 'amount': 160, 'unit': 'grams'}]
A1 = {'title': 'Berry pot', 'servings': 2, 'ingredients': ING + [{'name': 'walnuts', 'amount': None, 'unit': ''}], 'steps': []}
A2 = {'title': 'Berry pot', 'servings': 2, 'ingredients': ING + [{'name': 'walnuts', 'amount': 50, 'unit': 'grams'}], 'steps': ['Layer it in two glasses']}
FAKE = """(()=>{window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
  window.__say = (t)=>{ if(!window.__sr||!window.__sr.onresult) return; const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); };})()"""
SPY = []
def setup(h):
    h.page.evaluate("a=>{localStorage.setItem('mh_premium_preview','1'); localStorage.setItem('mh_max_speak','0'); let n=0; window.callHealthAI=async()=>({ok:true,text:JSON.stringify(a[n++])}); window.__replies=[]; if(typeof loadRecipes==='function'){const r=loadRecipes(); saveRecipes(r.filter(x=>!/omelette|egg|toast/i.test(x.title||x.name||'')));} window.mhMaxSpeakAnswer=t=>window.__replies.push(t)}", [A1, A2])
def cmd(h, said, heard, answer=None, tail=0.4, mic='#mhMaxMic'):
    h.tap(mic, 0.4)
    d = h.speak('alan', said); h.wait(d + 0.3)
    h.page.evaluate("t=>window.__say(t)", heard); h.wait(0.8)
    if answer:
        got = h.page.evaluate("window.__replies.slice(-1)[0]||''"); assert got == answer, 'app said: ' + repr(got)
        h.wait(h.speak('device', answer) + tail)
    else: h.wait(tail)
def s0(h): h.tap('#maintab-today', 0.8); h.wait(2.0)
def s1(h):
    h.wait_narr(); cmd(h, 'Make a recipe', 'make a recipe', 'Tell me what goes in it, with the weights, and how many it serves. Add steps if you like.', mic='#mhMaxFab')
    cmd(h, 'It is a berry pot for two. Three hundred grams of Greek yoghurt, a hundred and sixty grams of blueberries, and some walnuts.', 'it is a berry pot for 2: 300 grams of Greek yoghurt, 160 grams of blueberries and some walnuts', 'Got it. Ingredients: 3. Steps: 0. I still need the grams for walnuts. Add or change anything, or say done.')
def s2(h):
    h.wait_narr(); cmd(h, 'Fifty grams of walnuts. Step: layer it in two glasses.', '50 grams of walnuts. step: layer it in two glasses', 'Got it. Ingredients: 3. Steps: 1. Add or change anything, or say done.', tail=0.6)
    cmd(h, 'Done', 'done', None, tail=0.8)
def s3(h):
    h.wait(2.2)
    h.page.evaluate("document.getElementById('recipeIngredientsList').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(2.0)
    h.tap('button[onclick="saveRecipe()"]', 1.2)
    h.tap('#maintab-log', 0.6); h.tap('#logtab-library', 0.8)
    h.page.evaluate("var e=[...document.querySelectorAll('#recipeList *')].find(x=>x.childElementCount===0&&x.textContent.includes('Berry pot'));e&&e.scrollIntoView({behavior:'smooth',block:'center'})"); h.wait(1.5)
if __name__ == '__main__':
    run_clip('max_recipe', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True, init_scripts=(FAKE,))
    sheet('max_recipe', [3, 14, 30, 45, 58, 68])
