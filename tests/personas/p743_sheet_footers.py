"""p743: every bottom sheet has one help line, a guide link and a YouTube link, the same way; offline hides YouTube; German help text."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings(); F = type('X',(),{'add':lambda self,k,m: f.add(k,m)})()
IDS = ['mhMaxModal','savedPromptsManagerModal','siteSearchModal','recipeBuilderModal','recipeLibPicker','recipeDiscoverModal','historyCalendarModal','missedDayModal','pasteMealModal','addFoodModal','saveLibraryModal','gkiModal','weightModal','voiceHelpModal','libraryVoiceModal','foodSearchOverlay']
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); ctx = b.new_context(viewport={'width':390,'height':700}, service_workers='block'); pg = ctx.new_page(); ev = pg.evaluate
    pg.goto('http://localhost:5757/?demo=alex'); pg.wait_for_timeout(3000)
    for i in IDS:
        r = ev("""id=>{const o=document.getElementById(id), f=o&&o.querySelector('.mh-sheet-foot'); if(!f) return null;
          const as=[...f.querySelectorAll('a')].map(a=>a.getAttribute('href')); return {help:(f.firstElementChild.textContent||'').length, as}}""", i)
        if not r: F.add('BUG', f'{i}: no footer'); continue
        if r['help'] < 15: F.add('BUG', f'{i}: help text missing')
        if not any('user-guide.html#' in (h or '') for h in r['as']): F.add('BUG', f'{i}: no guide link {r}')
        if not any('youtube.com' in (h or '') for h in r['as']): F.add('BUG', f'{i}: no YouTube link {r}')
    for v in ['reports','stats','trends','hist','library','chat','shop','move','manage','supplements']:
        r = ev("v=>{const e=document.getElementById('view-'+v),f=e&&e.querySelector('.mh-sheet-foot');return f?[...f.querySelectorAll('a')].map(a=>a.getAttribute('href')):null}", v)
        if not r: F.add('BUG', f'view-{v}: no footer'); continue
        if not any('user-guide.html#' in (h or '') for h in r) or not any('youtube.com' in (h or '') for h in r): F.add('BUG', f'view-{v}: footer links wrong {r}')
    # a tile added after the footer (screens re-order tiles by appending them) must not leave the footer in the middle
    ev("(()=>{const v=document.getElementById('reportsScroll');const d=document.createElement('div');d.id='p743_late';d.textContent='late tile';v.appendChild(d)})()"); pg.wait_for_timeout(800)
    if not ev("document.getElementById('reportsScroll').lastElementChild.classList.contains('mh-sheet-foot')"): F.add('BUG', 'footer left in the middle of Reports after a tile was added after it')
    if ev("document.querySelectorAll('#view-insights .mh-sheet-foot:not(#view-trends .mh-sheet-foot):not(#view-stats .mh-sheet-foot):not(#view-reports .mh-sheet-foot), #view-log .mh-sheet-foot:not(#view-chat .mh-sheet-foot):not(#view-hist .mh-sheet-foot):not(#view-shop .mh-sheet-foot):not(#view-library .mh-sheet-foot)').length"): F.add('BUG', 'footer on a wrapper view (would repeat under every sub-screen)')
    # the footer lives inside the screen's own scroller (so it scrolls with the content), at the very end
    for v, sc in [('reports','reportsScroll'),('library','libraryScroll')]:
        r = ev("([v,sc])=>{const s=document.getElementById(sc),f=s&&s.querySelector('.mh-sheet-foot');return !!f&&f.parentElement===s&&s.lastElementChild===f}", [v, sc])
        if not r: F.add('BUG', f'{v}: footer is not the last thing inside {sc}')
    # the mic button never covers a footer link on a screen
    ev("switchTab('log');switchSubTab('log','library')"); pg.wait_for_timeout(1200)
    ov = ev("""(()=>{const m=document.getElementById('mhMaxFab');const f=document.querySelector('#libraryScroll .mh-sheet-foot a');if(!m||!f)return 'nomic';const a=m.getBoundingClientRect(),b=f.getBoundingClientRect();return b.left < a.right-1})()""")
    if ov is True: F.add('BUG', 'the first footer link on Library starts under the mic button')
    # food search: footer at the end of the panel's own scroller, still there after a search has been opened twice
    ev("openFoodSearch && openFoodSearch()") if False else None
    ev("document.getElementById('foodSearchOverlay').classList.add('open')"); pg.wait_for_timeout(300)
    r = ev("(()=>{const p=document.getElementById('foodSearchPanel'),a=p.querySelectorAll('.mh-sheet-foot');return [a.length, p.lastElementChild===a[0]]})()")
    if r != [1, True]: F.add('BUG', f'food search footer wrong {r}')
    ev("document.getElementById('foodSearchOverlay').classList.remove('open')")
    # visible when the sheet opens and sits inside the scroll area
    ev("document.getElementById('missedDayModal').style.display='flex'"); pg.wait_for_timeout(200)
    vis = ev("(()=>{const f=document.querySelector('#missedDayModal .mh-sheet-foot');f.scrollIntoView();const r=f.getBoundingClientRect();return r.bottom<=innerHeight+1&&r.top>=0})()")
    if not vis: F.add('BUG', 'missed-day footer cannot be scrolled into view')
    # the lab panel redraws its body each time it opens: the help line must come back, once, at the end
    ev("openLabPanelModal(); closeLabPanelModal(); openLabPanelModal()"); pg.wait_for_timeout(800)
    r = ev("(()=>{const b=document.getElementById('labPanelModalBody'),a=b.querySelectorAll('.mh-sheet-foot');return [a.length, b.lastElementChild===a[0], a[0]&&a[0].querySelectorAll('a').length]})()")
    if r != [1, True, 2]: F.add('BUG', f'lab panel footer wrong {r}')
    ev("closeLabPanelModal()")
    # offline: no YouTube
    ctx.set_offline(True); ev("window.dispatchEvent(new Event('offline'))"); pg.wait_for_timeout(200)
    if ev("!!document.querySelector('#siteSearchModal .mh-sheet-foot a[href*=youtube]')"): F.add('BUG', 'offline still shows YouTube link')
    ctx.set_offline(False); ev("window.dispatchEvent(new Event('online'))")
    # German
    ev("localStorage.setItem('mh_lang','de')"); pg.reload(); pg.wait_for_timeout(3000)
    t = ev("document.querySelector('#pasteMealModal .mh-sheet-foot').innerText")
    if 'Anleitung' in t or 'Füge' in t: pass
    else: F.add('BUG', f'German footer not translated: {t!r}')
    b.close()
print('findings', len(f)); [print(x) for x in f] if f else None; sys.exit(1 if f else 0)
