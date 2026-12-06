"""List long English texts in maxhealth.html's static markup that have no entry in lang/fr.json (6 Dec 2026).
Run: python3 tools/lang_missing.py   (text with HTML entities such as &amp; is matched after unescaping)"""
import re, json, html
h = open('maxhealth.html', encoding='utf-8').read()
h = re.sub(r'<(script|style)\b[^>]*>.*?</\1>', '', h, flags=re.S)
keys = set(json.load(open('lang/fr.json', encoding='utf-8')))
txt = [' '.join(html.unescape(t).split()) for t in re.findall(r'>([^<>{}]{50,})<', h)]
miss = [t for t in dict.fromkeys(txt) if re.search(r'[a-z]{4} [a-z]{3}', t) and t not in keys]
print(len(miss), 'long texts with no French entry')
for m in miss: print('-', m[:160])
