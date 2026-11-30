"""Overview clip: "Everything this free app does" (30 Nov 2026, Pete: update the 45-second clip, cover all the killer features, extend if needed).
Alex demo persona, sample data only. Male narrator (narr.SWAP), quiet music added afterwards. About 60 s, one short beat per headline feature, nothing typed but a few letters.
Every step is wrapped so a missing control skips that beat instead of aborting the recording; check the contact sheet before publishing."""
import sys, os, json; from datetime import datetime, timedelta, timezone; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from clip_lib import run_clip, sheet
LINES = [
 "Everything this free app does, in about a minute. No account, and it stays on your phone.",
 "Log a meal from a few letters of your own library, or say it. New foods come from a barcode, a label photo, or AI.",
 "It fills missing fibre and iron for you, and one Nutrients card shows your whole day.",
 "Plan my week fills seven days from your cupboards. Pick your own meals where you like.",
 "Your cupboards count themselves down as you log, and a receipt photo puts the whole shop away.",
 "Ask for a recipe, say one, or photograph a whiteboard, and it becomes a recipe with its numbers.",
 "Trends, Compare and Statistics put food, weight and sleep side by side.",
 "Steps, workouts and sleep sit together on Move, and the sources are reconciled for you.",
 "Fasting times itself. Ask your own data a question, and take the answer to your appointment.",
 "You choose what a carer or clinician sees. Nothing is shared unless you tick it.",
 "Free, private, in nine languages. Link on screen. Sample data shown. Not medical advice.",
]
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c_workouts.py'), encoding='utf-8').read()
exec(_src[_src.index('d1 = '):_src.index('def s0')])     # the invented walk and ring session, and setup(h)
def ok(f):
    def w(h):
        try: f(h)
        except Exception as e: print('SKIPPED beat:', f.__name__, str(e)[:90], flush=True); h.wait(1.5)
    return w
def js(h, code, sec=0.8): h.page.evaluate(code); h.wait(sec)
def closeall(h): js(h, "(()=>{for(const f of ['closeFoodSearch','mhWeekClose','mhWoClose','closeSavedPromptsManager']){try{window[f]&&window[f]()}catch(e){}}})()", 0.5)
def P(name, brand, kcal, p, c, f, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n); return {'product_name': name, 'brands': brand, 'nutriments': d}
# invented sample products, the same ones the Fill-the-gaps clip uses; the demo library has no fibre or iron figures of its own
DB = {'oats': [P('Porridge Oats', 'Quaker', 372, 13, 60, 7, fiber_100g=10, iron_100g=0.0046)],
      'spinach': [P('Spinach', 'Waitrose', 23, 2.9, 3.6, 0.4, fiber_100g=2.2, iron_100g=0.0027)],
      'almonds': [P('Almonds', 'Whitworths', 600, 21, 9, 52, fiber_100g=12, iron_100g=0.0037)]}
