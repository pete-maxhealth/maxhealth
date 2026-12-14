#!/usr/bin/env python3
"""v3.10.1778: Max phrases for the Compare and Timing advice tiles. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
'Reading your comparison now.': ['Leyendo tu comparación ahora.', 'Ich lese deinen Vergleich jetzt.', 'Je lis ta comparaison maintenant.', 'Karşılaştırmanı şimdi okuyorum.', 'A ler a tua comparação agora.', 'Sto leggendo il tuo confronto.', 'Czytam teraz Twoje porównanie.', 'Ik lees je vergelijking nu.'],
'Timing advice needs some meals logged with times first.': ['Para el consejo de horarios primero hay que registrar algunas comidas con su hora.', 'Für Timing-Tipps müssen zuerst einige Mahlzeiten mit Uhrzeit erfasst sein.', 'Les conseils de timing demandent d\'abord quelques repas enregistrés avec leur heure.', 'Zamanlama tavsiyesi için önce saatiyle kaydedilmiş birkaç öğün gerekir.', 'O conselho de horários precisa primeiro de algumas refeições registadas com a hora.', 'Il consiglio sugli orari richiede prima alcuni pasti registrati con l\'orario.', 'Porada o porach posiłków wymaga najpierw kilku posiłków zapisanych z godziną.', 'Voor timingadvies moeten eerst enkele maaltijden met tijd zijn gelogd.'],
'Reading your meal times now.': ['Leyendo tus horarios de comida ahora.', 'Ich lese jetzt deine Mahlzeitenzeiten.', 'Je lis tes heures de repas maintenant.', 'Öğün saatlerini şimdi okuyorum.', 'A ler os teus horários de refeições agora.', 'Sto leggendo i tuoi orari dei pasti.', 'Czytam teraz Twoje pory posiłków.', 'Ik lees je maaltijdtijden nu.'],
}
if __name__ == '__main__': apply(T)
