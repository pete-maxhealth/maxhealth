#!/usr/bin/env python3
"""Exercise Today 'Use the watch figures' (v3.10.1574). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Your watch recorded {0}{1}.': ['Tu reloj registró {0}{1}.', 'Deine Uhr hat {0}{1} aufgezeichnet.', 'Votre montre a enregistré {0}{1}.', 'Saatiniz {0}{1} kaydetti.', 'Seu relógio registrou {0}{1}.', 'Il tuo orologio ha registrato {0}{1}.', 'Twój zegarek zarejestrował {0}{1}.', 'Je horloge heeft {0}{1} geregistreerd.'],
 'Using the watch figures: {0}{1}.': ['Usando las cifras del reloj: {0}{1}.', 'Die Werte der Uhr werden verwendet: {0}{1}.', 'Chiffres de la montre utilisés : {0}{1}.', 'Saatin değerleri kullanılıyor: {0}{1}.', 'Usando os números do relógio: {0}{1}.', 'Uso i dati dell’orologio: {0}{1}.', 'Używane są dane z zegarka: {0}{1}.', 'De cijfers van het horloge worden gebruikt: {0}{1}.'],
 'Use the watch figures': ['Usar las cifras del reloj', 'Werte der Uhr übernehmen', 'Utiliser les chiffres de la montre', 'Saatin değerlerini kullan', 'Usar os números do relógio', 'Usa i dati dell’orologio', 'Użyj danych z zegarka', 'Gebruik de cijfers van het horloge'],
 'Use mine again': ['Volver a usar los míos', 'Meine wieder verwenden', 'Reprendre les miens', 'Benimkileri tekrar kullan', 'Usar os meus de novo', 'Torna ai miei', 'Wróć do moich', 'Mijn eigen cijfers terug'],
}
if __name__ == '__main__': apply(T)
