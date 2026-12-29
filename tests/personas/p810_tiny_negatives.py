"""Persona 810 (v3.10.1924): a -0.1 g rounding leftover in the Library reads and saves as 0; real negatives are left to be spotted."""
import sys, re; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(service_workers='block'); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(1500); ev = pg.evaluate
    ev("localStorage.setItem(LIBRARY_KEY, JSON.stringify([{id:'a',name:'Old food',kcal:40,protein:-0.1,carbs:2,fat:-0.1,portion:'100g'},{id:'b',name:'Wrong food',kcal:40,protein:-5,carbs:2,fat:1}]))")
    r = ev("loadLibrary().map(f=>[f.protein,f.fat])")
    check('stored -0.1 reads as 0, a real negative is kept', r == [[0, 0], [-5, 1]], r)
    ev("saveLibrary([{id:'c',name:'New food',kcal:10,protein:-0.1,carbs:-0.05,fat:'-0.1',portion:'100g'}])")
    r = ev("(()=>{const f=JSON.parse(localStorage.getItem(LIBRARY_KEY))[0];return [f.protein,f.carbs,f.fat]})()")
    check('saved as 0', r == [0, 0, 0], r)
    pg.reload(); pg.wait_for_timeout(1500)
    check('still 0 after reload', pg.evaluate("loadLibrary()[0].protein") == 0)
    check('no page errors', not errs, errs)
    br.close()
print('ALL PASS' if not bad else f'FAILED: {bad}'); sys.exit(1 if bad else 0)
