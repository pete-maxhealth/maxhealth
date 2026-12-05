#!/usr/bin/env python3
"""Adds the new Premium Today-card headline and body (v3.10.1617) to lang/*.json (only if absent). Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
T = {
 '⭐ Premium: more of it, done for you': ['⭐ Premium: más de todo, hecho por ti', '⭐ Premium: mehr davon, für dich erledigt', '⭐ Premium : plus de tout, fait pour vous', '⭐ Premium: daha fazlası, senin yerine yapılır', '⭐ Premium: mais de tudo, feito por ti', '⭐ Premium: più di tutto, fatto per te', '⭐ Premium: więcej, zrobione za Ciebie', '⭐ Premium: meer ervan, voor je gedaan'],
 'From a meal idea to the plate, and the analysis that joins your food, sleep, exercise and weight into one picture. Premium automates more of it, with optional watch, ring or scales sync. See what is coming →': [
  'De una idea de comida al plato, y el análisis que une tu comida, sueño, ejercicio y peso en una sola imagen. Premium automatiza más, con sincronización opcional de reloj, anillo o báscula. Mira lo que viene →',
  'Von der Mahlzeitenidee bis auf den Teller, und die Analyse, die Essen, Schlaf, Bewegung und Gewicht zu einem Bild verbindet. Premium automatisiert mehr davon, mit optionaler Synchronisierung von Uhr, Ring oder Waage. Sieh, was kommt →',
  'De l’idée de repas jusqu’à l’assiette, et l’analyse qui réunit votre alimentation, sommeil, exercice et poids en une seule image. Premium en automatise davantage, avec synchronisation facultative de montre, bague ou balance. Voir ce qui arrive →',
  'Yemek fikrinden tabağa kadar ve beslenmeni, uykunu, egzersizini ve kilonu tek bir tabloda birleştiren analiz. Premium bunun daha fazlasını otomatikleştirir; isteğe bağlı saat, yüzük veya tartı senkronizasyonu da var. Neler geleceğine bak →',
  'Da ideia de refeição ao prato, e a análise que junta a tua alimentação, sono, exercício e peso numa só imagem. O Premium automatiza mais, com sincronização opcional de relógio, anel ou balança. Veja o que vem por aí →',
  'Dall’idea di un pasto al piatto, e l’analisi che unisce alimentazione, sonno, esercizio e peso in un unico quadro. Premium ne automatizza di più, con sincronizzazione facoltativa di orologio, anello o bilancia. Scopri cosa arriva →',
  'Od pomysłu na posiłek do talerza oraz analiza, która łączy jedzenie, sen, ćwiczenia i wagę w jeden obraz. Premium automatyzuje więcej, z opcjonalną synchronizacją zegarka, pierścienia lub wagi. Zobacz, co nadchodzi →',
  'Van maaltijdidee tot bord, en de analyse die eten, slaap, beweging en gewicht tot één beeld samenvoegt. Premium automatiseert meer, met optionele synchronisatie van horloge, ring of weegschaal. Bekijk wat eraan komt →'],
}
for i, l in enumerate(LANGS):
    p = os.path.join(ROOT, 'lang', l + '.json'); raw = open(p, encoding='utf-8').read(); d = json.loads(raw)
    new = [json.dumps(k, ensure_ascii=False) + ': ' + json.dumps(v[i], ensure_ascii=False) for k, v in T.items() if k not in d]
    if not new: continue
    if not raw.endswith('\n}\n'): sys.exit('unexpected file end: ' + l)
    raw = raw[:-3].rstrip() + ',\n' + ',\n'.join(new) + '\n}\n'
    json.loads(raw); open(p, 'w', encoding='utf-8').write(raw); print(l, len(new))
