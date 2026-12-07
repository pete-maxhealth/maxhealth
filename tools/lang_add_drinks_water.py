#!/usr/bin/env python3
"""Drinks count toward water (v3.10.1633). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'COUNTS TOWARD MY WATER': ['CUENTA PARA MI AGUA', 'ZÄHLT ZU MEINEM WASSER', 'COMPTE DANS MON EAU', 'SU HEDEFİME SAYILIR', 'CONTA PARA A MINHA ÁGUA', 'CONTA PER LA MIA ACQUA', 'LICZY SIĘ DO MOJEJ WODY', 'TELT MEE VOOR MIJN WATER'],
 'Yes': ['Sí', 'Ja', 'Oui', 'Evet', 'Sim', 'Sì', 'Tak', 'Ja'],
 'No': ['No', 'Nein', 'Non', 'Hayır', 'Não', 'No', 'Nie', 'Nee'],
}
if __name__ == '__main__': apply(T)
