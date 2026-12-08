"""Persona 675 (v3.10.1681): free Max reads your OWN average of a nutrient over the last 7 (or 30) logged days against your OWN target, and leaves "how significant for my condition" to Premium. No AI, nothing logged or changed, no value guessed.
NOT covered: Premium answer, translations, the phone microphone."""
import sys; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
Q = "With my condition and my protein average being slightly above the recommended daily allowance, how significant is the gap?"
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    # known history: 3 recent days, protein 100/200/150 (avg 150), target 120
    ev("""(function(){localStorage.setItem('mh_target_protein','120');
      const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};
      state.history=[{date:iso(1),totals:{kcal:2000,protein:100,carbs:20,fat:100}},{date:iso(2),totals:{kcal:2100,protein:200,carbs:30,fat:110}},{date:iso(3),totals:{kcal:2200,protein:150,carbs:40,fat:120}},{date:iso(7),totals:{kcal:1500,protein:999,carbs:5,fat:5}},{date:iso(20),totals:{kcal:1000,protein:10,carbs:5,fat:5}}]})()""")
    n0 = ev("state.todayLog.length"); h0 = ev("JSON.stringify(state.history)")
    def say(t):
        ev("mhMaxOpen()"); ev(f"document.getElementById('mhMaxInput').value={t!r}; mhMaxSubmit()"); pg.wait_for_timeout(500)
        return ev("document.getElementById('mhMaxOut').innerText")
    o = say(Q)
    chk('150g' in o and '120g' in o and '3 logged days' in o and o.count('Protein')>=1, '1: average 150 vs target 120 over 3 days missing: ' + o[:200])
    chk('30g' in o and '25%' in o and 'above' in o, '2: gap 30g / 25% above missing: ' + o[:200])
    chk('Premium' in o, '3: significance not left to Premium')
    chk('did not catch' not in o, '4: still says did not catch')
    o = say('what is my average protein this month')
    chk('last 30 days' in o and '5 logged days' in o, '5: month window should include day 7 and day 20 (5 days): ' + o[:200])
    o = say('is my calorie average below target')
    chk('kcal' in o and 'target of' in o, '6: calories read-out: ' + o[:200])
    chk(ev("state.todayLog.length") == n0 and ev("JSON.stringify(state.history)") == h0, '7: something was logged or changed')
    ev("state.history=[]"); o = say('how is my protein average against the target')
    chk('no logged days' in o.lower(), '8: empty history message: ' + o[:200])
    o = say('I did not say anything real'); chk('did not catch' in o.lower(), '9: unrelated text should still fall through')
    chk(not errs, '10: page errors ' + str(errs))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
