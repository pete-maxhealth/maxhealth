#!/usr/bin/env python3
"""Adds the Plan my week swap labels (v3.10.1511) to lang/*.json. Only adds keys that are absent. Column order: es, de, fr, tr, pt, it, pl, nl.
Machine-assisted wording, not native-speaker checked (same as the other packs)."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 '🔄 Another idea': ['🔄 Otra idea', '🔄 Andere Idee', '🔄 Autre idée', '🔄 Başka fikir', '🔄 Outra ideia', '🔄 Un’altra idea', '🔄 Inny pomysł', '🔄 Ander idee'],
 '↑ Day before': ['↑ Día anterior', '↑ Tag davor', '↑ Jour précédent', '↑ Önceki gün', '↑ Dia anterior', '↑ Giorno prima', '↑ Dzień wcześniej', '↑ Dag ervoor'],
 '↓ Day after': ['↓ Día siguiente', '↓ Tag danach', '↓ Jour suivant', '↓ Sonraki gün', '↓ Dia seguinte', '↓ Giorno dopo', '↓ Dzień później', '↓ Dag erna'],
}
if __name__ == '__main__': apply(T)
