"""Persona 680 (v3.10.1692): Max strings in all eight languages: every new key exists in es/de/fr/tr/pt/it/pl/nl with its {0}..{4} slots intact, the average read-out comes out translated with no leftover {n}, the sheet title and tab label stay "MAX" (not "maximum"), the Saved prompts group heading translates.
NOT covered: whether the wording reads well to a native speaker (machine-written, flag for review); Max still only understands English phrases."""
import sys, json, re, os; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
src = open(os.path.join(ROOT, 'tools', 'lang_add_max.py'), encoding='utf-8').read()
ns = {'__file__': os.path.join(ROOT, 'tools', 'lang_add_max.py')}; exec(src.split("if __name__")[0].replace('from lang_lib import apply', 'apply=None'), ns); T = dict(ns['T'])
src2 = open(os.path.join(ROOT, 'tools', 'lang_add_max_everyday.py'), encoding='utf-8').read()
ns2 = {'__file__': os.path.join(ROOT, 'tools', 'lang_add_max_everyday.py')}; exec(src2.split("if __name__")[0].replace('from lang_lib import apply', 'apply=None'), ns2); T.update(ns2['T'])
for l in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
    d = json.load(open(os.path.join(ROOT, 'lang', l + '.json'), encoding='utf-8'))
    miss = [k[:40] for k in T if k not in d]
    chk(not miss, '1: %s missing keys: %s' % (l, miss[:3]))
    for k in T:
        if k in d:
            for ph in set(re.findall(r'\{\d\}', k)):
                if ph not in d[k]: f.add('BUG', '2: %s lost %s in %s' % (l, ph, k[:40]))
# every mhLangT/mhLangF literal in the Max code has a key (in the lang_add tools above or already in lang/es.json)
LANG_ES = json.load(open(os.path.join(ROOT, 'lang', 'es.json'), encoding='utf-8'))
html = open(os.path.join(ROOT, 'maxhealth.html'), encoding='utf-8').read()
a = html.index('function mhMaxAverageQuery'); b = html.index('function mhMaxRoute(text)')
for lit in re.findall(r"mhLang[TF]\('((?:[^'\\]|\\.)*)'", html[a:b]):
    if '\\u' in lit: continue
    lit = lit.replace("\\'", "'")
    if lit not in T and lit not in LANG_ES and lit not in ('Protein', 'Carbs', 'Calories', 'Fat'): f.add('BUG', '3: no translation key for: ' + lit[:60])
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); errs = []
    for lang in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
        pg.on('pageerror', lambda e: errs.append(str(e)[:120]))
        pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(1200)
        ev(f"localStorage.setItem('mh_lang','{lang}')"); pg.reload(); pg.wait_for_timeout(3000)
        ev("""(()=>{localStorage.setItem('mh_target_protein','120');const iso=n=>{const d=new Date();d.setDate(d.getDate()-n);return ('0'+d.getDate()).slice(-2)+'/'+('0'+(d.getMonth()+1)).slice(-2)+'/'+String(d.getFullYear()).slice(2)};state.history=[{date:iso(1),totals:{kcal:2000,protein:100}},{date:iso(2),totals:{kcal:2100,protein:200}}]})()""")
        ev("mhMaxOpen(); document.getElementById('mhMaxInput').value='my protein average against the target'; mhMaxSubmit()"); pg.wait_for_timeout(700)
        o = ev("document.getElementById('mhMaxOut').innerText")
        chk('150' in o and '120' in o and not re.search(r'\{\d\}', o), '4: %s read-out broken: %s' % (lang, o[:160]))
        reply = o.split('\n', 1)[1] if '\n' in o else o
        chk(not re.search(r'\b(average|target|logged days)\b', reply), '5: %s read-out still English: %s' % (lang, reply[:100]))
        chk(ev("document.querySelector('#mhMaxModal [data-nolang]').innerText.trim()") == 'MAX', '6: %s sheet title translated' % lang)
        chk(ev("document.getElementById('mainbtn-max').querySelector('.mh-tl').innerText.trim().toUpperCase()") == 'MAX', '7: %s tab label translated: %s' % (lang, ev("document.getElementById('mainbtn-max').querySelector('.mh-tl').innerText")))
        chk(ev("document.getElementById('mainbtn-max').title") != 'Talk to Max', '8: %s tab tooltip still English' % lang)
        ev("mhMaxClose(); switchTab('log', document.getElementById('maintab-log')); openSavedPromptsManager('quickPrompt')"); pg.wait_for_timeout(400)
        chk('Things you can say to Max' not in ev("document.getElementById('mhSayGroup').innerText"), '9: %s Saved prompts group heading English' % lang)
        ctx.close()
    chk(not errs, 'page errors: ' + str(errs[:3]))
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
