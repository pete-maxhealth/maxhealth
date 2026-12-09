#!/usr/bin/env python3
"""Read-aloud voice picker, Speaking with (v3.10.1701). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Speaking with: {0}': ['Hablando con: {0}', 'Spricht mit: {0}', 'Voix utilisée : {0}', 'Konuşan ses: {0}', 'A falar com: {0}', 'Voce in uso: {0}', 'Mówi głosem: {0}', 'Spreekt met: {0}'],
}
if __name__ == '__main__': apply(T)
