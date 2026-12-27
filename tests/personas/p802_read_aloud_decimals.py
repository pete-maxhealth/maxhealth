"""Read aloud keeps every word when the text has decimals (27 Dec 2026: "from 75.6 to 76.0 kilos" was read as "0 kilos")."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import fresh_server
from playwright.sync_api import sync_playwright
T = ["Your weight is up from 75.6 to 76.0 kilos. Good.", "Add 1.5 litres of water.\nThen simmer for 2.5 minutes! Serves 4?", "Protein. You are 53.2 g short, e.g. one shake", "No punctuation 3.5 here"]
bad = []
with fresh_server() as root, sync_playwright() as pw:
    br = pw.chromium.launch(); page = br.new_page(); page.goto('http://localhost:5757/?demo=alex'); page.wait_for_timeout(2500)
    for t in T:
        for fn in ('_splitTextForSpeech(t)', 'mhMaxSpeechChunks(mhMaxSpeechText(t))', 'mhMaxGroupPieces(mhMaxSpeechChunks(mhMaxSpeechText(t)))'):
            out = page.evaluate('t=>' + fn, t)
            if ' '.join(' '.join(out).split()) != ' '.join(t.split()): bad.append((fn, t, out))
    br.close()
for b in bad: print('FAIL', b)
print('findings', len(bad))
