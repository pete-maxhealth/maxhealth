#!/usr/bin/env python3
"""Zoom chip (v3.10.1531). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'Zoomed in. Tap to fit the screen': ['Ampliado. Toca para ajustar a la pantalla', 'Vergrößert. Tippen, um an den Bildschirm anzupassen', 'Zoom avant. Touchez pour ajuster à l’écran', 'Yakınlaştırıldı. Ekrana sığdırmak için dokun', 'Ampliado. Toque para ajustar ao ecrã', 'Ingrandito. Tocca per adattare allo schermo', 'Powiększono. Dotknij, aby dopasować do ekranu', 'Ingezoomd. Tik om aan het scherm aan te passen']}
if __name__ == '__main__': apply(T)
