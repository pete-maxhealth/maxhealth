"""Clip (batch A, 27 Nov 2026): Shopping list: tap foods from your own library, split by shop, tick off, copy. Doris demo persona. Output out_shopping_list/c_shopping_list.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "A shopping list that builds itself from what you already know. Open Log, then Shopping, and Add from My Foods.",
 "Every ingredient you have saved is here, grouped by type. Tap plus add on what you need. Chicken, broccoli and almonds, and not one word typed.",
 "Back on the list, everything is sorted into aisles, so you walk the shop once.",
 "Shop at more than one place? Add another shop, even a butcher, and each shop keeps its own list.",
 "In the shop, tick things as they go into the basket. Copy the list any time to send it to someone else.",
 "When you are done, Shopping Complete empties the basket and tops up your cupboards. Sample data shown. Not medical advice.",
]
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 1.0); h.tap("button:has-text('My foods')", 1.2)
def s1(h):
    for n in ('Chicken breast, grilled', 'Broccoli, steamed', 'Almonds'):
        h.page.evaluate("n=>{const r=[...document.querySelectorAll('#view-shop *')].find(e=>e.children.length<4&&e.innerText&&e.innerText.trim().startsWith(n));if(r){const b=r.closest('div')&&[...r.closest('div').parentElement.querySelectorAll('button,span,div')].find(x=>/add/i.test(x.innerText||'')&&x.innerText.length<10);(b||r).scrollIntoView({block:'center'});}}", n)
        h.tap(f"text={n} >> xpath=ancestor::*[contains(., '+ add')][1] >> text=+ add", 0.7)
def s2(h):
    h.tap("button:has-text('Back to the list')", 1.5); h.tap('text=MEAT & FISH', 1.0); h.tap('text=FRUIT & VEG', 1.2)
def s3(h):
    h.tap("button:has-text('+ Shop'), button:has-text('＋ Shop')", 0.8); h.page.keyboard.type('Butchers', delay=200); h.wait(0.5)
    h.page.keyboard.press('Enter'); h.wait(1.5)
def s4(h):
    h.page.evaluate("console.log([...document.querySelectorAll('#view-shop [onclick*=mhShopToggle]')].length)")
    h.tap('#view-shop [onclick*=mhShopToggle] >> nth=0', 1.0); h.page.evaluate("var e=document.querySelectorAll('#view-shop [onclick*=mhShopToggle]')[0];e&&e.click()"); h.wait(1.8)
def s5(h): h.wait(2.5)
run_clip('shopping_list', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=doris')
