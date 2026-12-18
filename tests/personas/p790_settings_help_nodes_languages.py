"""p790 (18 Dec 2026): pace bands, activity auto-switch, device CSV steps, Termux battery steps and seven diagnostic-log help texts show translated in all eight packs on the real Settings screen. Works on DOM text nodes (the way the app translates), so inline tags are covered."""
import sys, json; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from harness import *
from playwright.sync_api import sync_playwright
f = Findings()
root_dir = __file__.rsplit('/tests/', 1)[0]
IDS = ['pacebandshelp', 'autoswitchhelp', 'adddevice', 'keeprunning', 'bodycompdebug', 'rolloverdebug', 'logmutationdebug', 'changelog', 'jserrors', 'manualentrylog', 'labelreadlog']
JS = """ids=>{const r={};for(const id of ids){const e=document.getElementById('help-'+id);if(!e){r[id]=null;continue}
 const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);const o=[];let n;while((n=w.nextNode())){const t=n.nodeValue.replace(/\\s+/g,' ').trim();if(t)o.push(t)}r[id]=o}return r}"""
with fresh_server() as root, sync_playwright() as pw:
    b = pw.chromium.launch(); errs = []
    page = b.new_context(viewport={'width': 390, 'height': 844}, service_workers='block').new_page(); page.on('pageerror', lambda e: errs.append(str(e)[:200]))
    page.goto('http://localhost:5757/'); page.wait_for_timeout(3000)
    en = page.evaluate(JS, IDS)
    for i in IDS:
        if not en[i]: f.add('BUG', f'help-{i} not found in English')
    for code in ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']:
        d = json.load(open(f'{root_dir}/lang/{code}.json', encoding='utf-8'))
        page.evaluate(f"localStorage.setItem('mh_lang','{code}');0"); page.goto('http://localhost:5757/'); page.wait_for_timeout(3500)
        got = page.evaluate(JS, IDS)
        for i in IDS:
            if not en[i] or got[i] is None: continue
            for t in en[i]:
                if t not in d: f.add('BUG', f'{code}: no translation for {i}: {t[:40]}')
            shown = ' '.join(got[i]); first = en[i][0]
            if first in d and first in shown and d[first] != first: f.add('BUG', f'{code}: {i} still shows English "{first[:40]}"')
            for t in en[i]:
                if t in d and d[t] != t and d[t] not in shown: f.add('BUG', f'{code}: {i} line not shown translated: {t[:40]}')
    if errs: f.add('BUG', f'page errors {errs[:2]}')
print('findings', len(f)); [print(v) for v in f] if f else None; sys.exit(1 if f else 0)
