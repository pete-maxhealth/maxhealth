#!/usr/bin/env python3
"""18 Dec 2026 (v3.10.1886): the photo-estimate comparison card's 'Margin of error' line and its help panel (the line and the panel are separate text nodes since the help moved behind a '?', so the old single-sentence keys never matched). Pattern keys use {1}..{3}. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
EN = dict(m='Margin of error about ±{1} kcal/day.', g='The gap is inside the noise, so the photo estimates cannot be shown to be off.', b='Burn implied by the later period: {1} vs {2} kcal/day in the baseline', a=' (adjusted {3} kcal/day for the steps difference)')
L = {
 'es': ('Margen de error de unos ±{1} kcal/día.', 'La diferencia está dentro del ruido, así que no se puede demostrar que las estimaciones por foto fallen.', 'Gasto implícito en el período reciente: {1} frente a {2} kcal/día en la referencia', ' (ajustado {3} kcal/día por la diferencia de pasos)'),
 'de': ('Fehlerspanne etwa ±{1} kcal/Tag.', 'Die Abweichung liegt im Rauschen, die Foto-Schätzungen lassen sich also nicht als falsch nachweisen.', 'Aus dem späteren Zeitraum abgeleiteter Verbrauch: {1} gegenüber {2} kcal/Tag im Basiszeitraum', ' (angepasst {3} kcal/Tag wegen des Schrittunterschieds)'),
 'fr': ('Marge d’erreur d’environ ±{1} kcal/jour.', 'L’écart reste dans le bruit, donc on ne peut pas démontrer que les estimations par photo sont fausses.', 'Dépense déduite de la période récente : {1} contre {2} kcal/jour dans la référence', ' (ajusté de {3} kcal/jour pour la différence de pas)'),
 'tr': ('Hata payı yaklaşık ±{1} kcal/gün.', 'Fark gürültünün içinde kalıyor, bu yüzden fotoğraf tahminlerinin yanlış olduğu gösterilemez.', 'Son dönemin ima ettiği harcama: {1} kcal/gün; başlangıç dönemi: {2} kcal/gün', ' (adım farkı için {3} kcal/gün düzeltildi)'),
 'pt': ('A margem de erro é de cerca de ±{1} kcal/dia.', 'A diferença está dentro do ruído, por isso não dá para mostrar que as estimativas por foto estão erradas.', 'Gasto implícito no período mais recente: {1} contra {2} kcal/dia na linha de base', ' (ajustado {3} kcal/dia pela diferença de passos)'),
 'it': ('Il margine di errore è di circa ±{1} kcal/giorno.', 'La differenza rientra nel rumore, quindi non si può dimostrare che le stime da foto siano sbagliate.', 'Consumo implicito nel periodo più recente: {1} contro {2} kcal/giorno nel periodo di base', ' (corretto di {3} kcal/giorno per la differenza di passi)'),
 'pl': ('Margines błędu to około ±{1} kcal/dzień.', 'Różnica mieści się w szumie, więc nie da się wykazać, że szacunki ze zdjęć są błędne.', 'Spalanie wynikające z późniejszego okresu: {1} wobec {2} kcal/dzień w okresie bazowym', ' (skorygowano o {3} kcal/dzień z powodu różnicy w krokach)'),
 'nl': ('De foutmarge is ongeveer ±{1} kcal/dag.', 'Het verschil valt binnen de ruis, dus er is niet aan te tonen dat de foto-schattingen afwijken.', 'Verbruik dat uit de latere periode volgt: {1} tegenover {2} kcal/dag in de basisperiode', ' (aangepast met {3} kcal/dag voor het stappenverschil)'),
}
order = ['es', 'de', 'fr', 'tr', 'pt', 'it', 'pl', 'nl']
def build(fn_en, fn_l):
    return fn_en(EN['m'], EN['g'], EN['b'], EN['a']), [fn_l(*L[c]) for c in order]
forms = [lambda m, g, b, a: m, lambda m, g, b, a: g + ' ' + b + '.', lambda m, g, b, a: g + ' ' + b + a + '.', lambda m, g, b, a: b + '.', lambda m, g, b, a: b + a + '.']
T = {}
for fn in forms:
    k, v = build(fn, fn); T[k] = v
apply(T)
