"""Chain 2 (5 Dec 2026): Receipt to nutrition. Paste receipt -> matched to your library -> add to cupboards -> Fill everything completes blank figures -> audit.
Maria demo persona, sample data only. Open Food Facts is stubbed with fake products (as c_fill_everything). Output out_chain2_receipt_to_nutrition."""
import sys, os, json, re; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip, sheet
LINES = [
 "From a shop receipt to complete nutrition, without typing a food. Open Log, Shopping, My cupboards, and tap Import.",
 "Paste the receipt text from a supermarket email or order page, and tap Read it. Prices, codes and tax letters are ignored.",
 "Each line is matched to a food in your own library. Check a guess with one tap, then add everything in one go. Anything bought comes off your shopping list.",
 "A food you have never had arrives with gaps. Open the nutrient audit and tap Fill everything. It tags the category, fills the fibre from a matching public product, and only trusts one whose calories, protein and carbs agree with yours.",
 "Every change is marked verify, with looks right or undo. Nothing you already had is overwritten.",
 "Open the audit again, and the lists of gaps have shrunk to what is truly left. Sample data shown. Not medical advice.",
]
def P(name, brand, kcal, p, c, f, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n); return {'product_name': name, 'brands': brand, 'nutriments': d}
DB = {'chicken': [P('Chicken Breast', 'Tesco', 110, 23, 0, 2, fiber_100g=0)],
      'broccoli': [P('Broccoli', 'Waitrose', 34, 2.8, 7, 0.4, fiber_100g=2.6)],
      'greek': [P('Greek Yoghurt', 'Fage', 97, 9, 4, 5, fiber_100g=0)],
      'spinach': [P('Spinach', 'Waitrose', 23, 2.9, 3.6, 0.4, fiber_100g=2.2)],
      'whey': [P('Whey Protein', 'MyProtein', 400, 80, 8, 6, fiber_100g=0)]}
RC = "ASDA STORE 4471\\nCHICKEN BREAST 600G   4.50\\nBROCCOLI 350G   0.89\\nGREEK YOGHURT 500G   1.20\\nSPINACH 200G   1.00\\nWHEY PROTEIN 750G  14.99\\nTOTAL 24.23"
def setup(h):
    def off(r):
        q = r.request.url.split('search_terms=')[1].split('&')[0].split('%20')[0].lower()
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q, [])}))
    h.page.route(re.compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8); h.tap("button:has-text('Turn cupboards')", 1.0)
    h.tap('#view-shop button:has-text("Import")', 1.5)
def s1(h):
    h.page.evaluate("document.getElementById('mhOrdText').value='" + RC + "'.replace(/\\\\n/g,'\\n')"); h.wait(1.5); h.tap("button:has-text('Read it')", 2.5)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(1.2)
    [h.tap("button:has-text('Use this') >> nth=0", 1.0) for _ in range(4) if h.page.locator("button:has-text('Use this')").count()]
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(b=>/^Add \\d+ items/.test(b.innerText.trim()));b&&b.scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap("button:has-text('items to my cupboards')", 2.5)
def s3(h):
    h.page.evaluate("mhNutrientAudit()"); h.wait(1.5)
    h.page.evaluate("var b=document.getElementById('mhAfAll');b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(3.0)
    h.tap('#mhAfAll', 5.5)
def s4(h):
    h.page.evaluate("var m=document.getElementById('mhAuditModal');m&&m.remove()"); h.page.evaluate("switchTabById('library')"); h.wait(1.2)
    h.page.evaluate("var e=[].slice.call(document.querySelectorAll('.library-item')).find(function(x){return /verify/.test(x.textContent)});e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(2.5)
    h.tap('a[onclick*="mhAfVerify"] >> visible=true', 2.5)
def s5(h):
    h.page.evaluate("mhNutrientAudit()"); h.wait(4.5)
run_clip('chain2_receipt_to_nutrition', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=maria', setup=setup, trim_lead=True)
sheet('chain2_receipt_to_nutrition', [3, 10, 20, 30, 42, 52])
