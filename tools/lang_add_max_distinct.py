#!/usr/bin/env python3
"""16 Dec 2026 (v3.10.1819): Build a question, 'different values' and 'notes containing'. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'different values': ['valores distintos', 'verschiedene Werte', 'valeurs différentes', 'farklı değer', 'valores diferentes', 'valori diversi', 'różne wartości', 'verschillende waarden'],
 'Number of different values of': ['Número de valores distintos de', 'Anzahl verschiedener Werte für', 'Nombre de valeurs différentes pour', 'Farklı değer sayısı:', 'Número de valores diferentes de', 'Numero di valori diversi di', 'Liczba różnych wartości:', 'Aantal verschillende waarden van'],
 'NOTES': ['NOTAS', 'NOTIZEN', 'NOTES', 'NOTLAR', 'NOTAS', 'NOTE', 'NOTATKI', 'NOTITIES'],
 'notes containing': ['notas que contienen', 'Notizen mit', 'notes contenant', 'notlarda geçen', 'notas que contêm', 'note che contengono', 'notatki zawierające', 'notities met'],
 'containing this text (optional)': ['que contengan este texto (opcional)', 'mit diesem Text (optional)', 'contenant ce texte (facultatif)', 'bu metni içeren (isteğe bağlı)', 'com este texto (opcional)', 'con questo testo (facoltativo)', 'zawierające ten tekst (opcjonalnie)', 'met deze tekst (optioneel)'],
 'Statistics cannot filter by note text yet. Clear the NOTES box first.': ['Estadísticas aún no puede filtrar por el texto de las notas. Vacía primero el cuadro NOTAS.', 'Die Statistik kann noch nicht nach Notiztext filtern. Leere zuerst das Feld NOTIZEN.', 'Les statistiques ne peuvent pas encore filtrer par texte de note. Videz d\'abord la case NOTES.', 'İstatistikler henüz not metnine göre süzemiyor. Önce NOTLAR kutusunu boşaltın.', 'As estatísticas ainda não filtram pelo texto das notas. Limpe primeiro a caixa NOTAS.', 'Le statistiche non filtrano ancora per testo delle note. Svuota prima la casella NOTE.', 'Statystyki nie filtrują jeszcze po treści notatek. Najpierw wyczyść pole NOTATKI.', 'Statistieken kunnen nog niet op notitietekst filteren. Maak eerst het vak NOTITIES leeg.'],
}
apply(T)
