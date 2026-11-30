"""Persona 600 (v3.10.1560): the Needs a category screen carries the same Meal type tag (Breakfast / Light lunch / Main meal / Either) as the library edit form and Plan my week; saving writes food.role, Either clears it, survives reload."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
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
    ev("saveLibrary([{id:'b1',name:'White sourdough loaf',kcal:250,protein:9,fat:2,carbs:48,serving:'100g'},{id:'b2',name:'Zzq mush',kcal:100,protein:5,fat:3,carbs:10,serving:'100g'}])")
    ev("window._pendingCategoryReview = loadLibrary().slice(); renderCategoryReviewModal()"); page.wait_for_timeout(300)
    txt = lambda: ev("document.getElementById('categoryReviewModal')?.innerText||''")
    check('screen shows a Meal type row with Breakfast', 'MEAL TYPE' in txt() and 'Breakfast' in txt())
    check('it is the shared control (same buttons as the planner role chips)', ev("[...document.querySelectorAll('#catReviewRole button')].map(b=>b.dataset.v).join()") == 'breakfast,lunch,main,')
    ev("mhRolePick('catReviewRole','breakfast')"); ev("_toggleCategoryReviewChip(document.querySelector('#categoryReviewChips button'), CATEGORY_REVIEW_OPTIONS[0])")
    ev("resolveCategoryReview()"); page.wait_for_timeout(300)
    check('Save & Next stored role breakfast on the first food', ev("loadLibrary().find(x=>x.id==='b1').role") == 'breakfast')
    check('next food starts as Either (no tag)', ev("document.getElementById('catReviewRole')?.dataset.role") == '')
    ev("_toggleCategoryReviewChip(document.querySelector('#categoryReviewChips button'), CATEGORY_REVIEW_OPTIONS[0])"); ev("resolveCategoryReview()"); page.wait_for_timeout(300)
    check('Either leaves the second food without a role', ev("loadLibrary().find(x=>x.id==='b2').role") is None)
    page.reload(); page.wait_for_timeout(1200); ev("document.getElementById('onboardingOverlay')?.remove()")
    check('the tag survives a reload', ev("loadLibrary().find(x=>x.id==='b1').role") == 'breakfast')
    # re-open the first food: the screen shows its current tag, and Either clears it
    ev("window._pendingCategoryReview = [loadLibrary().find(x=>x.id==='b1')]; renderCategoryReviewModal()"); page.wait_for_timeout(200)
    check('re-opening shows the existing tag selected', ev("document.getElementById('catReviewRole').dataset.role") == 'breakfast')
    ev("mhRolePick('catReviewRole','')"); ev("_toggleCategoryReviewChip(document.querySelector('#categoryReviewChips button'), CATEGORY_REVIEW_OPTIONS[0])"); ev("resolveCategoryReview()")
    check('Either clears it again', ev("loadLibrary().find(x=>x.id==='b1').role") is None)
    check('no page errors', not errs, errs)
print('ALL PASS' if not bad else 'FAILED: ' + ', '.join(bad))
