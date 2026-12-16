#!/usr/bin/env python3
"""v3.10.1818: Statistics Explain box. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'One plain-English read of the statistics shown below.': ['Una lectura en lenguaje sencillo de las estadísticas mostradas abajo.', 'Eine einfache Erklärung der unten gezeigten Statistiken.', 'Une lecture en langage simple des statistiques affichées ci-dessous.', 'Aşağıda gösterilen istatistiklerin sade bir yorumu.', 'Uma leitura simples das estatísticas mostradas abaixo.', 'Una lettura in parole semplici delle statistiche qui sotto.', 'Prosty opis statystyk pokazanych poniżej.', 'Eén heldere uitleg van de statistieken hieronder.'],
 'Explain': ['Explicar', 'Erklären', 'Expliquer', 'Açıkla', 'Explicar', 'Spiega', 'Wyjaśnij', 'Uitleggen'],
}
if __name__ == '__main__': apply(T)
