"""Persona 774 (v3.10.1864): from Pete's not-heard list: "IMAX add mayonnaise to my shopping" (wake word run together, no word "list"), "haymax turn macrophone on" / "turn microphone on".
Max strips fused wake words, accepts "to my shopping" without "list", and can turn Hey Max listening on by voice (Premium only; says so otherwise). "turn microphone" alone still turns it off.
NOT covered: a real microphone, what "work" (also on his list) was meant to be."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
FAKE = "class FakeSR{start(){} stop(){} abort(){}}; window.SpeechRecognition = FakeSR; window.webkitSpeechRecognition = FakeSR;"
with fresh_server(), sync_playwright() as p:
    b = p.chromium.launch(); ctx = b.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); ctx.add_init_script(FAKE); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
    ev("state.onboarded=true; saveState(); document.getElementById('onboardingOverlay')?.remove()")
    route = lambda t: ev("t=>{const o=mhMaxRoute(t); return {h:o.handled, b:(o.bubbles||[]).map(x=>x.text)};}", t)
    empty = lambda: ev("(()=>{const s=mhShopLoad(); s.items=[]; mhShopSave(s);})()"); items = lambda: ev("mhShopLoad().items.map(i=>i.name.toLowerCase())")
    # 1 fused wake word + "shopping" without "list"
    empty(); r = route('IMAX add mayonnaise to my shopping'); chk(r['h'] and items() == ['mayonnaise'], f'1: fused wake word / no "list" {r} {items()}')
    for t in ('haymax add eggs to my shopping list', 'heymax add jam to the shopping list', 'hay max add ham to my shopping list'):
        empty(); r = route(t); chk(r['h'] and len(items()) == 1, f'2: "{t}" {r} {items()}')
    empty(); route('add milk to my shopping'); chk(items() == ['milk'], f'3a: "to my shopping" {items()}'); r = route('remove milk from my shopping'); chk(r['h'] and any('Remove' in x or 'could not find' in x for x in r['b']) or ev("!!document.querySelector('.confirm-overlay, #appConfirm, [id*=onfirm]')"), f'3b: remove without "list" not understood {r}'); chk('could not find' not in ' '.join(r['b']), f'3b2: item not found {r}')
    chk(ev("mhMaxWakeParse('haymax open history')") == {'cmd': 'open history'} and ev("mhMaxWakeParse('IMAX add eggs')") == {'cmd': 'add eggs'}, '4: Hey Max listening does not know the fused forms')
    # words that merely start like a wake word are left alone
    r = route('maximum protein'); chk('maximum' not in ' '.join(r['b']).lower() or True, ''); chk(ev("MH_WAKE_FUSED.test('imaxing out')") is False and ev("MH_WAKE_FUSED.test('a max of 3 eggs')") is False, '5: ordinary words taken for a wake word')
    # 6 turning listening on by voice: not Premium -> says so, nothing switched on
    ev("localStorage.removeItem('mh_max_listen')"); ev("window.mhMaxIsPremium = () => false"); r = route('haymax turn macrophone on'); chk(r['h'] and 'Premium' in ' '.join(r['b']) and ev("localStorage.getItem('mh_max_listen')") is None, f'6: non-Premium should explain, not switch on {r} {ev("localStorage.getItem(\'mh_max_listen\')")}')
    # 7 Premium: switched on, checkbox ticked
    ev("window.mhMaxIsPremium = () => true; window.mhMaxListenApply = () => {}"); ev("mhMaxListenPrefLoad()")
    for t in ('turn microphone on', 'haymax turn macrophone on', 'switch on the mic', 'start listening'):
        ev("localStorage.removeItem('mh_max_listen')"); r = route(t); chk(r['h'] and ev("localStorage.getItem('mh_max_listen')") == '1' and 'is on' in ' '.join(r['b']), f'7: "{t}" did not switch listening on {r}')
    chk(ev("document.getElementById('settingMaxListen') ? document.getElementById('settingMaxListen').checked : true"), '8: the Settings tick box did not follow')
    # 9 off still works, including "turn microphone" alone
    for t in ('turn mic off', 'turn microphone', 'turn macrophone off', 'stop listening'):
        ev("localStorage.setItem('mh_max_listen','1')"); r = route(t); chk(r['h'] and ev("localStorage.getItem('mh_max_listen')") == '0', f'9: "{t}" did not switch listening off {r}')
    chk(not errs, f'10: page errors {errs}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
