#!/usr/bin/env python3
"""Adds the v3.10.1611 'Demo person closest to you: {0}' string to lang/*.json (only if absent). Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
T = {
 'Demo person closest to you: {0}': ['Persona de la demo más parecida a ti: {0}', 'Demo-Person, die dir am ähnlichsten ist: {0}', 'Personne de la démo la plus proche de vous : {0}', 'Size en yakın demo kişisi: {0}', 'Pessoa da demonstração mais parecida consigo: {0}', 'Persona della demo più simile a te: {0}', 'Osoba z demo najbardziej podobna do Ciebie: {0}', 'Demopersoon die het meest op jou lijkt: {0}'],
}
added = {l: 0 for l in LANGS}
for i, l in enumerate(LANGS):
    p = os.path.join(ROOT, 'lang', l + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    new = []
    for k, v in T.items():
        if len(v) != 8: sys.exit('bad row')
        if k in d: continue
        new.append(json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v[i], ensure_ascii=False)); added[l] += 1
    if not new: continue
    if not raw.endswith('\n}\n'): sys.exit('unexpected file end: ' + l)
    out = raw[:-3] + ',\n' + ',\n'.join(new) + '\n}\n'; json.loads(out); open(p, 'w', encoding='utf-8').write(out)
print('added', added)
