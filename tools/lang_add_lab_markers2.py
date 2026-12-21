#!/usr/bin/env python3
"""21 Dec 2026 (v3.10.1890): thyroid, potassium, urea, bilirubin lab markers. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted; existing keys skipped."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
 'Thyroid': ['Tiroides', 'Schilddrüse', 'Thyroïde', 'Tiroid', 'Tiroide', 'Tiroide', 'Tarczyca', 'Schildklier'],
 'Potassium': ['Potasio', 'Kalium', 'Potassium', 'Potasyum', 'Potássio', 'Potassio', 'Potas', 'Kalium'],
 'Urea': ['Urea', 'Harnstoff', 'Urée', 'Üre', 'Ureia', 'Urea', 'Mocznik', 'Ureum'],
 'Total Bilirubin': ['Bilirrubina total', 'Gesamtbilirubin', 'Bilirubine totale', 'Total bilirubin', 'Bilirrubina total', 'Bilirubina totale', 'Bilirubina całkowita', 'Totaal bilirubine'],
 'Free T4': ['T4 libre', 'Freies T4', 'T4 libre', 'Serbest T4', 'T4 livre', 'T4 libero', 'Wolne T4', 'Vrij T4'],
})
