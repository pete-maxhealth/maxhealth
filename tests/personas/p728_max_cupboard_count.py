"""Persona 728 (15 Dec 2026, Pete's phone: "how many tins of tomatoes do I currently have" went to the AI, which said it could not see his kitchen). Max now answers a cupboard count from the stock counts, free and Premium alike:
word order, plurals and unit words match; an uncounted item says so; an unknown food (asked with how many / how much) says it is not held, while a soft 'do I have any X' for something that is not a cupboard item is left alone; nutrition questions ("how much protein have I had today") are NOT taken; stock switched off falls through; Premium does not hand a cupboard question to the AI."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1200); ev("state.onboarded=true;saveState()"); pg.reload(); pg.wait_for_timeout(1500)
    ev("mhStockSave({enabled:true,items:{chopped_tomatoes:{key:'chopped_tomatoes',name:'Chopped tomatoes',base:'each',level:4},beef_stock_cubes:{key:'beef_stock_cubes',name:'Beef Stock Cubes',base:'each',level:12},rice:{key:'rice',name:'Basmati rice',base:'g',level:750},tuna:{key:'tuna',name:'Tuna',base:'each',level:null}},ledger:[],imports:[]})")
    def ask(q):
        r = ev("(q)=>{const o=mhMaxRoute(q); return {h:o.handled, ai:!!o.askAi, t:(o.bubbles||[]).map(x=>x.text).join(' | ')}}", q); return r
    for q in ["how many tins of tomatoes do I currently have", "do I have any chopped tomatoes", "how many tins of chopped tomatoes are in the cupboard", "how many tomatoes do we have left"]:
        r = ask(q); chk(r['h'] and not r['ai'] and 'Chopped tomatoes: 4 in your cupboards' in r['t'], f'1: "{q}" -> {r}')
    r = ask("have I got any stock cubes beef"); chk('Beef Stock Cubes: 12' in r['t'] and not r['ai'], f'2: word order {r}')
    r = ask("how much rice do I have"); chk('Basmati rice: 750 g' in r['t'], f'3: grams {r}')
    r = ask("do I have any tuna"); chk('Tuna is in My cupboards but no amount is set' in r['t'], f'4: uncounted {r}')
    r = ask("do I have any meetings"); chk('cupboards' not in r['t'], f'5b: soft question for a non-cupboard word was taken {r}')
    r = ask("how many tins of beans do I have"); chk('I do not have beans in My cupboards' in r['t'] and not r['ai'], f'5: unknown food {r}')
    for q in ["how much protein have I had today", "how many carbs do I have left today", "how many steps do I have left"]:
        r = ask(q); chk('cupboard' not in r['t'] and 'Chopped' not in r['t'], f'6: nutrition question taken by the cupboard handler: "{q}" -> {r}')
    ev("localStorage.setItem('mh_premium_preview','1')")
    r = ask("how many tins of tomatoes do I currently have"); chk('Chopped tomatoes: 4 in your cupboards' in r['t'] and not r['ai'], f'7: Premium handed it to the AI {r}')
    ev("localStorage.setItem('mh_premium_preview','0'); mhStockSetOn(false)")
    r = ask("how many tins of tomatoes do I currently have"); chk('Chopped tomatoes' not in r['t'], f'8: answered with stock switched off {r}')
    # the green "Listening ... heard:" note used to cut what the phone heard at 40 characters ("... to my s")
    long = 'had two tins of chopped tomatoes to my shopping list'
    ev("(t)=>{try{window.speechSynthesis.cancel()}catch(e){}; mhMaxListenHeard(t)}", long) if False else ev("mhMaxListenHeard('" + long + "')")
    chk(ev("window._mhListenLast") == long, f'10: heard text trimmed: {ev("window._mhListenLast")!r}')
    chk(not errs, f'9: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
