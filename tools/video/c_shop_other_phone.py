"""Clip (4 Dec 2026): Shopping tab > Other phone - keep a second phone's shopping list and cupboards in step by QR codes (free, no internet). Sam demo persona (sample data only). Alba placeholder voice.
Output /home/claude/voice/clip/out_shop_other_phone/c_shop_other_phone.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "Shopping for two, with two phones? Open the Shopping tab and tap Other phone. This is where you keep a second phone in step with your list and your cupboards.",
 "Phone to phone opens the sharing screen. Choose the shopping list and your cupboards, then tap Show codes, and a stream of QR codes plays here. No internet, and no account.",
 "On the other phone, tap Scan codes and hold it steady. It shows a preview first, and what arrives is added to what is there, never swapped in. Do it both ways and the two lists match. Sample data shown. Not medical advice.",
]
SEED = """()=>{ const s=mhShopLoad(); ['Cottage cheese','Greek yoghurt','Eggs','Broccoli'].forEach(n=>{ if(!s.items.find(i=>i.key===mhShopKey(n))) mhShopSetAdd(s,n,'own','',null); }); mhShopSave(s); }"""
def setup(h):
    h.page.reload(); h.wait(3.0); h.page.evaluate("var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'")
    h.page.evaluate(SEED); h.wait(0.5)
def s0(h):
    h.tap('#maintab-log', 1.0); h.tap('#logtab-shop', 1.5); h.wait(1.0)
    if 'show' in h.page.locator('[onclick="mhShopAddToggle()"]').first.inner_text(): h.tap('[onclick="mhShopAddToggle()"]', 1.0)
    h.tap("#view-shop button:has-text('🔄 Other phone')", 2.5)
def s1(h):
    h.tap("#view-shop button:has-text('Phone to phone')", 1.5)
    h.page.evaluate("_mhx.sel={stock:true,list:true}; mhxRender()"); h.wait(1.5)
    h.page.evaluate("document.getElementById('mhXferOverlay').scrollTo({top:300,behavior:'smooth'})"); h.wait(2.0)
    h.tap('button:has-text("Show codes")', 6.0)
def s2(h): h.wait(5.0)
if __name__ == '__main__':
    run_clip('shop_other_phone', LINES, [s0, s1, s2], 'http://localhost:5757/?demo=sam', setup=setup)
