"""Persona 800 (27 Dec 2026): tell Max your recipe (Premium). Free: told it is Premium and offered the builder, no AI call. Premium: one sentence starts it, follow-ups add to it, anything the AI adds that was not said is thrown away, a missing weight stays missing (no 100g guess, save refused until typed), Discard and Undo, nothing saved until Save recipe. The AI is a stub.
NOT covered: the live model's sorting, the microphone."""
import sys, json, base64, time; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
tok = base64.urlsafe_b64encode(json.dumps({'exp': int(time.time()) + 86400 * 30}).encode()).decode().rstrip('=') + '.sig'
A = {'title': 'Berry pot', 'servings': 2, 'ingredients': [{'name': 'Greek yoghurt', 'amount': 300, 'unit': 'g'}, {'name': 'moonberries', 'amount': 100, 'unit': 'g'}, {'name': 'honey', 'amount': None, 'unit': 'spoon'}, {'name': 'double cream', 'amount': 50, 'unit': 'ml'}], 'steps': []}
B = {'title': 'Berry pot', 'servings': 6, 'ingredients': A['ingredients'][:3] + [{'name': 'walnuts', 'amount': 75, 'unit': 'g'}], 'steps': ['Spoon the yoghurt into glasses', 'Bake at 200 for an hour']}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("window._aiCalls=[]; window._aiNext=null; window.callHealthAI=async function(p){window._aiCalls.push(p); return {ok:true,text:JSON.stringify(window._aiNext)}}; speechSynthesis.speak=function(){}; speechSynthesis.cancel=function(){}; localStorage.setItem('mh_max_speak','0')")
    def say(t, nxt=None):
        ev("mhMaxOpen()")
        if nxt is not None: ev("x=>window._aiNext=x", nxt)
        ev("t=>{document.getElementById('mhMaxInput').value=t; mhMaxSubmit()}", t); pg.wait_for_timeout(600)
    out = lambda: ev("document.getElementById('mhMaxOut').innerText")
    n0 = ev("loadRecipes().length")
    say('make a recipe')
    chk('Premium' in out() and ev("!!document.getElementById('mhRcpFree')") and ev("window._aiCalls.length") == 0, '1 free: ' + out()[:120])
    ev("document.getElementById('mhRcpFree').click()"); pg.wait_for_timeout(400)
    chk(ev("getComputedStyle(document.getElementById('recipeBuilderModal')).display") == 'flex', '2 free: builder did not open'); ev("cancelRecipeBuilder()")
    ev(f"localStorage.setItem('mh_licence','{tok}')")
    say('Make a recipe called Berry pot for 2: 300 grams Greek yoghurt, 100 grams moonberries and a spoon of honey', A)
    o = out(); chk('Berry pot' in o and 'serves 2' in o, '3 card: ' + o[:200])
    chk('cream' not in o.lower(), '4 an ingredient never said was kept: ' + o)
    chk('grams needed' in o and 'honey' in o.lower(), '5 missing weight not shown: ' + o)
    say('it serves 6. add 75 grams walnuts. step: spoon the yoghurt into glasses', B)
    o = out(); chk('walnut' in o.lower() and 'serves 6' in o and 'Spoon the yoghurt' in o, '6 follow-up: ' + o[:300])
    chk('Bake' not in o, '7 a step never said was kept')
    chk('Berry pot' in ev("window._aiCalls[1]"), '8 follow-up lacks the draft')
    ev("document.getElementById('mhRcpDrop').click()"); pg.wait_for_timeout(300)
    chk(ev("window._mhMaxRcp") is None and 'discarded' in out(), '9 discard')
    pg.get_by_text('Undo', exact=True).first.click(); pg.wait_for_timeout(400)
    chk('walnut' in out().lower(), '10 undo did not bring it back')
    say('done')
    chk(ev("getComputedStyle(document.getElementById('recipeBuilderModal')).display") == 'flex', '11 builder did not open')
    chk(ev("document.getElementById('recipeName').value") == 'Berry pot' and ev("document.getElementById('recipeServings').value") == '6', '12 name/servings')
    ings = ev("_recipeIngredients.map(i=>({n:i.name,a:i.amount,need:!!i.needsAmount,k:getScaledIngredient(i).kcal}))")
    hon = [i for i in ings if 'honey' in i['n'].lower()]
    chk(len(ings) == 4 and hon and hon[0]['need'] and hon[0]['a'] == '' and hon[0]['k'] == 0, '13 honey guessed: ' + str(ings))
    chk(ev("loadRecipes().length") == n0, '14 saved before Save was tapped')
    ix = [k for k, i in enumerate(ings) if i['need']]
    ev("saveRecipe()"); pg.wait_for_timeout(300); chk(ev("loadRecipes().length") == n0, '15 saved with a weight missing')
    boxes = pg.locator('#recipeIngredientsList input[type=number]')
    chk(boxes.nth(ix[0]).input_value() == '', '16 empty box shows a number: ' + boxes.nth(ix[0]).input_value())
    pg.screenshot(path='/tmp/p800_builder.png')
    boxes.nth(ix[0]).fill('15'); pg.wait_for_timeout(200)
    ev("saveRecipe()"); pg.wait_for_timeout(500)
    chk(ev("loadRecipes().length") == n0 + 1 and ev("loadRecipes().slice(-1)[0].steps.length") == 1, '17 not saved after the weight was typed')
    say('open history'); chk(ev("window._mhMaxRcp") is None, '18 session left over')
    say('make a recipe'); ev("mhMaxOpen()"); pg.screenshot(path='/tmp/p800_start.png')
    say('two hundred of nothing', {'title': '', 'servings': None, 'ingredients': [], 'steps': []}); say('open history')
    chk(ev("window._mhMaxRcp") is not None and ev("document.getElementById('maintab-log')") is not None, '19 open command lost the draft')
    ev("window._mhMaxRcp=null"); say('make a recipe called Berry pot for 2: 300 grams Greek yoghurt, 100 grams moonberries and a spoon of honey', A); pg.screenshot(path='/tmp/p800_card.png')
    ev("document.documentElement.setAttribute('data-theme','light'); document.body.classList.add('light')"); pg.wait_for_timeout(200); pg.screenshot(path='/tmp/p800_card_light.png')
    # v3.10.1909: only what Max needs next is spoken
    sp = lambda d: ev('d=>mhRcpSpoken(d)', d)
    ing = [{'name': 'honey', 'amount': None, 'unit': ''}]
    chk(sp({'title': '', 'servings': None, 'ingredients': ing, 'steps': []}).startswith('I still need the grams for honey') and 'Library' not in sp({'title': '', 'servings': None, 'ingredients': ing, 'steps': []}), '20 spoken: grams only')
    ok = [{'name': 'honey', 'amount': 10, 'unit': 'g'}]
    chk(sp({'title': '', 'servings': 2, 'ingredients': ok, 'steps': []}) == 'What shall I call it?' and sp({'title': 'Pot', 'servings': None, 'ingredients': ok, 'steps': []}) == 'How many does it serve?' and sp({'title': 'Pot', 'servings': 2, 'ingredients': ok, 'steps': []}) == 'Got it. More, or done?', '21 spoken: next question')
    chk(not errs, 'page errors: ' + str(errs[:3]))
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
