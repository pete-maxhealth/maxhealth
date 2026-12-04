#!/usr/bin/env python3
"""Adds the v3.10.1600 "Try it first" strings to lang/*.json. Only adds keys that are absent.
Column order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording, not native-speaker checked (same as the other packs)."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
T = {
 'Try it first': ['Pruébalo primero', 'Zuerst ausprobieren', 'Essayez d’abord', 'Önce deneyin', 'Experimente primeiro', 'Provalo prima', 'Najpierw wypróbuj', 'Probeer het eerst'],
 'Try it in the demo': ['Pruébalo en la demo', 'In der Demo ausprobieren', 'Essayer dans la démo', 'Demoda deneyin', 'Experimente na demonstração', 'Provalo nella demo', 'Wypróbuj w wersji demo', 'Probeer het in de demo'],
 'Watch it on video': ['Míralo en vídeo', 'Im Video ansehen', 'Voir la vidéo', 'Videoda izleyin', 'Veja em vídeo', 'Guardalo in video', 'Zobacz na filmie', 'Bekijk het in een video'],
 'Read how it works': ['Lee cómo funciona', 'So funktioniert es: nachlesen', 'Lire comment ça marche', 'Nasıl çalıştığını okuyun', 'Leia como funciona', 'Leggi come funziona', 'Przeczytaj, jak to działa', 'Lees hoe het werkt'],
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
