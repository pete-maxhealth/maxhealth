"""Clip (4 Dec 2026): Sold at - a food sold in two shops stays one entry; the app asks where you will buy it when it is wanted on both shops of one outing. Sam demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_sold_at/c_sold_at.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Some foods you can buy in more than one shop. Open the food in your Library, and under Sold at, tap each shop that sells it. Sold at only appears once you have two or more shops.",
 "The food is still one entry on your shopping list, never a duplicate. Add it to one shop's list, then to the other, and the app stops to ask where you will buy it.",
 "Keep it where it is, and nothing changes. Ask again and move it to the other shop, and it jumps across. Or open the ingredient to change Sold at. Shops you have switched off for this outing are never asked about. Sample data shown. Not medical advice.",
]
SEED = """()=>{ const s=mhShopLoad(); ['Asda','Tesco'].forEach(n=>{ if(!s.shops.includes(n)) s.shops.push(n); if(!s.usualsBy) s.usualsBy={}; if(!s.usualsBy[n]) s.usualsBy[n]=[]; });
  s.items=(s.items||[]).filter(i=>i.key!==mhShopKey('Cottage cheese')); mhShopSave(s);
  const L=loadLibrary(); if(!L.find(x=>/^Cottage cheese/i.test(x.name))) L.push({name:'Cottage cheese',kcal:98,protein:11,carbs:3,fat:4,serving:'100g',gramsPerServing:100}); saveLibrary(L); }"""
def setup(h):
    h.page.reload(); h.wait(3.0); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    h.page.evaluate(SEED)
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-library', 1.0); h.wait(0.8)
    h.page.fill('#librarySearch', ''); h.tap('#librarySearch', 0.5); h.page.type('#librarySearch', 'cott', delay=450); h.wait(1.0)
    h.page.evaluate("(()=>{const i=loadLibrary().findIndex(x=>/^Cottage cheese/i.test(x.name)); openLibraryEdit(i);})()"); h.wait(1.5)
    h.smooth('[id^=lib-edit-sold-]', 'center'); h.wait(1.5)
    h.tap('[id^=lib-edit-sold-] button >> nth=0', 1.0); h.tap('[id^=lib-edit-sold-] button >> nth=1', 1.0); h.wait(1.5)
    h.page.evaluate("(()=>{const i=loadLibrary().findIndex(x=>/^Cottage cheese/i.test(x.name)); saveLibraryEdit(i);})()"); h.wait(1.5)
def s1(h):
    h.page.evaluate("(()=>{const s=mhShopLoad(); s.shop=s.shops[0]; mhShopSetAdd(s,'Cottage cheese','own','',null); mhShopSave(s);})()")
    h.tap('#logtab-shop', 1.0); h.wait(3.0)
    h.page.evaluate("(()=>{const s=mhShopLoad(); s.shop=s.shops[1]; mhShopSetAdd(s,'Cottage cheese','own','',null);})()"); h.wait(3.5)
def s2(h):
    h.wait(2.0); h.tap('#mhClashKeep', 1.5); h.wait(3.0)
    h.page.evaluate("(()=>{const s=mhShopLoad(); s.shop=s.shops[1]; mhShopSetAdd(s,'Cottage cheese','own','',null);})()"); h.wait(3.0)
    h.tap('#mhClashMove', 1.5); h.wait(4.0)
if __name__ == '__main__':
    run_clip('sold_at', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=sam', setup=setup)
