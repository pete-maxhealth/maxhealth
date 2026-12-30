import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Sleep": r("Sueño","Schlaf","Sommeil","Uyku","Sono","Sonno","Sen","Slaap"),
 "Steps": r("Pasos","Schritte","Pas","Adım","Passos","Passi","Kroki","Stappen"),
 "steps": r("pasos","Schritte","pas","adım","passos","passi","kroków","stappen"),
 "Recommended": r("Recomendado","Empfohlen","Recommandé","Önerilen","Recomendado","Consigliato","Zalecane","Aanbevolen"),
 "average": r("media","Durchschnitt","moyenne","ortalama","média","media","średnia","gemiddelde"),
 "No readings in the last 30 days.": r("No hay lecturas en los últimos 30 días.","Keine Werte in den letzten 30 Tagen.","Aucune mesure sur les 30 derniers jours.","Son 30 günde ölçüm yok.","Sem leituras nos últimos 30 dias.","Nessuna lettura negli ultimi 30 giorni.","Brak pomiarów z ostatnich 30 dni.","Geen metingen in de afgelopen 30 dagen."),
})
