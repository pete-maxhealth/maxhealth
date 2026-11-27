#!/usr/bin/env python3
"""History calendar legend: Workout (v3.10.1526). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'Workout': ['Entrenamiento', 'Workout', 'Séance', 'Antrenman', 'Treino', 'Allenamento', 'Trening', 'Workout']}
if __name__ == '__main__': apply(T)
