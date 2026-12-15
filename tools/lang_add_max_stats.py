#!/usr/bin/env python3
"""v3.10.1811: Build a question -> Statistics. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written, native review wanted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Show in Statistics': ['Mostrar en Estadísticas', 'In Statistik zeigen', 'Afficher dans Statistiques', 'İstatistikte göster', 'Mostrar nas Estatísticas', 'Mostra in Statistiche', 'Pokaż w Statystykach', 'Toon in Statistieken'],
 'Add a condition first, then Statistics can show the days it picks out': ['Añade primero una condición; así Estadísticas puede mostrar los días que elige', 'Füge zuerst eine Bedingung hinzu, dann kann Statistik die passenden Tage zeigen', 'Ajoutez d’abord une condition, puis Statistiques pourra montrer les jours retenus', 'Önce bir koşul ekle; İstatistik seçtiği günleri gösterebilsin', 'Adicione primeiro uma condição; assim as Estatísticas podem mostrar os dias escolhidos', 'Aggiungi prima una condizione, poi Statistiche potrà mostrare i giorni scelti', 'Najpierw dodaj warunek, wtedy Statystyki pokażą wybrane dni', 'Voeg eerst een voorwaarde toe, dan kan Statistieken de gekozen dagen tonen'],
}
if __name__ == '__main__': apply(T)
