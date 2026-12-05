#!/usr/bin/env python3
"""Adds the v3.10.1614 Non-nutritional library switch strings to lang/*.json (only if absent). Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
HELP = 'Non-nutritional is for things that are not food: soap, bin bags, foil. They stay in your Library, cupboards and shopping list, but are never logged, never counted in your nutrition and never nagged about missing figures. Your old numbers are kept, so switching back to Food brings them back.'
T = {
 'Non-nutritional': ['No nutricional', 'Nicht Nahrung', 'Non alimentaire', 'Gıda değil', 'Não nutricional', 'Non nutrizionale', 'Nieodżywcze', 'Niet-voeding'],
 HELP: [
  'No nutricional es para cosas que no son comida: jabón, bolsas de basura, papel de aluminio. Siguen en tu Biblioteca, despensa y lista de la compra, pero nunca se registran, no cuentan en tu nutrición y nunca se te avisa de cifras que faltan. Tus números anteriores se conservan, así que al volver a Comida reaparecen.',
  'Nicht Nahrung ist für Dinge, die kein Essen sind: Seife, Müllbeutel, Folie. Sie bleiben in Bibliothek, Vorrat und Einkaufsliste, werden aber nie protokolliert, nie in deine Nährwerte eingerechnet und nie wegen fehlender Werte angemahnt. Deine alten Zahlen bleiben erhalten, beim Zurückstellen auf Essen sind sie wieder da.',
  'Non alimentaire sert aux choses qui ne se mangent pas : savon, sacs poubelle, papier aluminium. Elles restent dans votre bibliothèque, vos placards et votre liste de courses, mais ne sont jamais enregistrées, jamais comptées dans votre nutrition et jamais signalées pour des chiffres manquants. Vos anciens chiffres sont conservés : en revenant à Aliment, ils reviennent.',
  'Gıda değil, yiyecek olmayan şeyler içindir: sabun, çöp torbası, alüminyum folyo. Kitaplığınızda, dolabınızda ve alışveriş listenizde kalırlar ama asla kaydedilmez, beslenmenize sayılmaz ve eksik değerler için uyarılmazlar. Eski sayılarınız saklanır, Yiyecek\'e dönünce geri gelir.',
  'Não nutricional é para coisas que não são comida: sabonete, sacos do lixo, película de alumínio. Ficam na tua Biblioteca, despensa e lista de compras, mas nunca são registadas, nunca contam na tua nutrição e nunca te avisam de valores em falta. Os teus números antigos ficam guardados, por isso ao voltar a Comida regressam.',
  'Non nutrizionale è per cose che non sono cibo: sapone, sacchi della spazzatura, alluminio. Restano nella tua Libreria, dispensa e lista della spesa, ma non vengono mai registrate, mai contate nella tua nutrizione e mai segnalate per valori mancanti. I vecchi numeri restano salvati, quindi tornando a Cibo riappaiono.',
  'Nieodżywcze to rzeczy, które nie są jedzeniem: mydło, worki na śmieci, folia aluminiowa. Zostają w Bibliotece, spiżarni i na liście zakupów, ale nigdy nie są rejestrowane, nie liczą się do odżywiania i nie są zgłaszane jako brak danych. Stare liczby są zachowane, więc po powrocie do Jedzenia wracają.',
  'Niet-voeding is voor dingen die geen eten zijn: zeep, vuilniszakken, aluminiumfolie. Ze blijven in je Bibliotheek, voorraad en boodschappenlijst, maar worden nooit gelogd, nooit meegeteld in je voeding en nooit gemeld om ontbrekende waarden. Je oude cijfers blijven bewaard, dus terugzetten naar Eten brengt ze terug.'],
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
