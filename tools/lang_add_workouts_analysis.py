#!/usr/bin/env python3
"""Adds the Workouts analysis-view strings (v3.10.1509) to lang/*.json. Only adds keys that are absent. Column order: es, de, fr, tr, pt, it, pl, nl.
Machine-assisted wording, not native-speaker checked (same as the other packs). Numbers (km, pace, bpm range) are built from parts, so they are not here."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Line colour shows your heart rate, low to high (green to red).': [
   'El color de la línea muestra tu frecuencia cardíaca, de baja a alta (de verde a rojo).',
   'Die Linienfarbe zeigt deine Herzfrequenz, von niedrig bis hoch (grün bis rot).',
   'La couleur du tracé indique votre fréquence cardiaque, de basse à élevée (du vert au rouge).',
   'Çizgi rengi kalp atış hızınızı gösterir, düşükten yükseğe (yeşilden kırmızıya).',
   'A cor da linha mostra a sua frequência cardíaca, de baixa a alta (de verde a vermelho).',
   'Il colore della linea mostra la tua frequenza cardiaca, da bassa ad alta (dal verde al rosso).',
   'Kolor linii pokazuje tętno, od niskiego do wysokiego (od zielonego do czerwonego).',
   'De kleur van de lijn toont je hartslag, van laag naar hoog (van groen naar rood).'],
 'Each kilometre: pace per km (longer bar = faster) and average heart rate': [
   'Cada kilómetro: ritmo por km (barra más larga = más rápido) y frecuencia cardíaca media',
   'Jeder Kilometer: Tempo pro km (längerer Balken = schneller) und durchschnittliche Herzfrequenz',
   'Chaque kilomètre : allure par km (barre plus longue = plus rapide) et fréquence cardiaque moyenne',
   'Her kilometre: km başına tempo (uzun çubuk = daha hızlı) ve ortalama kalp atış hızı',
   'Cada quilômetro: ritmo por km (barra mais longa = mais rápido) e frequência cardíaca média',
   'Ogni chilometro: passo al km (barra più lunga = più veloce) e frequenza cardiaca media',
   'Każdy kilometr: tempo na km (dłuższy pasek = szybciej) i średnie tętno',
   'Elke kilometer: tempo per km (langere balk = sneller) en gemiddelde hartslag'],
 "Worked out from the recorded GPS points and clock time, so the distance can differ a little from the watch's own figure. Time includes any pauses.": [
   'Calculado a partir de los puntos GPS grabados y la hora del reloj, así que la distancia puede diferir un poco de la cifra del propio reloj. El tiempo incluye las pausas.',
   'Berechnet aus den aufgezeichneten GPS-Punkten und der Uhrzeit, daher kann die Strecke leicht von der Angabe der Uhr abweichen. Die Zeit enthält Pausen.',
   'Calculé à partir des points GPS enregistrés et de l’heure, donc la distance peut différer un peu du chiffre de la montre. Le temps inclut les pauses.',
   'Kaydedilen GPS noktalarından ve saat zamanından hesaplandı, bu yüzden mesafe saatin kendi değerinden biraz farklı olabilir. Süre duraklamaları içerir.',
   'Calculado a partir dos pontos de GPS gravados e da hora, portanto a distância pode diferir um pouco do valor do próprio relógio. O tempo inclui pausas.',
   'Calcolato dai punti GPS registrati e dall’ora, quindi la distanza può differire un poco dal valore dell’orologio. Il tempo include le pause.',
   'Obliczone z zapisanych punktów GPS i czasu, więc dystans może się nieco różnić od wartości z zegarka. Czas obejmuje pauzy.',
   'Berekend uit de opgeslagen GPS-punten en de kloktijd, dus de afstand kan iets afwijken van het cijfer van het horloge. De tijd omvat pauzes.'],
}
if __name__ == '__main__': apply(T)
