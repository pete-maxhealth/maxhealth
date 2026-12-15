#!/usr/bin/env python3
"""v3.10.1814: Minimise / Expand on long outputs. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Minimise': ['Minimizar', 'Einklappen', 'Réduire', 'Küçült', 'Minimizar', 'Riduci', 'Zwiń', 'Inklappen'],
 'Expand': ['Expandir', 'Ausklappen', 'Développer', 'Genişlet', 'Expandir', 'Espandi', 'Rozwiń', 'Uitklappen'],
}
if __name__ == '__main__': apply(T)
