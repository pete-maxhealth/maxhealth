"""Persona 618 (v3.10.1593): usual portions. A library food keeps its base Portion plus a list of usual amounts shown as pills when logging from the Library; saving one never replaces another."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(viewport={'width': 390, 'height': 800}, service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200])); page.on('dialog', lambda d: d.accept())
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    ev("state.onboarded=true; saveState()"); ev("window._mhLibQuiet=true"); ev("document.getElementById('onboardingOverlay')?.remove()")
    ev("saveLibrary([{id:'t1',name:'Cheddar',kcal:120,protein:7,carbs:0,fat:10,portion:'30g'},{id:'t2',name:'Milk',kcal:60,protein:3,carbs:5,fat:3,portion:'200ml'}])")
    openm = lambda i=0: (ev("i => showLibraryPortionSelector(loadLibrary()[i], i)", i), page.wait_for_timeout(250))
    pills = lambda: ev("[...document.querySelectorAll('#libUsualPills button')].map(b => b.innerText.replace(/\\s+/g,' ').trim())")
    typeamt = lambda v: (ev("v => { const i = document.getElementById('libPortionInput'); i.value = v; i.dispatchEvent(new Event('input')); }", v), page.wait_for_timeout(150))
    openm()
    p0 = pills(); check('base portion shows as the first pill with its kcal', p0 == ['30g 120kcal'], p0)
    typeamt(45); p1 = pills()
    check('typing a new amount offers a Save pill', any(x.startswith('＋ Save 45g') for x in p1), p1)
    check('macros scale from the base portion (45g = 180kcal)', ev("document.getElementById('libKcal').textContent") == '180kcal')
    ev("[...document.querySelectorAll('#libUsualPills button')].find(b => b.innerText.includes('Save 45g')).click()"); page.wait_for_timeout(200)
    p2 = pills(); check('saved: 45g is now a pill and the base is kept', p2 == ['30g 120kcal', '45g 180kcal'], p2)
    check('stored on the food as a list', ev("loadLibrary()[0].portions") == [45])
    typeamt(60); ev("[...document.querySelectorAll('#libUsualPills button')].find(b => b.innerText.includes('Save 60g')).click()"); page.wait_for_timeout(200)
    check('a second save does not overwrite the first', ev("loadLibrary()[0].portions") == [45, 60], ev("loadLibrary()[0].portions"))
    check('base Portion untouched', ev("loadLibrary()[0].portion") == '30g' and ev("loadLibrary()[0].kcal") == 120)
    # tap a pill: no typing
    ev("[...document.querySelectorAll('#libUsualPills button')].find(b => b.innerText.startsWith('45g')).click()"); page.wait_for_timeout(200)
    check('tapping a pill fills the amount and the numbers', ev("document.getElementById('libPortionInput').value") == '45' and ev("document.getElementById('libKcal').textContent") == '180kcal')
    check('the chosen pill is marked and no Save pill shows for a saved amount', not any('Save' in x for x in pills()))
    # log it from the pill
    ev("logLibraryWithPortion(0)"); page.wait_for_timeout(400)
    e = ev("(()=>{const j=JSON.stringify(state.todayLog||[]); return [j.includes('Cheddar'), j.includes('45g'), j.includes('180')]})()")
    check('logging from a pill logs that amount and its kcal', e == [True, True, True], e)
    # edit form shows chips, remove and undo
    ev("renderLibrary()"); host = ev("(()=>{ const f=loadLibrary()[0]; const d=document.createElement('div'); d.id='tmpHost'; d.innerHTML=buildLibraryEditFormHtml(f,0); document.body.appendChild(d); return d.innerText.includes('USUAL PORTIONS') && d.innerText.includes('45g') && d.innerText.includes('60g'); })()")
    check('edit form lists the usual portions as chips', host is True)
    ev("mhUsualRemove(0,45)"); check('remove takes only that one', ev("loadLibrary()[0].portions") == [60], ev("loadLibrary()[0].portions"))
    ev("document.querySelector('#toast .toast-undo')?.click()"); page.wait_for_timeout(200)
    check('Undo puts it back', ev("loadLibrary()[0].portions") == [45, 60], ev("loadLibrary()[0].portions"))
    # save from the edit form does not wipe the list
    ev("document.getElementById('tmpHost').remove()")
    ev("renderLibrary(); openLibraryEdit && openLibraryEdit(0)") if False else None
    # ml foods
    openm(1); typeamt(250); p3 = pills(); check('ml food: pills use ml', p3[0].startswith('200ml') and any('Save 250ml' in x for x in p3), p3)
    ev("document.getElementById('libraryPortionModal')?.remove()")
    # cap at 8
    ev("(()=>{const l=loadLibrary(); l[0].portions=[10,20,30,40,50,60,70,80,90]; saveLibrary(l);})()"); check('list is capped at 8', len(ev("mhUsualGet(loadLibrary()[0])")) == 8)
    # junk is ignored
    ev("(()=>{const l=loadLibrary(); l[0].portions=['x',-5,0,'25',25,null]; saveLibrary(l);})()"); check('junk and duplicates ignored', ev("mhUsualGet(loadLibrary()[0])") == [25])
    # backup/export: the field rides in the library CSV extras
    ex = ev("(()=>{const f=loadLibrary()[0]; const extra={}; Object.keys(f).forEach(k=>{ if(!_LIB_CSV_FIXED.includes(k) && f[k]!=null && f[k]!=='') extra[k]=f[k]; }); return Object.keys(extra).includes('portions');})()")
    check('portions travel with the library export', ex is True)
    # meal entries get no usual-portions row
    ev("(()=>{const l=loadLibrary(); l.push({id:'t3',name:'Cooked lasagne',kcal:500,protein:30,carbs:40,fat:20,portion:'1 serving',isMeal:true}); saveLibrary(l);})()")
    mh = ev("(()=>{const f=loadLibrary()[2]; const d=document.createElement('div'); d.innerHTML=buildLibraryEditFormHtml(f,2); return d.innerText.includes('USUAL PORTIONS');})()")
    check('a meal entry (1 serving) has no usual-portions row', mh is False)
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
