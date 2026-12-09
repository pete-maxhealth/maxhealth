#!/usr/bin/env python3
"""Max hands open questions to Ask AI (v3.10.1694). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'That one is for Ask AI. I have put your question there. Tap Ask AI to send it.': [
 'Esa es para Ask AI. He puesto tu pregunta allí. Toca Ask AI para enviarla.',
 'Das ist ein Fall für Ask AI. Ich habe deine Frage dort eingetragen. Tippe auf Ask AI, um sie zu senden.',
 'Celle-ci est pour Ask AI. J’y ai mis ta question. Touche Ask AI pour l’envoyer.',
 'Bu soru Ask AI için. Sorunu oraya yazdım. Göndermek için Ask AI’a dokun.',
 'Essa é para o Ask AI. Coloquei a tua pergunta lá. Toca em Ask AI para a enviar.',
 'Questa è per Ask AI. Ho messo lì la tua domanda. Tocca Ask AI per inviarla.',
 'To pytanie jest dla Ask AI. Wpisałem je tam. Dotknij Ask AI, aby je wysłać.',
 'Dit is iets voor Ask AI. Ik heb je vraag daar neergezet. Tik op Ask AI om hem te versturen.']}
if __name__ == '__main__': apply(T)
