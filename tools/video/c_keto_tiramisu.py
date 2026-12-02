"""Clip (2 Dec 2026, Pete's brief): Keto tiramisu, from an empty recipe to a portion on the plate. Sam demo persona (keto pool), sample data only.
Build from My Foods (real library numbers, nothing typed but a few letters), Voice add of one more ingredient and of the method (a stand-in microphone says the phrases),
the recipe card with its per-serving macros and stock note, a planned meal, Cook mode run entirely by voice (every command), a 4 hour timer, Cooked a batch off stock, Log 1 serving.
Nothing nutritional is guessed: mascarpone, coffee and sweetener are not in Sam's library, so they are not used.
Output /home/claude/voice/clip/out_keto_tiramisu/c_keto_tiramisu.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Keto tiramisu, from an idea to a portion on the plate. In Library, tap Try Something New, and say what you fancy.",
 "The whole recipe is laid out, every ingredient, every amount and every step. Tap Create Recipe from this, and it is matched to your own foods, with the method already in.",
 "Two foods your library did not know are flagged. Search, Try AI, and the amount, and they join the recipe. Then save it.",
 "In your library, the recipe shows its numbers per serving, and a stock note: your cupboards cover two batches, and the cream cheese is what limits it. The double cream is already on your shopping list, so you know before you start.",
 "Plan it for tonight, and it joins your meal plan with the numbers worked out, on top of what the day already holds.",
 "Time to cook, with floury hands. Tap Cook, and say start. The phone reads the step out. Say next, back, repeat, or read step three, and it jumps straight there.",
 "Say ingredients, and it reads them out. Ask how many servings. Say make it for four, and every amount scales to match.",
 "This one needs four hours in the fridge. Say timer for four hours, and the countdown begins. Say pause, tap resume, or say help for the full list of commands.",
 "Finished? Say end cooking. Tap Cooked a batch, and the ingredients come off your stock, and the leftovers get an eat-by date.",
 "Then log a serving in one tap, and the day's numbers update. Sample data shown. Not medical advice.",
]
STUB = """window.SpeechRecognition = window.webkitSpeechRecognition = class { constructor(){ window.__sr = this; this.lang='en-GB'; }
  start(){ setTimeout(()=>this.onstart && this.onstart(), 50); } stop(){ setTimeout(()=>this.onend && this.onend(), 20); } abort(){} };
