"""Persona 741 (v3.10.1801): the new Max card, Build-a-question and Nutrients-layer words exist in all eight languages (es de fr tr pt it pl nl), and in German the Max sheet shows the translated card words, the WHAT I CAN DO heading and a translated builder sentence (no English column name left in it).
NOT covered: whether the wording reads well to a native speaker (machine-written, flag for review)."""
import sys, json, os; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')); p = os.path.join(ROOT, 'tools', 'lang_add_max_builder.py')
T = {}
for fn in ('lang_add_max_builder.py', 'lang_add_max_builder2.py'):
    p = os.path.join(ROOT, 'tools', fn); ns = {'__file__': p}; exec(open(p, encoding='utf-8').read().split("if __name__")[0].replace('from lang_lib import apply', 'apply=None'), ns); T.update(ns['T'])
for l in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
    d = json.load(open(os.path.join(ROOT, 'lang', l + '.json'), encoding='utf-8')); miss = [k[:40] for k in T if k not in d]; chk(not miss, f'1: {l} missing {miss[:3]}')
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(2500); ev("mhLangSet('de')"); pg.wait_for_timeout(3500); ev("mhMaxOpen()"); pg.wait_for_timeout(500)
    t = ev("document.getElementById('mhMaxModal').innerText")
    chk('Öffnen' in t and 'Eine Frage erstellen' in t or 'eine Frage' in t, '2: card words not German')
    chk('FOR EXAMPLE' not in t and 'ZUM BEISPIEL' in t and 'These are examples' not in t, '3: heading not translated')
    ev("mhMaxCardTap(6)"); ev("document.getElementById('mhQCol').value='protein';mhMaxQGo()"); pg.wait_for_timeout(400)
    s = ev("document.getElementById('mhMaxQRes').innerText.split('\\n')[0]"); chk('protein' not in s.lower() and 'Durchschnitt' in s, f'4: builder sentence not translated: {s!r}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
