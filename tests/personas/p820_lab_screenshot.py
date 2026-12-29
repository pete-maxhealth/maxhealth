"""Persona 820: lab results read from screenshots (NHS App style list): check screen, units, dates, merge, undo, reload, edit."""
import sys, re, json, urllib.request; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from datetime import datetime, timedelta
from playwright.sync_api import sync_playwright
f = Findings(); BLOCK = re.compile(r'^https?://(?!localhost)')
def fmt(d): return d.strftime('%d/%m/%y')
def onboard(page, cond='general'):
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200)
    page.evaluate("onboardNext(2)"); page.fill('#onboardName', 'Cy'); page.evaluate("onboardNext(3)")
    page.evaluate("obSetSex('male')"); page.fill('#onboardAge', '58'); page.fill('#onboardHeight', '176')
    page.fill('#onboardWeight', '82'); page.fill('#onboardTarget', '78')
    page.evaluate("onboardNext(4)"); page.evaluate("obSetActivity('light')"); page.evaluate("obSetGoal('lose')")
    page.evaluate("onboardNext(5)"); page.evaluate(f"obSetCondition('{cond}')")
    page.evaluate("onboardNext(6)"); page.evaluate("onboardFinish()"); page.wait_for_timeout(1500)
def S(page): return page.evaluate("JSON.parse(localStorage.getItem('maxhealth_v1')||'{}')")
FOOD = {"type": "food", "items": [{"name": "boiled egg", "amount": "2 eggs", "kcal": 156, "protein": 12.6, "fat": 10.6, "carbs": 1.1}], "message": "Two boiled eggs"}
AI_DAY = {"kcal": 2100, "protein": 120, "carbs": 90, "fat": 95, "fibre": 20, "polyols": 0, "breakdown": "Toast, curry, wine"}
SHOT = {"results": [
 {"name": "Cholesterol [Moles/volume] in Se", "value": "4.8", "unit": "mmol/L", "date": "2026-03-02", "flag": "out"},
 {"name": "Glomerular filtration rate in B", "value": "> 90", "unit": "mL/min", "date": "2026-03-02", "flag": "in"},
 {"name": "Mean corpuscular haemoglobin conc", "value": "320", "unit": "g/L", "date": "2026-04-06", "flag": "in"},
 {"name": "Mean corpuscular haemoglob", "value": "30", "unit": "pg", "date": "2026-04-06", "flag": "out"},
 {"name": "Mean corpuscular volume (M", "value": "90", "unit": "fL", "date": "2026-04-06", "flag": "out"},
 {"name": "Haemoglobin (g/L)", "value": "151", "unit": "g/L", "date": "2026-04-06", "flag": "in"},
 {"name": "Red blood cell (RBC) count", "value": "5", "unit": "10*12/L", "date": "2026-04-06", "flag": "out"},
 {"name": "Nucleated red blood cells (RBC)", "value": "0", "unit": "10*9/L", "date": "2026-04-06", "flag": "in"},
 {"name": "Vitamin B12 or cobalamin <b>x</b>", "value": "300", "unit": "pmol/L", "date": "2026-04-06", "flag": ""},
 {"name": "Thyroxine (T4) free [Moles/vo", "value": "15", "unit": "pmol/L", "date": "", "flag": "out"},
 {"name": "Urea nitrogen [Moles/volume]", "value": "4.5", "unit": "mmol/L", "date": "2026-04-06", "flag": "in"},
 {"name": "Haemoglobin (g/L)", "value": "151", "unit": "g/L", "date": "2026-04-06", "flag": "in"},
 {"name": "Unreadable", "value": "??", "unit": "", "date": "2026-04-06", "flag": ""}]}
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []; calls = []
    ctx = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block')
    ctx.route(BLOCK, lambda r: r.abort())
    ctx.route(re.compile(r'^https://www\.gstatic\.com/generate_204'), lambda r: r.fulfill(status=204, body=''))  # the app's online probe: the AI is stubbed below, so the phone is "online"
    def stub(route):
        req = json.loads(route.request.post_data or '{}'); calls.append(req)
        out = SHOT
        route.fulfill(status=200, content_type='application/json', body=json.dumps({"content": [{"type": "text", "text": json.dumps(out)}], "usage": {"input_tokens": 1, "output_tokens": 1}}))
    ctx.route(re.compile(r'^https://api\.anthropic\.com/.*'), stub)
    page = ctx.new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:160])); page.on('dialog', lambda d: d.accept())
    onboard(page)
    page.evaluate("localStorage.setItem('mh_provider','claude');localStorage.setItem('mh_apikey','sk-ant-test-123')"); page.reload(); page.wait_for_timeout(1200)

    lab = lambda: page.evaluate("loadLabResults()")
    page.evaluate("logLabPanel('02/03/26', {total_chol: 5.2}, [], 'GP', {})")
    png = b.new_page(); png.set_viewport_size({'width': 400, 'height': 800}); png.set_content('<p>Made Up Person, number 000</p><p>results</p>'); png.screenshot(path='/tmp/shot_in.png'); png.close()
    def read():
        page.evaluate("openLabPanelModal(null)")
        with page.expect_file_chooser() as fc: page.click('#labPanelModal button:has-text("Read from screenshot")')
        fc.value.set_files(['/tmp/shot_in.png', '/tmp/shot_in.png']); page.wait_for_selector('.lab-cut-top', timeout=8000)
        c0 = len(calls)
        page.locator('.lab-cut-top').first.fill('25'); page.locator('.lab-cut-bottom').first.fill('25'); page.wait_for_timeout(300)
        page.screenshot(path='/tmp/shot_crop.png')
        if len(calls) != c0: f.add('BUG', 'a picture was sent before Read was tapped')
        page.click('#labPanelModal .confirm-new'); page.wait_for_timeout(2500)
        sizes = page.evaluate("async a => Promise.all(a.map(d => new Promise(r => { const i = new Image(); i.onload = () => r([i.width, i.height]); i.src = 'data:image/jpeg;base64,' + d; })))", [x['source']['data'] for x in calls[-1]['messages'][0]['content'] if x['type'] == 'image'])
        if sizes != [[400, 400], [400, 800]]: f.add('BUG', f'the blacked-out part was still sent, or the wrong part was cut: {sizes}')
        if not page.locator('.lab-shot-row').count(): print(page.inner_text('#labPanelModalBody')[:500], errs, len(calls))
    n0 = len(calls); read()
    if len(calls) != n0 + 1: f.add('BUG', 'expected one AI call')
    txt = page.inner_text('#labPanelModalBody')
    if page.locator('.lab-shot-row').count() != 11: f.add('BUG', f"rows {page.locator('.lab-shot-row').count()} (duplicate or unreadable not dropped)")
    for want in ('Already saved for this date: 5.2', 'Date not read', 'Shown as > 90', 'MCHC', 'MCH', 'MCV'):
        if want not in txt: f.add('BUG', 'check screen is missing: ' + want)
    if page.locator('#labPanelModalBody b').count(): f.add('BUG', 'AI text was run as HTML')
    if len(lab()) != 1: f.add('BUG', 'something was saved before Save')
    page.click('#labPanelModal .confirm-new'); page.wait_for_timeout(200)
    if len(lab()) != 1: f.add('BUG', 'saved with a date still missing')
    page.locator('.lab-shot-date').last.fill('2026-03-02'); page.wait_for_timeout(200)
    page.screenshot(path='/tmp/shot_check.png')
    page.click('#labPanelModal .confirm-new'); page.wait_for_timeout(600)
    r = {e['date']: e for e in lab()}
    if sorted(r) != ['02/03/26', '06/04/26']: f.add('BUG', f'dates saved: {sorted(r)}')
    o, n = r.get('02/03/26', {}), r.get('06/04/26', {})
    if o.get('values') != {'total_chol': 5.2, 'egfr': 90, 'ft4': 15}: f.add('BUG', f"March values: {o.get('values')}")
    if n.get('values') != {'mchc': 320, 'mch': 30, 'mcv': 90, 'hb': 151, 'rbc': 5, 'urea': 4.5}: f.add('BUG', f"April values: {n.get('values')}")
    ex = sorted(c['unit'] for c in n.get('custom', []))
    if len(ex) != 2 or 'pmol/L' not in ex: f.add('BUG', f"extras (nucleated, B12 in another unit): {n.get('custom')}")
    page.screenshot(path='/tmp/shot_saved.png')
    page.click('.toast-undo'); page.wait_for_timeout(300)
    if len(lab()) != 1 or lab()[0]['values'] != {'total_chol': 5.2}: f.add('BUG', f'undo did not restore: {lab()}')
    read(); page.locator('.lab-shot-date').last.fill('2026-03-02')
    page.locator('.lab-shot-row', has_text='Total Cholesterol').locator('input[type=checkbox]').check()
    page.click('#labPanelModal .confirm-new'); page.wait_for_timeout(600)
    page.reload(); page.wait_for_timeout(1200)
    r = {e['date']: e for e in lab()}
    if r['02/03/26']['values']['total_chol'] != 4.8 or r['02/03/26']['flags'].get('total_chol') != 'out': f.add('BUG', 'ticked replace or its flag did not persist')
    read(); 
    if page.locator('.lab-shot-row input[type=checkbox]:checked').count() != 1: f.add('BUG', 'a second import ticks results already saved')
    page.evaluate("closeLabPanelModal()"); page.evaluate("openLabPanelModal(loadLabResults().find(e=>e.date==='02/03/26').id)")
    if page.locator('#labPanelModal .confirm-new').inner_text() != 'Save Panel': f.add('BUG', 'manual edit form kept the screenshot button text')
    page.click('#labPanelModal .confirm-new'); page.wait_for_timeout(400)
    if {e['date']: e for e in lab()}['02/03/26']['flags'].get('total_chol') != 'out': f.add('BUG', 'editing a panel dropped the lab flag')
    got = page.evaluate("""[_mmNoData({key:'lab_total_chol', unit:'mmol/L'}, '29/12/26'), _mmNoData({key:'lab_total_chol', unit:'mmol/L'}, '01/01/26'), _mmNoData({key:'weight', unit:'kg'}, '29/12/26')]""")
    if got != ['Last 4.8mmol/L on 02/03/26', 'No data', 'No data']: f.add('BUG', f'compare panel lab wording: {got}')
    page.evaluate("closeLabPanelModal(); switchTabById('manage'); renderLabResultsSettings()")
    if not page.evaluate("!!document.querySelector('#labRange .mh-rg-sel')"): f.add('BUG', 'Lab Results has no standard date range')
    page.evaluate("mhRgSet('labs', 0, 7, 'renderLabResultsSettings')")
    if 'No lab panels in this date range' not in page.evaluate("document.getElementById('labResultsListInner').textContent"): f.add('BUG', 'the range does not filter lab panels')
    page.evaluate("mhRgSet('labs', 0, 0, 'renderLabResultsSettings')")
    if '02/03/26' not in page.evaluate("document.getElementById('labResultsListInner').textContent"): f.add('BUG', 'All time does not show the panels')
    if errs: f.add('BUG', f'page errors: {errs[:3]}')
    b.close()
print('findings', len(f)); sys.exit(1 if f else 0)
