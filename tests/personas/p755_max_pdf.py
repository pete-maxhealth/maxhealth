"""Persona 755 (v3.10.1825): Build a question > Save as PDF, and typed commands that act on the result. The downloaded PDF is read back and checked
for the question, the figure and every weekly value. NOT covered: the phone share sheet; how the PDF looks."""
import sys, re; sys.path.insert(0, __file__.rsplit('/',1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); chk = lambda ok, m: None if ok else f.add('BUG', m)
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    pg = b.new_context(viewport={'width': 360, 'height': 760}, service_workers='block', accept_downloads=True).new_page(); ev = pg.evaluate
    pg.on('pageerror', lambda e: errs.append(str(e)[:150])); pg.on('dialog', lambda d: d.accept())
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    ev("navigator.canShare = undefined; mhMaxOpen(); mhMaxQueryOpen(); document.getElementById('mhQDays').value='90'; document.getElementById('mhQGroup').value='week'; document.getElementById('mhQAs').value='chart'")
    chk(not ev("!!document.getElementById('mhMaxQPdfBtn')"), '1: PDF button before there is a result')
    ev("mhMaxQGo()"); pg.wait_for_timeout(300); chk(ev("!!document.getElementById('mhMaxQPdfBtn')"), '2: no PDF button under the result')
    def text_of(dl):
        p = dl.value.path(); raw = open(p, 'rb').read(); chk(raw[:4] == b'%PDF', '3: not a PDF')
        return ' '.join(m.decode('latin-1') for m in re.findall(rb'\(((?:\\.|[^\\()])*)\) Tj', raw)).replace('\\(', '(').replace('\\)', ')')
    with pg.expect_download() as dl: ev("document.getElementById('mhMaxQPdfBtn').click()")
    t = text_of(dl); vals = ev("mhMaxQRun(mhMaxQRead()).groups.map(g=>(Math.round(g.v*10)/10).toLocaleString()+' g')")
    chk('Average protein' in t and 'by week' in t, f'4: question missing {t[:200]!r}')
    chk(len(vals) > 5 and all(v in t for v in vals), f'5: weekly values missing {vals[:3]}')
    chk(dl.value.suggested_filename.startswith('maxedhealth-question-'), '5b: file name')
    say = lambda s: ev("(s)=>{document.getElementById('mhMaxInput').value=s;mhMaxSubmit()}", s)
    with pg.expect_download() as dl2: say('Save this as a PDF please')
    chk('Average protein' in text_of(dl2), '6: typed "save as PDF" did nothing')
    say('add to report'); pg.wait_for_timeout(500); chk(ev("loadReportProfiles().some(p=>(p.questions||[]).length)"), '7: typed "add to report" did not add it')
    ev("mhMaxQueryOpen()"); say('save this question'); pg.wait_for_timeout(300); chk(ev("loadSavedPrompts().some(p=>p.q&&p.q.group==='week')"), '8: typed save did not save')
    # the saved report's PDF carries the chart for that question
    made = ev("(()=>{const pr=loadReportProfiles().find(p=>(p.questions||[]).length);const secs=mhProfileQuestions(pr);const calls=[];const real=window.mhPdfBars;window.mhPdfBars=(...a)=>{calls.push(a[1].length);return real(...a)};const blob=buildProfileReportPDF(pr,null,'Test',[['Metric']],false,[],secs);window.mhPdfBars=real;return {n:secs.length,pts:(secs[0].series||[]).length,calls,size:blob?blob.size:0}})()")
    chk(made['pts'] > 5 and made['calls'] == [made['pts']] and made['size'] > 2000, f'8b: report PDF has no chart {made}')
    say('show in statistics'); pg.wait_for_timeout(700); chk(ev("getComputedStyle(document.getElementById('mhMaxModal')).display") == 'none', '9: typed statistics did nothing')
    for i in range(4):
        ev("mhMaxOpen(); mhMaxQueryOpen()"); ev("document.querySelectorAll('#mhQExamples .mh-chip')[%d].click()" % i); pg.wait_for_timeout(400)
        chk(ev("!!document.getElementById('mhMaxQPdfBtn') && !!document.getElementById('mhQSayHint')"), f'11: example {i} gave no result')
    chk(ev("(()=>{window._mhMaxQ=null;mhMaxQueryOpen();document.querySelectorAll('#mhQExamples .mh-chip')[2].click();return document.getElementById('mhQJoin').value==='and'&&document.getElementById('mhQWval3').value==='8000'})()"), '12: two-condition example did not fill the form')
    chk(not errs, f'10: page errors {errs[:2]}'); b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
