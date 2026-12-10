"""Persona 699 (v3.10.1737): custom badges. Add your own badge (name, emoji, measure, at least/at most, target, days in a row or days in a month, count past days or not), earned levels kept, odd targets warn first and add on the second press, weight target far below latest weight warns about losing too much or too fast, cap of 6, remove + Undo, German form labels."""
import sys, json; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    for w, h in [(360, 560), (412, 740)]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
        pg.goto('http://localhost:5757/?demo=doris'); pg.wait_for_timeout(2500)
        ev("mhBadgesSet(true)"); ev("document.getElementById('mhBadgeOverlay')?.remove()"); ev("mhBadgesRefresh(true)"); pg.wait_for_timeout(300)
        chk('Add your own badge' in ev("document.getElementById('badgesRows').textContent"), f'{w}: add button on the card')
        def fill(name, measure, dr, target, mode='streak', past=True, emoji='🎯'):
            ev("""(a) => { document.getElementById('badgeForm').style.display === 'block' || mhBadgeFormToggle(); const g = i => document.getElementById(i);
              g('bdName').value = a[0]; g('bdMeasure').value = a[1]; mhBadgeMeasureChanged(); g('bdDir').value = a[2]; g('bdTarget').value = a[3]; g('bdMode').value = a[4]; g('bdPast').checked = a[5]; g('bdEmoji').value = a[6]; }""", [name, measure, dr, target, mode, past, emoji])
        # a target everyone passes: protein at least 1 g, from history
        fill('Eat protein', 'protein', 'min', 20, 'streak', True, '🥩'); ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(400)
        l = ev("mhBadgesLoad().custom || []")
        chk(len(l) == 1 and l[0]['emoji'] == '🥩' and l[0]['name'] == 'Eat protein', f'{w}: custom badge stored ({l})')
        txt = ev("document.getElementById('badgesRows').textContent")
        chk('Eat protein' in txt and 'now · best' in txt, f'{w}: shows on the card with progress')
        it = ev("mhBadgesLoad().items['%s']" % l[0]['id'])
        chk(it and it.get('best', 0) >= 1, f'{w}: counted from past days (best {it and it.get("best")})')
        # past days off: only today counts, so best <= 1
        fill('Fresh start', 'protein', 'min', 20, 'streak', False); ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(300)
        l = ev("mhBadgesLoad().custom"); fresh = [x for x in l if x['name'] == 'Fresh start']
        chk(fresh and ev("mhBadgesLoad().items['%s'].best" % fresh[0]['id']) <= 1, f'{w}: count past days off starts from today')
        # odd target warns first, adds on second press
        n0 = len(ev("mhBadgesLoad().custom"))
        fill('Big walk', 'steps', 'min', 100000); ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(200)
        chk(len(ev("mhBadgesLoad().custom")) == n0 and 'outside what most people aim for' in ev("document.getElementById('bdMsg').textContent") and 'anyway' in ev("document.getElementById('bdAddBtn').textContent"), f'{w}: 100000 steps warns and waits')
        ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(300)
        chk(len(ev("mhBadgesLoad().custom")) == n0 + 1, f'{w}: second press adds it anyway')
        # weight far below latest weight warns about too much / too fast
        lw = ev("(state.history||[]).map(d=>parseFloat(d.weight)).filter(v=>v>0)[0] || 0")
        if lw:
            fill('Lose lots', 'weight', 'max', round(lw * 0.7)); ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(200)
            chk('too quickly' in ev("document.getElementById('bdMsg').textContent") and 'care team' in ev("document.getElementById('bdMsg').textContent"), f'{w}: weight warning mentions too much, too fast and the care team')
        # month mode
        fill('Month steps', 'water', 'min', 500, 'month'); ev("mhBadgeCustomAdd()"); pg.wait_for_timeout(300)
        chk(any(x['mode'] == 'month' for x in ev("mhBadgesLoad().custom")), f'{w}: month mode saved')
        # cap of 6
        for i in range(6): fill('Extra%d' % i, 'protein', 'min', 20); ev("mhBadgeCustomAdd()")
        pg.wait_for_timeout(300)
        chk(len(ev("mhBadgesLoad().custom")) == 6 and 'most you can have' in ev("document.getElementById('badgesRows').textContent"), f'{w}: capped at 6 ({len(ev("mhBadgesLoad().custom"))})')
        # remove + Undo
        cid = ev("mhBadgesLoad().custom[0].id"); ev("mhBadgeCustomDelete('%s')" % cid); pg.wait_for_timeout(200)
        chk(len(ev("mhBadgesLoad().custom")) == 5, f'{w}: remove works')
        ev("document.querySelector('#toast .toast-undo').click()"); pg.wait_for_timeout(300)
        chk(len(ev("mhBadgesLoad().custom")) == 6 and ev("!!mhBadgesLoad().items['%s']" % cid), f'{w}: Undo brings it back with its earned levels')
        # layout inside the screen
        chk(ev("(() => { const r = document.getElementById('dashSection-badges').getBoundingClientRect(); return r.right <= innerWidth + 1; })()"), f'{w}: card inside the screen width')
        # German labels
        de = json.load(open('lang/de.json'))
        pg.evaluate("d => { MH_L.dict = Object.assign(MH_L.dict || {}, d); MH_L.code = 'de'; }", de)
        ev("mhBadgesRefresh(true)"); ev("document.getElementById('badgeForm') && (document.getElementById('badgeForm').style.display='none')"); ev("mhBadgeFormToggle()")
        chk('Mindestens' in ev("document.getElementById('badgeForm').textContent") and 'Belohnung' in ev("document.getElementById('badgeForm').textContent"), f'{w}: form in German')
        ctx.close()
    chk(not errs, f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
