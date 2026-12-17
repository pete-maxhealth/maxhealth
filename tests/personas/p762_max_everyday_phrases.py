"""p762 (Pete 17 Dec: "Ask Max doesn't really understand anything I ask"): everyday ways of saying things. Readings only OPEN the box with the number filled in (nothing is saved), settings phrases change the setting, risky ones (clear the shopping list) only open the screen, and none of them end in "I did not catch that".
NOT covered: a real microphone; the translations of the new answers; phrases about ketone/glucose/blood-pressure history (Max has no such columns yet)."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("""(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      state.history=[{date:iso(1),totals:{kcal:2000,protein:100,carbs:20,fat:100}},{date:iso(2),totals:{kcal:2100,protein:200,carbs:30,fat:110}},{date:iso(3),totals:{kcal:2200,protein:150,carbs:40,fat:120}}]; saveState && saveState();})()""")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(450)
        return ev("(document.getElementById('mhMaxOut')||{innerText:''}).innerText")
    def closeAll(): ev("['weightModal','gkiModal'].forEach(i=>document.getElementById(i).classList.remove('open')); try{mhMaxClose()}catch(e){}")
    nocatch = lambda o, t: chk('did not catch' not in o, f'"{t}" still ends in "I did not catch that": {o[:90]!r}')
    # readings: open the box with the number, save nothing
    w0 = ev("state.weight")
    for t in ['I weigh 82.4', 'my weight is 82.4 today', 'log weight 82.4']:
        o = say(t); pg.wait_for_timeout(300)
        chk(ev("document.getElementById('weightModal').classList.contains('open')") and ev("document.getElementById('weightInput').value") == '82.4', f'1: "{t}" did not open the weight box with 82.4')
        chk(ev("state.weight") == w0, f'1b: "{t}" saved a weight by itself'); closeAll()
    for t, fld in [('my ketones are 1.8', 'gkiKetonesInput'), ('log glucose 5.2', 'gkiGlucoseInput')]:
        say(t); pg.wait_for_timeout(300)
        chk(ev("document.getElementById('gkiModal').classList.contains('open')") and ev(f"document.getElementById('{fld}').value") in ('1.8', '5.2'), f'2: "{t}" did not fill {fld}'); closeAll()
    # data questions
    o = say('highest protein this month'); chk('200' in o and 'ighest' in o, f'3: highest protein not 200: {o[:120]!r}')
    o = say('what is my lowest protein this week'); chk('100' in o, f'3b: lowest protein not 100: {o[:120]!r}')
    o = say('total calories this month'); chk('6,300' in o or '6300' in o, f'3c: total calories not 6300: {o[:120]!r}')
    # talk
    for t, want in [('good morning', 'Hello'), ('cancel', 'nothing done'), ('who are you', 'Max'), ('what is GKI', 'Glucose Ketone Index'), ('start a fast', 'last food you logged'), ('undo that', 'Undo')]:
        o = say(t); chk(want in o, f'4: "{t}" answer lacks {want!r}: {o[:100]!r}'); nocatch(o, t)
    # settings by voice
    say('turn on dark mode'); chk(ev("localStorage.getItem('mh_theme')") == 'midnight', '5: dark mode not set')
    say('light mode'); chk(ev("localStorage.getItem('mh_theme')") == 'light', '5b: light mode not set')
    ev("localStorage.setItem('mh_text_size','1.0')"); say('make the text bigger'); chk(ev("localStorage.getItem('mh_text_size')") == '1.1', '6: text not bigger')
    say('make the text bigger'); chk(ev("localStorage.getItem('mh_text_size')") == '1.2', '6b: text not bigger again')
    o = say('make the text bigger'); chk('biggest' in o and ev("localStorage.getItem('mh_text_size')") == '1.2', f'6c: no "already biggest" {o[:80]!r}')
    say('make the text smaller'); say('make the text smaller'); chk(float(ev("localStorage.getItem('mh_text_size')")) == 1.0, '6d: text not back to normal')
    # risky or file-making things only take you to the screen
    ev("localStorage.setItem('mh_shop_probe','1')"); n0 = ev("JSON.stringify(typeof mhShopItems==='function'?mhShopItems():null)")
    say('clear my shopping list'); pg.wait_for_timeout(300)
    chk(ev("JSON.stringify(typeof mhShopItems==='function'?mhShopItems():null)") == n0, '7: clear my shopping list cleared it by voice')
    chk(ev("document.getElementById('view-shop')&&getComputedStyle(document.getElementById('view-shop')).display")!='none', '7b: did not open Shop')
    say('backup my data'); pg.wait_for_timeout(300); chk(ev("document.getElementById('view-manage')&&getComputedStyle(document.getElementById('view-manage')).display")!='none', '8: backup did not open Settings')
    say('go home'); pg.wait_for_timeout(300); chk(ev("document.getElementById('maintab-today').classList.contains('active')"), '9: go home did not open Today')
    o = say('show me yesterday'); nocatch(o, 'show me yesterday')
    o = say('am I fasting'); nocatch(o, 'am I fasting')
    # what the phone's recogniser really hears: "heylo" -> halo / hello, "keto" -> key to (checked with real speech-to-text on two clean voices, 17 Dec)
    ev("(()=>{const l=loadLibrary();l.push({name:'Heylo Breakfast',kcal:300,protein:10,carbs:30,fat:10,fibre:2,serving:'1 bowl',servingG:150});l.push({name:'Keto Breakfast',kcal:450,protein:25,carbs:4,fat:35,fibre:2,serving:'1 plate',servingG:250});saveLibrary(l)})()")
    route = lambda t: ev(f"(()=>{{const o=mhMaxRoute({t!r});return {{pick:o.pick||null,rows:o.rows||null}}}})()")
    for t, want in [('log a keto breakfast', 'Keto Breakfast'), ('log a heylo breakfast', 'Heylo Breakfast')]:
        o = route(t); chk(o['pick'] == want, f'11: typed "{t}" should go straight to {want}: {o}')
    for t, want in [('log a key to breakfast', 'Keto Breakfast'), ('log a halo breakfast', 'Heylo Breakfast'), ('log a hello breakfast', 'Heylo Breakfast'), ('log a ketto breakfast', 'Keto Breakfast')]:
        o = route(t); chk(o['rows'] == [want], f'12: heard "{t}" should offer only {want}: {o}')
    # v3.10.1850: best/worst day, and settings/screens Max opens but never changes by voice
    o = say('worst day for protein this month'); chk('200' in o, f'13: worst day for protein not 200: {o[:120]!r}')
    o = say('best day for protein this month'); chk('100' in o, f'13b: best day for protein not 100: {o[:120]!r}')
    cl0 = ev("localStorage.getItem('mh_carb_limit')||JSON.stringify(state.carbLimit||null)")
    for t, word in [('mute', 'Sound'), ('turn off the sound', 'Sound'), ('switch language to french', 'language'), ('set carb limit to 30', 'limits'), ('show last week', 'History'), ('find a recipe with chicken', 'Library')]:
        o = say(t); chk('did not catch' not in o and word.lower() in o.lower(), f'14: "{t}" should answer about {word}: {o[:100]!r}'); ev("try{mhMaxClose()}catch(e){}")
    chk(ev("localStorage.getItem('mh_carb_limit')||JSON.stringify(state.carbLimit||null)") == cl0, '14b: "set carb limit" changed the limit by voice')
    # v3.10.1852: the GKI card's readings are columns Max can answer about
    ev("(function(){const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};state.history.push({date:iso(4),bloodKetones:2.4,bloodGlucose:4.8,gki:2.0,log:[],totals:{kcal:0,protein:0,carbs:0}},{date:iso(5),bloodKetones:1.2,bloodGlucose:5.0,gki:4.17,log:[],totals:{kcal:0,protein:0,carbs:0}});saveState&&saveState();})()")
    o = say('highest ketones this week'); chk('2.4' in o, f'15: highest ketones not 2.4: {o[:120]!r}')
    o = say('lowest glucose this month'); chk('4.8' in o, f'15b: lowest glucose not 4.8: {o[:120]!r}')
    o = say('average gki this week'); chk('3.1' in o, f'15c: average gki not 3.1: {o[:120]!r}')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
