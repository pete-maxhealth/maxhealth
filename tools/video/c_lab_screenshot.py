"""Clip (29 Dec 2026): lab results read from a screenshot. Demo persona Alex; the picture and every result in it are invented. The AI reply is stood in for, so no key is used. Taps only, no typing.
Scenes: the Lab Results card, pick the picture, black out the details, read, check, save, see them in the list.
Output /home/claude/voice/clip/out_lab_screenshot/c_lab_screenshot.mp4"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clip_lib import run_clip
from playwright.sync_api import sync_playwright
LINES = [
 "Got your blood results on your phone? There is no need to type them. Open your lab results, and tap Read from screenshot.",
 "Pick the picture, then slide the black bars over your name and patient number. The covered part never leaves your phone.",
 "Tap Read, and every result is listed for you to check, with its date and whether the lab marked it in range.",
 "Happy? Tap Save. Each result goes under the date of the test, ready to chart next to your food, weight and sleep.",
 "Sample results shown. An AI reads the picture, so check each number. Not medical advice.",
]
ROWS = [('Total cholesterol', '4.8', 'mmol/L', 'out'), ('HDL cholesterol', '1.4', 'mmol/L', 'in'), ('Triglycerides', '1.1', 'mmol/L', 'in'),
        ('HbA1c', '37', 'mmol/mol', 'in'), ('Haemoglobin', '146', 'g/L', 'in'), ('Vitamin B12', '320', 'pmol/L', 'in'), ('Free T4', '15', 'pmol/L', 'in')]
DATE = '2026-12-14'
PIC = '/tmp/lab_sample.png'
def picture():
    rows = ''.join(f'<div style="display:flex;justify-content:space-between;padding:13px 0;border-bottom:1px solid #ccc"><span>{n}</span><b>{v} {u}</b></div>' for n, v, u, _ in ROWS)
    with sync_playwright() as pw:
        b = pw.chromium.launch(); p = b.new_page(viewport={'width': 390, 'height': 620})
        p.set_content(f'<body style="font:16px sans-serif;margin:18px;background:#fff"><div style="height:74px"><b>SAMPLE PERSON</b><br>Patient number 000 000 0000</div><h3 style="margin:6px 0">Sample test results, 14 December 2026</h3>{rows}</body>')
        p.screenshot(path=PIC); b.close()
def setup(h):
    h.page.evaluate("rows => { window.callHealthAI = async () => ({ ok: true, text: JSON.stringify({ results: rows }) }); }", [{'name': n, 'value': v, 'unit': u, 'date': DATE, 'flag': f} for n, v, u, f in ROWS])
    h.page.evaluate("try{var bo=mhBadgesLoad(); bo.on=false; mhBadgesSave(bo);}catch(e){}")
    h.page.evaluate("switchTab('settings', document.getElementById('maintab-settings')); switchSubTab('settings','manage')"); h.wait(1.0)
    h.page.evaluate("(()=>{const c=document.getElementById('labResultsContent'); if(getComputedStyle(c).display==='none') document.getElementById('title-set-labresults').click(); document.getElementById('title-set-labresults').scrollIntoView({block:'start'})})()"); h.wait(1.0)
def s0(h):
    h.wait(3.5)
    with h.page.expect_file_chooser() as fc: h.tap('#labResultsContent button[onclick="labShotPick()"]', 0.3)
    fc.value.set_files([PIC]); h.wait(1.5)
def s1(h):
    h.wait(1.0)
    for v in (3, 6, 9, 12):
        h.page.locator('.lab-cut-top').first.fill(str(v)); h.wait(0.7)
def s2(h):
    h.tap('#labPanelModal .confirm-new', 2.5)
    for y in (220, 440):
        h.page.evaluate(f"(()=>{{let e=document.getElementById('labPanelModalBody'); while(e && !(e.scrollHeight>e.clientHeight+5 && /auto|scroll/.test(getComputedStyle(e).overflowY))) e=e.parentElement; if(e) e.scrollTo({{top:{y},behavior:'smooth'}})}})()"); h.wait(1.4)
def s3(h):
    h.tap("#labPanelModal .confirm-new", 2.0)
    h.page.evaluate("document.getElementById('labResultsListInner').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(3.0)
def s4(h):
    h.page.evaluate("document.getElementById('title-set-labresults').scrollIntoView({behavior:'smooth',block:'start'})"); h.wait(1.0)
    h.tap('#labResultsContent button:has-text("Total Cholesterol")', 3.0)
if __name__ == '__main__':
    picture()
    run_clip('lab_screenshot', LINES, [s0, s1, s2, s3, s4], 'http://localhost:5757/?demo=alex', setup=setup, trim_lead=True)
