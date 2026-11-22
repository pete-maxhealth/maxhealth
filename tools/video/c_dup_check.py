"""Clip: duplicate check when adding a food by hand (shopping list). Sam demo, sample cupboard food. Alba. Output /home/claude/voice/clip/out_dup_check/c_dup_check.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "You already hold beef stock cubes, tucked away in Filtered. Later, you type the same thing in a different order.",
 "Add a food, type it your way, and press Add.",
 "MaxedHealth stops and asks first. It tells you what you already hold, and where it is.",
 "Add it anyway, or cancel. Nothing is added until you decide, so your cupboards stay tidy.",
 "The same check runs on receipts and CSV imports, and the exact food you already have is never questioned. Sample data shown.",
]
def setup(h):
    p = h.page
    p.evaluate("mhStockTrack('Beef Stock Cubes',{base:'g',shop:'Asda'}); mhStockSetLevel(mhShopKey('Beef Stock Cubes'),60); (()=>{const o=mhStockLoad(), k=mhShopKey('Beef Stock Cubes'); o.items[k].held=true; mhStockSave(o)})()")
    p.evaluate("mhShopOpen()"); h.wait(0.8)
def s0(h): h.wait(3)
def s1(h):
    h.tap('[onclick*="mhShopAddKind(\'food\')"]', 0.8); h.tap('#mhShopOwn', 0.3)
    h.page.type('#mhShopOwn', 'Stock cubes beef', delay=110); h.wait(0.8)
def s2(h): h.tap('[onclick="mhShopAddOwn()"]', 3)
def s3(h): h.wait(2.5); h.tap('#appModalConfirm', 1.5)
def s4(h): h.wait(3)
run_clip('dup_check', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=sam', setup=setup)