def setup2(h):
    setup(h)
    def off(r):
        q = r.request.url.split('search_terms=')[1].split('&')[0].split('%20')[0].lower()
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q, [])}))
    h.page.route(__import__('re').compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
    h.page.evaluate("""(()=>{const l=loadLibrary(); const add=[{id:'ov1',name:'Oats',kcal:370,protein:13,carbs:60,fat:7,portion:'100g',per100g:true},{id:'ov2',name:'Spinach',kcal:23,protein:2.9,carbs:3.6,fat:0.4,portion:'100g',per100g:true},{id:'ov3',name:'Almonds',kcal:600,protein:21,carbs:9,fat:52,portion:'100g',per100g:true}]; saveLibrary(l.concat(add)); try{renderLibrary()}catch(e){}})()""")
    h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
@ok
def s0(h): h.tap('#maintab-today', 0.6); h.tap('#todaytab-dash', 0.6); h.wait(2.0)
@ok
def s1(h):
    h.tap('#maintab-log', 0.9); h.tap('#searchBtn', 0.8); h.page.fill('#foodSearchInput', 'egg'); h.wait(1.4)
    h.tap('#foodSearchPanel >> text=Egg, boiled', 1.0); h.tap('text=60g (1 egg)', 0.9); h.tap('button:has-text("LOG →")', 1.8)
def quick(h, sel, pause=0.8):
    """Like h.tap but gives up after 4 s, so one missing control never costs 30 s."""
    try:
        el = h.page.locator(sel).first; el.wait_for(state='visible', timeout=4000); el.click(timeout=4000); h.wait(pause); return True
    except Exception as e:
        print('quick miss:', sel, str(e)[:60], flush=True); return False
def logfood(h, q, label):
    h.page.evaluate("var m=document.getElementById('mhAuditModal'); if(m) m.remove(); document.getElementById('maintab-log').click()"); h.wait(0.7)
    h.page.evaluate("document.getElementById('searchBtn').click()"); h.wait(0.7); h.page.fill('#foodSearchInput', q, timeout=8000); h.wait(1.2)
    quick(h, '#foodSearchPanel >> text="' + label + '"', 1.0)
    quick(h, 'button:has-text("100g"):not(:has-text("per"))', 0.6)
    quick(h, 'button:has-text("LOG →")', 1.3)
@ok
def s2(h):
    closeall(h); h.page.evaluate("mhNutrientAudit()"); h.wait(1.0)
    h.page.evaluate("var m=document.getElementById('mhAuditModal');var d=m&&m.querySelector('details');if(d)d.open=true"); h.wait(1.0)
    h.page.evaluate("var b=document.getElementById('mhAfGo');b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(0.8)
    h.tap('#mhAfGo', 3.5); h.page.evaluate("var m=document.getElementById('mhAuditModal');m&&m.remove()"); h.wait(0.4); print('after fill: logtab', h.page.locator('#maintab-log').is_visible(), h.page.evaluate("document.body.className+' | '+[...document.querySelectorAll('[style*=fixed]')].filter(e=>e.offsetParent!==null||getComputedStyle(e).display!=='none').map(e=>e.id||e.className).slice(0,6).join(',')"), flush=True)
    logfood(h, 'oats', 'Oats'); logfood(h, 'spinach', 'Spinach'); logfood(h, 'almonds', 'Almonds'); closeall(h)
    h.tap('#maintab-today', 0.9); h.tap('#todaytab-dash', 0.6); h.smooth('#dashSection-fibre', 'start'); h.wait(3.0)
@ok
def s3(h):
    h.page.evaluate("mhWeekStart()"); h.wait(5.0)
@ok
def s4(h):
    closeall(h); h.tap('#maintab-log', 0.9); h.tap('#logtab-shop', 1.2); h.wait(3.5)
@ok
def s5(h):
    h.tap('#logtab-log', 0.9); h.wait(4.0)
@ok
def s6(h):
    h.tap('#maintab-insights', 1.2); h.wait(5.0)
@ok
def s7(h):
    h.tap('#maintab-today', 0.9); h.tap('#todaytab-move', 1.0); h.smooth('#moveWorkoutsCard', 'start'); h.wait(4.0)
@ok
def s8(h):
    h.tap('#maintab-today', 0.9); h.tap('#todaytab-dash', 0.6); h.smooth('#dashSection-fasting', 'start'); h.wait(3.0)
@ok
def s9(h):
    h.tap('#maintab-settings', 0.9); h.tap('#settingstab-manage', 0.8)
    js(h, "var w=document.getElementById('set-carer-wrap'); if(w&&w.style.display==='none') toggleSection('set-carer','set-carer-wrap','set-carer-icon')", 0.5)
    h.smooth('#title-set-carer'); h.tap('#shareRoles >> text=PT or coach', 1.0); h.wait(2.0)
@ok
def s10(h): h.wait(4.5)
run_clip('overview', LINES, [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10], 'http://localhost:5757/?demo=alex', setup=setup2, trim_lead=True)
sheet('overview', [2, 8, 16, 26, 32, 38, 44, 50, 56, 62])
