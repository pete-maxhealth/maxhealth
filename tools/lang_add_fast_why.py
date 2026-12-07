#!/usr/bin/env python3
"""Fasting card says what restarted the fast (v3.10.1638). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Fast restarted by {0} ({1} kcal, over your {2} kcal limit)': [
  'Ayuno reiniciado por {0} ({1} kcal, por encima de tu límite de {2} kcal)', 'Fasten neu gestartet durch {0} ({1} kcal, über deiner Grenze von {2} kcal)', 'Jeûne relancé par {0} ({1} kcal, au-dessus de votre limite de {2} kcal)',
  'Oruç {0} ile yeniden başladı ({1} kcal, {2} kcal sınırının üzerinde)', 'Jejum reiniciado por {0} ({1} kcal, acima do seu limite de {2} kcal)', 'Digiuno ripartito da {0} ({1} kcal, sopra il tuo limite di {2} kcal)',
  'Post zaczął się od nowa przez {0} ({1} kcal, powyżej Twojego limitu {2} kcal)', 'Vasten opnieuw gestart door {0} ({1} kcal, boven je grens van {2} kcal)'],
}
if __name__ == '__main__': apply(T)
