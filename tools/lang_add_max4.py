#!/usr/bin/env python3
"""v3.10.1774: one door, Explain hands its question to Max. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'Explain what this screen shows and what I should do about it.': ['Explica qué muestra esta pantalla y qué debería hacer al respecto.', 'Erkläre, was dieser Bildschirm zeigt und was ich damit tun sollte.', 'Explique ce que montre cet écran et ce que je devrais en faire.', 'Bu ekranın neyi gösterdiğini ve bununla ne yapmam gerektiğini açıkla.', 'Explica o que este ecrã mostra e o que devo fazer a respeito.', 'Spiega cosa mostra questa schermata e cosa dovrei fare.', 'Wyjaśnij, co pokazuje ten ekran i co powinienem z tym zrobić.', 'Leg uit wat dit scherm laat zien en wat ik ermee moet doen.']}
if __name__ == '__main__': apply(T)
