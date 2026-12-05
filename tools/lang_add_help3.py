#!/usr/bin/env python3
"""Adds the last three untranslated Settings help sentences (step baseline, Gentle nudges, shared-account AI limit) to lang/*.json (only if absent). Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording. The long AI-use privacy paragraph is deliberately NOT translated (Pete's call, 5 Dec 2026). {1} stands for the daily call limit number."""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
LANGS = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
K1 = "Steps beyond a logged walk's own estimated count, and beyond this baseline, are credited as additional \"Easy effort\" activity calories — steps within the baseline add nothing extra, since that's the assumption already built into your calorie target."
K3 = "Normal (shared-account) use carries a limit of {1} calls per day on this device, purely to keep shared costs fair for everyone. Your own key removes that limit entirely, at your own cost instead."
T = {
 K1: [
  'Los pasos que superan el recuento estimado de un paseo registrado y también esta línea base se añaden como calorías de actividad de "Easy effort"; los pasos dentro de la línea base no suman nada extra, porque ya forman parte de la suposición de tu objetivo de calorías.',
  'Schritte über die geschätzte Schrittzahl eines protokollierten Spaziergangs und über diese Basis hinaus werden als zusätzliche Aktivitätskalorien mit „Easy effort“ angerechnet; Schritte innerhalb der Basis zählen nicht extra, denn sie sind bereits in deinem Kalorienziel eingerechnet.',
  'Les pas au-delà du nombre estimé d’une marche enregistrée, et au-delà de cette base, sont comptés comme des calories d’activité « Easy effort » supplémentaires ; les pas dans la base n’ajoutent rien, car c’est déjà l’hypothèse intégrée à votre objectif calorique.',
  'Kaydedilmiş bir yürüyüşün tahmini adım sayısını ve bu taban değeri aşan adımlar, ek "Easy effort" etkinlik kalorisi olarak sayılır; taban değerin içindeki adımlar fazladan bir şey eklemez, çünkü bu zaten kalori hedefinize dahil edilmiş varsayımdır.',
  'Os passos além da contagem estimada de uma caminhada registada e além desta base são contabilizados como calorias de atividade "Easy effort" adicionais; os passos dentro da base não somam nada extra, porque já fazem parte do pressuposto do teu objetivo de calorias.',
  'I passi oltre il conteggio stimato di una camminata registrata e oltre questa base vengono contati come calorie di attività "Easy effort" aggiuntive; i passi entro la base non aggiungono nulla, perché sono già nell’ipotesi dell’obiettivo calorico.',
  'Kroki ponad szacowaną liczbę z zapisanego spaceru i ponad tę wartość bazową są liczone jako dodatkowe kalorie aktywności „Easy effort”; kroki w ramach wartości bazowej nie dodają nic ekstra, bo to założenie jest już wbudowane w Twój cel kaloryczny.',
  'Stappen boven het geschatte aantal van een gelogde wandeling en boven deze basis worden meegeteld als extra activiteitscalorieën "Easy effort"; stappen binnen de basis voegen niets extra toe, want dat is al de aanname in je caloriedoel.',
 ],
 'Gentle nudges': ['Recordatorios suaves', 'Sanfte Hinweise', 'Rappels discrets', 'Nazik hatırlatmalar', 'Lembretes suaves', 'Promemoria discreti', 'Delikatne przypomnienia', 'Zachte herinneringen'],
 K3: [
  'El uso normal (cuenta compartida) tiene un límite de {1} llamadas al día en este dispositivo, solo para mantener los costes compartidos justos para todos. Tu propia clave elimina ese límite por completo, a tu propio coste.',
  'Die normale Nutzung (geteiltes Konto) ist auf diesem Gerät auf {1} Aufrufe pro Tag begrenzt, nur damit die gemeinsamen Kosten für alle fair bleiben. Mit deinem eigenen Schlüssel entfällt dieses Limit ganz, auf deine eigenen Kosten.',
  'L’utilisation normale (compte partagé) est limitée à {1} appels par jour sur cet appareil, uniquement pour garder des coûts partagés équitables pour tous. Votre propre clé supprime entièrement cette limite, à vos propres frais.',
  'Normal (paylaşımlı hesap) kullanımda bu cihazda günde {1} çağrı sınırı vardır; bu yalnızca ortak maliyetleri herkes için adil tutmak içindir. Kendi anahtarınız bu sınırı tamamen kaldırır, ancak maliyeti size aittir.',
  'A utilização normal (conta partilhada) tem um limite de {1} chamadas por dia neste dispositivo, apenas para manter os custos partilhados justos para todos. A tua própria chave remove esse limite por completo, a teu custo.',
  'L’uso normale (account condiviso) ha un limite di {1} chiamate al giorno su questo dispositivo, solo per mantenere equi i costi condivisi per tutti. La tua chiave personale elimina del tutto il limite, a tue spese.',
  'Zwykłe korzystanie (konto wspólne) ma na tym urządzeniu limit {1} wywołań dziennie, wyłącznie po to, by wspólne koszty były uczciwe dla wszystkich. Twój własny klucz całkowicie znosi ten limit, na Twój koszt.',
  'Normaal gebruik (gedeeld account) heeft op dit apparaat een limiet van {1} aanroepen per dag, alleen om de gedeelde kosten eerlijk te houden voor iedereen. Met je eigen sleutel vervalt die limiet helemaal, op eigen kosten.',
 ],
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
