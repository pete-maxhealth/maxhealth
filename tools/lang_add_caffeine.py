#!/usr/bin/env python3
"""Drinks filter + caffeine field (v3.10.1644). Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({'Zero sugar': ['Sin azúcar','Zuckerfrei','Sans sucre','Şekersiz','Sem açúcar','Zero zuccheri','Bez cukru','Suikervrij'],
 'Caffeine free': ['Sin cafeína','Koffeinfrei','Sans caféine','Kafeinsiz','Sem cafeína','Senza caffeina','Bez kofeiny','Cafeïnevrij'],
 'Has caffeine': ['Con cafeína','Mit Koffein','Avec caféine','Kafeinli','Com cafeína','Con caffeina','Z kofeiną','Met cafeïne'],
 'CAFFEINE': ['CAFEÍNA','KOFFEIN','CAFÉINE','KAFEİN','CAFEÍNA','CAFFEINA','KOFEINA','CAFEÏNE']})
