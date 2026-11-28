"""Clip (28 Nov 2026): fill missing nutrient figures automatically (v3.10.1551/1552). Demo persona, sample data only; the food-database answers are invented sample products. Taps only.
Output /home/claude/voice/clip/out_fill_gaps/c_fill_gaps.mp4"""
import sys, json; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Missing fibre, iron or other figures used to mean checking foods one by one. Now it is one tap. Open the nutrient audit, and every food with figures missing is listed, all ticked for you.",
 "Tap fill. MaxedHealth looks each food up in a public food database, and only trusts a product whose calories, protein and carbs agree with yours. Anything it is not sure of is simply left for you.",
 "Everything it filled is marked verify on the food, with one tap for looks right, or undo. Nothing you already had is overwritten, and nothing is ever guessed.",
 "It also runs by itself when you log a food, finish a shop, or bring in an import, so the gaps close as you go. And you can switch that off. Sample data shown. Not medical advice.",
]
def P(name, brand, kcal, p, c, f, **n):
    d = {'energy-kcal_100g': kcal, 'proteins_100g': p, 'carbohydrates_100g': c, 'fat_100g': f}; d.update(n); return {'product_name': name, 'brands': brand, 'nutriments': d}
DB = {'oats': [P('Porridge Oats', 'Quaker', 372, 13, 60, 7, fiber_100g=10, iron_100g=0.0046)],
      'red': [P('Red Lentils', 'Napolina', 358, 24, 50, 2, fiber_100g=11, iron_100g=0.0075)],
      'spinach': [P('Spinach', 'Waitrose', 23, 2.9, 3.6, 0.4, fiber_100g=2.2, iron_100g=0.0027)],
      'brown': [P('Brown Rice', 'Tilda', 360, 7.5, 76, 2.8, fiber_100g=3.5, iron_100g=0.0015)],
      'almonds': [P('Almonds', 'Whitworths', 600, 21, 9, 52, fiber_100g=12, iron_100g=0.0037)]}
def setup(h):
    def off(r):
        q = r.request.url.split('search_terms=')[1].split('&')[0].split('%20')[0].lower()
        r.fulfill(status=200, content_type='application/json', body=json.dumps({'products': DB.get(q, [])}))
    h.page.route(__import__('re').compile(r'^https://world\.openfoodfacts\.org/cgi/search'), off)
    h.page.evaluate("""saveLibrary([
      {id:'g1',name:'Oats',kcal:370,protein:13,carbs:60,fat:7,portion:'100g',per100g:true},
      {id:'g2',name:'Red lentils',kcal:355,protein:24,carbs:50,fat:2,portion:'100g',per100g:true},
      {id:'g3',name:'Spinach',kcal:23,protein:2.9,carbs:3.6,fat:0.4,portion:'100g',per100g:true},
      {id:'g4',name:'Brown rice',kcal:360,protein:7.5,carbs:76,fat:2.8,portion:'100g',per100g:true},
      {id:'g5',name:'Almonds',kcal:600,protein:21,carbs:9,fat:52,portion:'100g',per100g:true},
      {id:'g6',name:'Gran soup',kcal:90,protein:4,carbs:9,fat:4,portion:'1 bowl'}]); try{renderLibrary()}catch(e){}""")
    h.wait(0.8)
def s0(h):
    h.page.evaluate("mhNutrientAudit()"); h.wait(1.0)
    h.page.evaluate("var m=document.getElementById('mhAuditModal');var d=m&&m.querySelector('details');if(d)d.open=true"); h.wait(3.0)
def s1(h):
    h.page.evaluate("var b=document.getElementById('mhAfGo');b&&b.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(1.0)
    h.tap('#mhAfGo', 5.0)
def s2(h):
    h.page.evaluate("var m=document.getElementById('mhAuditModal');m&&m.remove()"); h.page.evaluate("switchTabById('library')"); h.wait(1.2)
    h.page.evaluate("var e=[].slice.call(document.querySelectorAll('.library-item')).find(function(x){return /verify/.test(x.textContent)});e&&e.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(2.5)
    h.tap('a[onclick*="mhAfVerify"] >> visible=true', 2.0)
def s3(h):
    h.page.evaluate("window.scrollBy({top:260,behavior:'smooth'})"); h.wait(2.0)
    h.page.evaluate("mhNutrientAudit()"); h.wait(1.0)
    h.page.evaluate("var m=document.getElementById('mhAuditModal');var l=m&&[].slice.call(m.querySelectorAll('label')).find(function(x){return /automatically when/.test(x.textContent)});l&&l.scrollIntoView({block:'center',behavior:'smooth'})"); h.wait(4.0)
run_clip('fill_gaps', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=carol', setup=setup)
