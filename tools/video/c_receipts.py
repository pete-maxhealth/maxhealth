"""Clip (batch B, 27 Nov 2026): Receipts fill your cupboards (paste; file and photo named). Maria demo persona. Out out_receipts/c_receipts.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip
LINES = [
 "Fill your cupboards from a receipt, and never type a food. Open Shopping, My Cupboards, and tap Import.",
 "Paste the receipt text from a supermarket email or order page, and tap Read It. Or choose a file, or take a photo of the paper receipt, and the app reads that instead.",
 "Prices, codes and tax letters are ignored. Each line is matched to a food in your own library, so Chicken Breast 600 grams becomes the chicken you already know.",
 "Check a guess with one tap, search for a better match, or ask the AI to choose from your own foods. A food you have never had can be added as new.",
 "Then add everything in one go. The shop you chose is remembered, and anything you bought comes off your shopping list.",
 "Your cupboards are full, counted in the right units, with pack sizes. Sample data shown. Not medical advice.",
]
RC = """ASDA STORE 4471\\nCHICKEN BREAST 600G   4.50\\nBROCCOLI 350G   0.89\\nGREEK YOGHURT 500G   1.20\\nSPINACH 200G   1.00\\nWHEY PROTEIN 750G  14.99\\nTOTAL 24.23"""
def s0(h):
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 0.8); h.tap("button:has-text('Turn cupboards')", 1.0)
    h.tap('#view-shop button:has-text("Import")', 1.5)
def s1(h):
    h.page.evaluate("document.getElementById('mhOrdText').value='" + RC + "'.replace(/\\\\n/g,'\\n')"); h.wait(1.5); h.tap("button:has-text('Read it')", 2.0)
def s2(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(1.2); [h.tap("button:has-text('Use this') >> nth=0", 1.0) for _ in range(4) if h.page.locator("button:has-text('Use this')").count()]
def s3(h):
    h.tap("button:has-text('Match') >> nth=0", 1.5); h.page.keyboard.press('Escape'); h.wait(1.0)
    h.page.evaluate("[...document.querySelectorAll('button')].find(b=>/Add this one/.test(b.innerText))?.scrollIntoView({block:'center'})"); h.wait(1.5)
def s4(h):
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(b=>/^Add \\d+ items/.test(b.innerText.trim()));b&&b.scrollIntoView({block:'center'})"); h.wait(1.5)
    h.tap("button:has-text('items to my cupboards')", 2.5)
def s5(h):
    h.page.evaluate("window.scrollTo({top:0})"); h.wait(0.8); h.tap('#view-shop button:has-text("←")', 1.0); h.tap("button:has-text('My cupboards')", 3.0)
run_clip('receipts', LINES, [s0, s1, s2, s3, s4, s5], 'http://localhost:5757/?demo=maria')
