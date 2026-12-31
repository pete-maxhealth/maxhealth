"""Clip (30 Dec 2026): Cocktails and lighter swaps. Alex demo persona, male narrator, taps only, no typing.
Output /home/claude/voice/clip/out_cocktails/c_cocktails.mp4"""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
LINES = [
 "Fancy a cocktail? Open the Drinks card and tap Cocktails and lighter swaps.",
 "Nine classics, each with the International Bartenders Association's measures. The figures come from your own Library.",
 "Open one to see each ingredient and the measure. Change an amount if you pour it differently.",
 "If something isn't in your Library, the app says so and shows the total as at least. It never guesses.",
 "Where your Library has a lighter item, or a smaller measure helps, the app offers a swap.",
 "Log it as made, and it joins your day. Sample data only. Not medical advice.",
]
def top(h): h.page.evaluate("var m=document.querySelector('#mhCocktailModal .app-modal'); if(m) m.scrollTo({top:0,behavior:'smooth'})")
def down(h, px): h.page.evaluate(f"var m=document.querySelector('#mhCocktailModal .app-modal'); if(m) m.scrollBy({{top:{px},behavior:'smooth'}})"); h.wait(1.8)
def s0(h):
    h.tap('#maintab-today', 1.0); h.smooth('#drinksRows', 'center'); h.wait(1.5); h.tap('.mh-ck-open', 1.5)
def s1(h): h.wait(1.5); down(h, 260); down(h, -260)
def s2(h):
    h.tap('.mh-ck-item:has-text("Cuba Libre")', 2.0)
    b = h.page.locator('#mhCocktailModal .mh-ck-amt').first
    if b.count():
        h.tap('#mhCocktailModal .mh-ck-amt >> nth=0', 0.6); h.page.evaluate("mhCkAmt(0, 35)"); h.wait(2.0)
def s3(h): h.smooth('#mhCkTotal', 'center'); h.wait(3.0)
def s4(h): down(h, 320); h.wait(1.5)
def s5(h):
    h.tap('#mhCocktailModal button:has-text("Log as made")', 1.5)
    ok = h.page.locator('.app-modal-btn.confirm:visible')
    if h.page.locator('#mhCocktailModal').count() and ok.count(): ok.last.click(); h.wait(1.5)
def s5_end(h):
    s5(h); h.wait_narr()
    d = h.speak('alba', "If this helped, please like and subscribe."); h.wait(d + 0.4)
run_clip('cocktails', LINES, [s0, s1, s2, s3, s4, s5_end], 'http://localhost:5757/?demo=alex', trim_lead=True)
