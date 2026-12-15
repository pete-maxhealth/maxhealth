#!/usr/bin/env python3
"""v3.10.1816: Summary 'Go deeper' chips and routine cross-links. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Go deeper': ['Ir más a fondo', 'Mehr Details', 'Aller plus loin', 'Daha derine in', 'Ir mais fundo', 'Approfondisci', 'Głębiej', 'Dieper'],
 'Insights ›': ['Insights ›', 'Einblicke ›', 'Aperçus ›', 'Öngörüler ›', 'Insights ›', 'Approfondimenti ›', 'Wnioski ›', 'Inzichten ›'],
 'Monthly Summary ›': ['Resumen mensual ›', 'Monatsübersicht ›', 'Résumé mensuel ›', 'Aylık özet ›', 'Resumo mensal ›', 'Riepilogo mensile ›', 'Podsumowanie miesięczne ›', 'Maandoverzicht ›'],
 'This week at a glance ›': ['Esta semana de un vistazo ›', 'Diese Woche auf einen Blick ›', 'Cette semaine en un coup d’œil ›', 'Bu hafta bir bakışta ›', 'Esta semana num relance ›', 'Questa settimana in breve ›', 'Ten tydzień w skrócie ›', 'Deze week in één oogopslag ›'],
 '🕒 Fasting & eating window ›': ['🕒 Ayuno y ventana de comidas ›', '🕒 Fasten & Essensfenster ›', '🕒 Jeûne et fenêtre alimentaire ›', '🕒 Oruç ve yemek penceresi ›', '🕒 Jejum e janela alimentar ›', '🕒 Digiuno e finestra alimentare ›', '🕒 Post i okno żywieniowe ›', '🕒 Vasten & eetvenster ›'],
 '🧭 Your usual meal times & routine ›': ['🧭 Tus horarios de comida habituales y tu rutina ›', '🧭 Deine üblichen Essenszeiten & Routine ›', '🧭 Vos heures de repas habituelles et routine ›', '🧭 Olağan yemek saatlerin ve rutinin ›', '🧭 Os seus horários de refeição habituais e rotina ›', '🧭 I tuoi orari dei pasti abituali e la routine ›', '🧭 Twoje zwykłe pory posiłków i rutyna ›', '🧭 Je gebruikelijke maaltijdtijden & routine ›'],
}
if __name__ == '__main__': apply(T)
