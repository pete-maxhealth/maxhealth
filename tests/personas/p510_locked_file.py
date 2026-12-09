"""Persona 510 (v3.10.1434, UNRELEASED, flag mh_xfer_code): Save as locked file (Premium) and Open a locked file (anyone). Invented data. Run from the repo root."""
import sys, re, json, base64, os, tempfile; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
tok = base64.urlsafe_b64encode(json.dumps({'id': 'x', 'tier': 'premium', 'exp': 4102444800}).encode()).decode().rstrip('=') + '.sig'
def boot(br, premium):
    ctx = br.new_context(viewport={'width': 390, 'height': 900}, service_workers='block', accept_downloads=True); pg = ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)[:200])); pg.route(re.compile(r'^https?://(?!localhost)'), lambda r: r.abort())
    pg.goto('http://localhost:5757/'); pg.wait_for_timeout(2500)
    pg.evaluate("state.onboarded=true; saveState(); var o=document.getElementById('onboardingOverlay'); if(o) o.style.display='none'; localStorage.setItem('mh_xfer_code','1')")
    if premium: pg.evaluate("localStorage.setItem('mh_licence', %s)" % json.dumps(tok))
    return ctx, pg, errs
has = lambda pg: any(x.get('name') == 'Invented Locked Loaf' for x in pg.evaluate("loadLibrary()"))
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); sc, sp, se = boot(br, True); rc, rp, re_ = boot(br, False)
    sp.evaluate("var l=loadLibrary(); l.push({name:'Invented Locked Loaf',kcal:250,protein:9,carbs:41,fat:3,per100:true}); saveLibrary(l); mhxOpen(); _mhx.sel={library:true}; mhxRender()"); sp.wait_for_timeout(400)
    t = sp.inner_text('#mhXferOverlay'); 'Save as locked file' in t and 'Open a locked file' in t or f.add('FAIL', 'buttons missing')
    # free user cannot save
    rp.evaluate("mhxOpen()"); rp.wait_for_timeout(300); '(Premium)' in rp.inner_text('#mhXferOverlay') or f.add('FAIL', 'free user: Save not marked Premium')
    rp.evaluate("mhxFileSend()"); rp.wait_for_timeout(300); rp.locator('#appPromptInput').count() and f.add('FAIL', 'free user got a passphrase prompt'); 'Premium' in rp.inner_text('.app-modal-msg') or f.add('FAIL', 'no Premium message'); rp.evaluate("document.getElementById('appModalCancel').click()")
    # too-short passphrase
    sp.evaluate("mhxFileSend()"); sp.wait_for_selector('#appPromptInput'); sp.fill('#appPromptInput', 'short'); sp.click('#appModalConfirm'); sp.wait_for_timeout(500)
    # v1448: an error is red with a warning mark; the red is the app's own --red
    col = sp.evaluate("(()=>{const d=[...document.querySelectorAll('#mhXferOverlay div[role=alert]')].find(e=>e.textContent.includes('too short')); if(!d) return null; const r=getComputedStyle(document.documentElement).getPropertyValue('--red').trim(); const probe=document.createElement('i'); probe.style.color=r; document.body.appendChild(probe); const want=getComputedStyle(probe).color; probe.remove(); return [getComputedStyle(d).color===want, d.textContent.startsWith('⚠') && getComputedStyle(d).borderTopWidth!=='0px']})()")
    col and col[0] and col[1] or f.add('FAIL', 'too-short passphrase message is not red with a warning mark: ' + str(col))
    'too short' in sp.inner_text('#mhXferOverlay') or f.add('FAIL', 'short passphrase accepted')
    # real save
    sp.evaluate("mhxFileSend()"); sp.wait_for_selector('#appPromptInput'); sp.fill('#appPromptInput', 'correct horse battery')
    sp.click('#appModalConfirm'); sp.wait_for_timeout(1500)
    # v1447: the file waits on its own screen; Share and Save are fresh taps and the screen says what happened
    t2 = sp.inner_text('#mhXferOverlay'); all(w in t2 for w in ('Your locked file is ready', 'maxedhealth_locked_', 'different message', 'Share it', 'Save to this phone')) or f.add('FAIL', 'locked-file result screen missing parts: ' + t2[:160])
    with sp.expect_download(timeout=30000) as dl: sp.click('text=Save to this phone')
    sp.wait_for_timeout(300); 'Downloads folder' in sp.inner_text('#mhXferOverlay') or f.add('FAIL', 'screen does not say where the file went')
    # v1449: Chrome's share sheet refuses .json files; Share falls back to the same content as .txt, and a .txt can be opened on the other side
    sp.evaluate("window.__sh=[]; navigator.canShare=d=>!!(d&&d.files&&d.files.every(f=>f.type==='text/plain')); navigator.share=async d=>{if(d&&d.files)window.__sh.push(d.files[0].name+'|'+d.files[0].type)}")
    sp.click('#mhXferOverlay >> text=Share it'); sp.wait_for_timeout(500)
    sh = sp.evaluate("window.__sh"); sh == ['maxedhealth_locked_%s.txt|text/plain' % sp.evaluate("todayStr().replace(/\\//g,'-')")] or f.add('FAIL', 'share did not fall back to .txt: ' + str(sh))
    'Shared' in sp.inner_text('#mhXferOverlay') or f.add('FAIL', 'screen does not say it was shared')
    # v1450: when the share sheet refuses, the screen says why (what the phone supports), so a refusal can be diagnosed from a screenshot
    sp.evaluate("navigator.canShare=()=>false"); sp.click('#mhXferOverlay >> text=Share it'); sp.wait_for_timeout(400)
    tw = sp.inner_text('#mhXferOverlay'); 'Why:' in tw and 'json refused' in tw and 'txt refused' in tw and 'secure page yes' in tw or f.add('FAIL', 'share refusal does not say why: ' + tw[-200:])
    'txt' in (sp.evaluate("document.getElementById('mhxFileIn') ? document.getElementById('mhxFileIn').accept : ''") or sp.evaluate("(mhxBackHome(), document.getElementById('mhxFileIn').accept)")) or f.add('FAIL', 'the file picker does not accept .txt')
    path = os.path.join(tempfile.mkdtemp(), 'locked.json'); dl.value.save_as(path); raw = open(path).read()
    'Invented' in raw and f.add('FAIL', 'plain text in the locked file'); obj = json.loads(raw); obj.get('mhxsealed') == 1 or f.add('FAIL', 'file marker missing')
    # wrong passphrase adds nothing
    rp.evaluate("mhxOpen()"); rp.wait_for_timeout(300); rp.set_input_files('#mhxFileIn', path); rp.wait_for_selector('#appPromptInput'); rp.fill('#appPromptInput', 'wrong passphrase!'); rp.click('#appModalConfirm'); rp.wait_for_timeout(3000)
    has(rp) and f.add('FAIL', 'wrong passphrase added data'); rp.evaluate("_mhx.view") == 'review' and f.add('FAIL', 'wrong passphrase reached the preview')
    # not a locked file
    junk = os.path.join(os.path.dirname(path), 'junk.json'); open(junk, 'w').write('{"hello":1}')
    rp.set_input_files('#mhxFileIn', junk); rp.wait_for_timeout(600); rp.locator('#appPromptInput').count() and f.add('FAIL', 'junk file asked for a passphrase')
    # right passphrase, preview, apply once, undo
    rp.set_input_files('#mhxFileIn', path); rp.wait_for_selector('#appPromptInput'); rp.fill('#appPromptInput', 'correct horse battery'); rp.click('#appModalConfirm'); rp.wait_for_timeout(3500)
    rp.evaluate("_mhx.view") == 'review' or f.add('FAIL', 'no preview after the right passphrase')
    rp.evaluate("mhxDoApply()"); rp.wait_for_timeout(800)
    sum(1 for x in rp.evaluate("loadLibrary()") if x.get('name') == 'Invented Locked Loaf') == 1 or f.add('FAIL', 'food not added exactly once')
    rp.evaluate("mhxUndo()"); rp.wait_for_timeout(800); has(rp) and f.add('FAIL', 'undo did not remove it')
    for e in se + re_: f.add('JS-exception', e)
print('findings', len(f))
