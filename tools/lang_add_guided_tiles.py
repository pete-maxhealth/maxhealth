#!/usr/bin/env python3
"""Adds the Guided start tile-tour strings (v3.10.1519). Only adds absent keys. Column order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Tiles on this screen →': ['Tarjetas de esta pantalla →','Kacheln auf diesem Bildschirm →','Cartes de cet écran →','Bu ekrandaki kutucuklar →','Cartões deste ecrã →','Riquadri di questa schermata →','Kafelki na tym ekranie →','Tegels op dit scherm →'],
 'Back to the guide': ['Volver a la guía','Zurück zur Führung','Retour au guide','Rehbere dön','Voltar ao guia','Torna alla guida','Wróć do przewodnika','Terug naar de gids'],
 'Tile {0} of {1}': ['Tarjeta {0} de {1}','Kachel {0} von {1}','Carte {0} sur {1}','Kutucuk {0} / {1}','Cartão {0} de {1}','Riquadro {0} di {1}','Kafelek {0} z {1}','Tegel {0} van {1}'],
 'Nothing on this screen needs explaining': ['Nada en esta pantalla necesita explicación','Auf diesem Bildschirm gibt es nichts zu erklären','Rien à expliquer sur cet écran','Bu ekranda açıklanacak bir şey yok','Nada neste ecrã precisa de explicação','Niente da spiegare in questa schermata','Na tym ekranie nie ma nic do wyjaśnienia','Op dit scherm valt niets uit te leggen'],
}
if __name__ == '__main__': apply(T)
