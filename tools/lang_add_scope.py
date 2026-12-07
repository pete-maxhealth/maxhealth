#!/usr/bin/env python3
"""Food / Drinks / Both view on Trends (v3.10.1634). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Food and drinks': ['Comida y bebidas', 'Essen und Getränke', 'Aliments et boissons', 'Yiyecek ve içecek', 'Comida e bebidas', 'Cibo e bevande', 'Jedzenie i napoje', 'Eten en drinken'],
 'Food only': ['Solo comida', 'Nur Essen', 'Aliments seulement', 'Yalnızca yiyecek', 'Só comida', 'Solo cibo', 'Tylko jedzenie', 'Alleen eten'],
 'Drinks only': ['Solo bebidas', 'Nur Getränke', 'Boissons seulement', 'Yalnızca içecek', 'Só bebidas', 'Solo bevande', 'Tylko napoje', 'Alleen drinken'],
}
if __name__ == '__main__': apply(T)
