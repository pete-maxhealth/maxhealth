#!/usr/bin/env python3
"""16 Dec 2026 (v3.10.1829): help line on the lab panel sheet. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Type the results from your lab report. Leave any you don’t have blank.': ['Escribe los resultados de tu análisis. Deja en blanco los que no tengas.', 'Trage die Werte aus deinem Laborbericht ein. Was fehlt, bleibt leer.', 'Saisissez les résultats de votre analyse. Laissez vides ceux que vous n’avez pas.', 'Laboratuvar raporunuzdaki sonuçları yazın. Olmayanları boş bırakın.', 'Introduza os resultados das suas análises. Deixe em branco os que não tiver.', 'Inserisci i risultati del tuo referto. Lascia vuoti quelli che non hai.', 'Wpisz wyniki z laboratorium. Brakujące zostaw puste.', 'Vul de uitslagen van je labrapport in. Laat leeg wat je niet hebt.'],
}
apply(T)