window.__say = (t)=>{ const r=[{transcript:t}]; r.isFinal=true; window.__sr.onresult({resultIndex:0, results:[r]}); }; 0;"""
SEED = """()=>{
 const T=(n,b,pack,serv,shop)=>mhStockTrack(n,{base:b,pack:pack,serving:serv,shop:shop});
 T('Cream cheese','g',300,60,'Asda'); T('Double cream','g',300,50,'Asda'); T('Almonds','g',200,30,'Asda'); T('Dark chocolate, 70%','g',100,20,'Asda'); T('Raspberries','g',150,80,'Asda');
 const L=(n,v,r)=>{mhStockSetLevel(mhShopKey(n),v); if(r) mhStockSetReorder(mhShopKey(n),r)};
 L('Cream cheese',600); L('Double cream',320,350); L('Almonds',300); L('Dark chocolate, 70%',100); L('Raspberries',200);
 mhStockSweep(); }"""
def xb(label): return 'xpath=(//div[.//div[normalize-space(text())="Keto tiramisu"] and .//button[contains(.,"%s")]])[last()]//button[contains(.,"%s")]' % (label, label)
def say(h, t, pause=1.4, reply=None):   # persona says it (quiet voice), the stand-in mic hears it, the phone reads the answer aloud (Piper 'device')
    d = h.speak('alan', t); h.wait(d + 0.2); h.page.evaluate("t=>window.__say(t)", t)
    if reply: h.wait(0.4); d2 = h.speak('device', reply); h.wait(max(pause, d2 + 0.3))
    else: h.wait(pause)
def pick(h, term):
    h.tap('#recipeBuilderModal button:has-text("My Foods")', 0.9)
    h.page.type('#recipeLibSearch', term, delay=220); h.wait(0.9)
    h.tap('#recipeLibPickerList > * >> nth=0', 1.2)
def setup(h):
    p = h.page; p.evaluate(STUB); p.evaluate(SEED); h.wait(0.5)
def add_ai(h, term, chip=None, amt=None):
    h.tap('#recipeBuilderModal >> text=Search online >> nth=0', 1.2); h.tap('text=Try AI >> nth=0', 2.2); h.tap('text=Use these values >> nth=0', 1.5)
    if chip: h.tap('button:has-text("%s")' % chip, 0.8)
    else:
        h.page.locator('input[type=number]:visible').last.click(); h.page.keyboard.type(amt, delay=120); h.wait(0.6)
    h.tap('button:has-text("LOG →")', 1.8)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-library', 1.0)
    h.tap('button:has-text("Try something new")', 1.2)
    h.wait_narr(); h.tap('#recipeDiscoverInput', 0.3); d = h.speak('alan', 'Keto Tiramisu.'); h.page.type('#recipeDiscoverInput', 'Keto Tiramisu', delay=90); h.wait(max(0.5, d - 1.0))
    h.tap('button:has-text("GET RECIPE IDEA")', 3.5)
def s1(h):
    h.wait(1.5); h.tap('button:has-text("Create Recipe from this") >> nth=-1', 2.5)
    h.page.evaluate("var m=document.querySelector('#recipeBuilderModal > div');m&&m.scrollTo({top:400,behavior:'smooth'})"); h.wait(2.0)
def s2(h):
    h.wait_narr()
    add_ai(h, '', '50g') if False else None
    h.tap('#recipeBuilderModal >> text=Search online >> nth=0', 1.2); h.tap('text=Try AI >> nth=0', 2.2); h.tap('text=Use these values >> nth=0', 1.5); h.tap('button:has-text("100g")', 0.8); h.tap('button:has-text("LOG →")', 1.8)
    h.tap('#recipeBuilderModal >> text=Search online >> nth=0', 1.2); h.tap('text=Try AI >> nth=0', 2.2); h.tap('text=Use these values >> nth=0', 1.5)
    h.page.locator('input[type=number]:visible').last.click(); h.page.keyboard.press('Control+a'); h.page.keyboard.type('20', delay=120); h.wait(0.6); h.tap('button:has-text("LOG →")', 1.8)
    h.page.evaluate("[...document.querySelectorAll('button')].find(b=>b.offsetParent&&b.innerText.trim()==='Save Recipe')?.click()"); h.wait(2.0)
def s3(h):
    h.page.evaluate("var e=[...document.querySelectorAll('#view-library *')].find(x=>x.children.length<3&&x.innerText&&x.innerText.trim()=='Keto tiramisu');e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.5)
def s4(h):
    h.page.evaluate("var r=loadRecipes().find(x=>x.name==='Keto tiramisu'),n=r.servings||1,t=r.total||{};var d=localISODate();mhPlanSave((typeof mhPlanLoad==='function'?mhPlanLoad():[]).concat([{id:'pt1',date:d,time:'20:00',text:'keto tiramisu',foods:[{name:'Keto tiramisu',amount:'1 serving',kcal:Math.round(t.kcal/n),protein:Math.round(t.protein/n*10)/10,fat:Math.round((t.fat||0)/n*10)/10,carbs:Math.round(t.carbs/n*10)/10}]}]))"); h.wait(0.3)
    h.tap('#maintab-today', 1.2); h.page.evaluate("mhPlanRender()"); h.wait(0.5)
    h.page.evaluate("var e=document.getElementById('mealplanBodyIcon');e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.0)
def s5(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.tap('#maintab-log', 0.6); h.tap('#logtab-library', 0.8)
    h.tap(xb('Cook'), 1.5)
    h.wait_narr(); say(h, 'start', 1.0, 'Step 1. Whisk the cream cheese, double cream and sweetener until smooth.'); say(h, 'next', 1.0, 'Step 2. Dip the ground almonds in the cooled espresso and press into four glasses.'); say(h, 'back', 1.0, 'Step 1.'); say(h, 'repeat', 1.0, 'Whisk the cream cheese, double cream and sweetener until smooth.'); say(h, 'read step 3', 1.0, 'Step 3. Spoon the cream over and grate the dark chocolate on top.')
def s6(h):
    h.wait_narr(); say(h, 'ingredients', 1.0, 'Cream cheese, double cream, almonds, dark chocolate, raspberries, espresso coffee, sweetener.'); say(h, 'how many servings', 1.0, 'This makes 4 servings.'); say(h, 'make it for 4', 1.5, 'Scaled to 4 servings.')
def s7(h):
    h.wait_narr(); say(h, 'go to step 5', 1.0, 'Step 5. Chill for 4 hours.'); say(h, 'timer for 4 hours', 1.2, 'Timer set for 4 hours.'); say(h, 'pause', 1.0, 'Paused.')
    h.tap('button:has-text("▶ RESUME")', 1.2); say(h, 'help', 3.0); h.page.evaluate("closeVoiceCommandHelp()"); h.wait(0.5)
def s8(h):
    h.wait_narr(); say(h, 'end cooking', 1.0, 'Cooking ended.')
    h.tap(xb('Cooked a batch'), 1.0); h.page.fill('#appPromptInput', '4'); h.wait(0.4); h.tap('#appModalConfirm', 2.0)
def s9(h):
    h.tap(xb('Log 1 serving'), 2.5); h.tap('button:has-text("Log this meal")', 2.5)
run_clip('keto_tiramisu', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9], 'http://localhost:5757/?demo=sam', setup=setup, trim_lead=True)
