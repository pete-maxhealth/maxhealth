#!/usr/bin/env python3
"""16 Dec 2026 (v3.10.1824): Max sheet 'My saved questions' card. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'My': ['Mis', 'Meine', 'Mes', 'Benim', 'As minhas', 'Le mie', 'Moje', 'Mijn'],
 'saved questions': ['preguntas guardadas', 'gespeicherten Fragen', 'questions enregistrées', 'kayıtlı sorularım', 'perguntas guardadas', 'domande salvate', 'zapisane pytania', 'opgeslagen vragen'],
 'Tap one to run it': ['Toca una para ejecutarla', 'Antippen zum Ausführen', 'Touchez-en une pour la lancer', 'Çalıştırmak için birine dokunun', 'Toque numa para a executar', 'Toccane una per eseguirla', 'Dotknij, aby uruchomić', 'Tik er een aan om uit te voeren'],
 'More than one saved question matches. Tap the one you want.': ['Coincide más de una pregunta guardada. Toca la que quieras.', 'Mehrere gespeicherte Fragen passen. Tippe die gewünschte an.', 'Plusieurs questions enregistrées correspondent. Touchez celle voulue.', 'Birden fazla kayıtlı soru eşleşiyor. İstediğinize dokunun.', 'Há mais de uma pergunta guardada. Toque na que quer.', 'Più domande salvate corrispondono. Tocca quella che vuoi.', 'Pasuje więcej niż jedno zapisane pytanie. Dotknij właściwego.', 'Meer dan één opgeslagen vraag past. Tik de juiste aan.'],
}
apply(T)
