"""Clip (batch A, 27 Nov 2026): Move your cupboards and shopping list to a new phone (Cupboards > Move to another device > Phone to phone). Sam demo persona (not Bill: Bill carries PEMFit branding). Out out_stock_move/c_stock_move.mp4"""
import sys; sys.path.insert(0, '/home/claude/mh_main/tools/video')
from clip_lib import run_clip
LINES = [
 "Got a new phone, or sharing the kitchen? Your cupboards and your shopping list can move with you. Open Shopping, then My Cupboards.",
 "Tap Move to Another Device, and Phone to Phone. This is the same by-code transfer you use for the rest of your data.",
 "Send shows a short code and a picture, and the other phone scans or types it. The key half of the code never leaves your two devices.",
 "The other phone shows a preview first, so nothing is replaced until you say. Receiving is free for everyone. Sample data shown. Not medical advice.",
]
SEED = """()=>{mhStockTrack('Eggs',{base:'each',pack:6,shop:'Asda'});mhStockTrack('Greek yoghurt, 0% fat',{base:'g',pack:500,serving:150,shop:'Asda'});mhStockSetLevel(mhShopKey('Eggs'),6);mhStockSetLevel(mhShopKey('Greek yoghurt, 0% fat'),400);mhShopRender();}"""
STOCK = "mhStockSave({enabled:true,items:{eggs:{key:'eggs',name:'Eggs',base:'each',pack:6,level:6},greek_yoghurt_0_fat:{key:'greek_yoghurt_0_fat',name:'Greek yoghurt, 0% fat',base:'g',pack:500,serving:150,level:400}},ledger:[],imports:[]}); try{mhShopCardRender()}catch(e){}; 0"
def s0(h):
    h.page.evaluate(STOCK); h.wait(0.5)
    h.tap('#maintab-log', 0.8); h.tap('#logtab-shop', 0.8); h.tap("button:has-text('My cupboards')", 1.5)
    h.wait(1.5)
def s1(h): h.tap('text=Move to another device', 1.5); h.tap('text=/Phone to phone/', 2.5)
def s2(h):
    h.page.evaluate("var b=[...document.querySelectorAll('button')].find(x=>/Show codes/.test(x.innerText));b&&b.click()"); h.wait(3.5)
def s3(h): h.wait(3.5)
run_clip('stock_move', LINES, [s0, s1, s2, s3], 'http://localhost:5757/?demo=sam', trim_lead=True)
