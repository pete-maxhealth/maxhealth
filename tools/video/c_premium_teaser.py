"""Clip (3 Dec 2026): Premium teaser: the app's own 'A day of synced data' example (sample numbers, labelled EXAMPLE ONLY in the app). Doris demo persona. No prices, no dates, 'coming soon' only. HOLD: do not publish until Pete approves the Premium wording (BACKLOG). Male narrator (narr.SWAP).
Output /home/claude/voice/clip/out_premium_teaser/c_premium_teaser.mp4"""
import sys; sys.path.insert(0, '/home/claude/maxhealth/tools/video')
from clip_lib import run_clip, sheet
LINES = [
 "MaxedHealth is free, and it stays free. But there is something coming for people who wear a ring or a watch on an Android phone. It is called Premium, and it is coming soon.",
 "Tap the card on Today and you can see, with sample numbers, what one day looks like. A step count arrives by itself in the morning, so Today is never empty.",
 "In the evening a ring and a watch each report their own sleep and steps, and they never agree exactly, as two devices never do.",
 "Premium keeps the one you trust most, flags the difference in plain words, and tags every number with where it came from. A daily check tells you if a source has gone quiet, with the fix.",
 "That is the idea: your devices synced for you, on your own phone. It is coming soon, and you can register your interest from the same screen. Sample data shown. Not medical advice.",
]
HL = '''(a)=>{const rows=[...document.querySelectorAll('#mhPremiumFlow > div > div')].filter(r=>/border-top/.test(r.getAttribute('style')||'')); rows.forEach(r=>{r.style.outline='';r.style.background='';}); a.forEach(i=>{const r=rows[i]; if(r){r.style.outline='2px solid var(--accent)';r.style.background='rgba(45,235,143,0.10)';r.style.borderRadius='8px';}});}'''
def hl(h, idx, wait): h.page.evaluate(HL, idx); h.wait(wait)
def s0(h): h.wait(3.5)
def s1(h):
    h.tap('text=Premium: your ring and watch', 2.0)
    hl(h, [0], 4.0); hl(h, [1], 4.0)
def s2(h):
    hl(h, [2], 5.0); hl(h, [3], 5.0)
def s3(h):
    hl(h, [4], 6.0); hl(h, [5], 6.0)
def s4(h):
    hl(h, [], 0.2); h.page.evaluate("var b=[...document.querySelectorAll('#mhPremiumFlow a')][0]; b.style.outline='3px solid var(--accent)'"); h.wait(6.0)
run_clip('premium_teaser', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=doris')
sheet('premium_teaser', [4, 12, 20, 30, 38])
