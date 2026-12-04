#!/usr/bin/env python3
"""Adds the v3.10.1605 "More videos on YouTube" string to lang/*.json. Only adds keys that are absent.
Column order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording, not native-speaker checked (same as the other packs)."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
T = {
 'More videos on YouTube': ['Más vídeos en YouTube', 'Mehr Videos auf YouTube', 'Plus de vidéos sur YouTube', 'YouTube’da daha fazla video', 'Mais vídeos no YouTube', 'Altri video su YouTube', 'Więcej filmów na YouTube', 'Meer video’s op YouTube'],
}
added = {l: 0 for l in LANGS}
for i, l in enumerate(LANGS):
    p = os.path.join(ROOT, 'lang', l + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    new = []
    for k, v in T.items():
        if len(v) != 8: sys.exit('bad row: ' + k[:40])
        if k in d: continue
        new.append(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v[i], ensure_ascii=False)); added[l] += 1
    if not new: continue
    if not raw.endswith('\n}\n'): sys.exit('unexpected file end: ' + l)
    out = raw[:-3] + ',\n' + ',\n'.join(new) + '\n}\n'
    json.loads(out)
    open(p, 'w', encoding='utf-8').write(out)
print('added', added)
