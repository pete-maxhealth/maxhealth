"""Persona 629 (v3.10.1616): the last three untranslated Settings help sentences (step baseline, Gentle nudges, shared-account AI limit with its number) are swapped in all 8 languages."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
bad = []
def check(n, ok, info=''):
    print(('PASS ' if ok else 'FAIL ') + n + (f'  {info}' if info and not ok else ''))
    if not ok: bad.append(n)
K3 = "Normal (shared-account) use carries a limit of 60 calls per day on this device, purely to keep shared costs fair for everyone. Your own key removes that limit entirely, at your own cost instead."
K1 = "Steps beyond a logged walk's own estimated count, and beyond this baseline, are credited as additional \"Easy effort\" activity calories — steps within the baseline add nothing extra, since that's the assumption already built into your calorie target."
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); ctx = br.new_context(service_workers='block'); page = ctx.new_page(); errs = []
    page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.route('**/*', lambda r: r.abort() if not r.request.url.startswith('http://localhost') else r.continue_())
    page.goto('http://localhost:5757/'); page.wait_for_timeout(1200); ev = page.evaluate
    for l in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root}/app/lang/{l}.json', encoding='utf-8'))
        r = ev("""([d,a,b,c]) => { MH_L.dict = d; MH_L.patFor = null; const h=document.createElement('div'); h.innerHTML='<span>'+a+'</span><b>Gentle nudges</b><i>'+b+'</i><u>'+c+'</u>'; document.body.appendChild(h); mhLangWalk(h);
          const t=[...h.children].map(x=>x.textContent); h.remove(); return t; }""", [d, K3, K1, 'x'])
        a, g, k1, _ = r
        check(f'{l}: limit sentence translated, number kept', a != K3 and '60' in a and '{1}' not in a, a[:80])
        check(f'{l}: Gentle nudges translated', g != 'Gentle nudges', g)
        check(f'{l}: step baseline translated, Easy effort label kept', k1 != K1 and 'Easy effort' in k1, k1[:80])
    check('no page errors', not errs, errs[:3])
    br.close()
print('FAILED: ' + ', '.join(bad) if bad else 'ALL PASS'); sys.exit(1 if bad else 0)
