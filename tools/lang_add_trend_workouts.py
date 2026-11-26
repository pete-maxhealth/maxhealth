#!/usr/bin/env python3
"""Weekly workouts Trends card (v3.10.1525). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Weekly workouts': ['Entrenamientos semanales', 'Wöchentliche Workouts', 'Séances par semaine', 'Haftalık antrenmanlar', 'Treinos semanais', 'Allenamenti settimanali', 'Treningi tygodniowo', 'Workouts per week'],
 '🏋️ Weekly workouts': ['🏋️ Entrenamientos semanales', '🏋️ Wöchentliche Workouts', '🏋️ Séances par semaine', '🏋️ Haftalık antrenmanlar', '🏋️ Treinos semanais', '🏋️ Allenamenti settimanali', '🏋️ Treningi tygodniowo', '🏋️ Workouts per week'],
 'sessions a week': ['sesiones a la semana', 'Einheiten pro Woche', 'séances par semaine', 'haftada seans', 'sessões por semana', 'sessioni a settimana', 'sesji tygodniowo', 'sessies per week'],
 'Avg minutes': ['Minutos prom.', 'Ø Minuten', 'Minutes moy.', 'Ort. dakika', 'Minutos méd.', 'Minuti medi', 'Śr. minut', 'Gem. minuten'],
 'Best week': ['Mejor semana', 'Beste Woche', 'Meilleure semaine', 'En iyi hafta', 'Melhor semana', 'Settimana migliore', 'Najlepszy tydzień', 'Beste week'],
 'Workout minutes': ['Minutos de entrenamiento', 'Workout-Minuten', 'Minutes d’entraînement', 'Antrenman dakikası', 'Minutos de treino', 'Minuti di allenamento', 'Minuty treningu', 'Workoutminuten'],
 'Minutes of workouts in each week (Monday to Sunday), from the same list as Move > Workouts: your watch, Health Connect and sessions you typed in. Sessions you hid there are left out. The big number is your average number of sessions a week over the period shown above.': [
  'Minutos de entrenamiento de cada semana (de lunes a domingo), de la misma lista que Mover > Entrenamientos: tu reloj, Health Connect y las sesiones que escribiste. Las sesiones que ocultaste allí no se cuentan. El número grande es tu media de sesiones por semana en el periodo mostrado arriba.',
  'Workout-Minuten pro Woche (Montag bis Sonntag) aus derselben Liste wie Bewegung > Workouts: deine Uhr, Health Connect und selbst eingetragene Einheiten. Dort ausgeblendete Einheiten fehlen hier. Die große Zahl ist dein Durchschnitt an Einheiten pro Woche im oben gezeigten Zeitraum.',
  'Minutes d’entraînement de chaque semaine (du lundi au dimanche), tirées de la même liste que Bouger > Séances : votre montre, Health Connect et les séances saisies. Les séances masquées là-bas sont exclues. Le grand nombre est votre moyenne de séances par semaine sur la période affichée ci-dessus.',
  'Her haftanın (pazartesi–pazar) antrenman dakikaları; Hareket > Antrenmanlar ile aynı listeden: saatin, Health Connect ve elle girdiğin seanslar. Orada gizlediğin seanslar dahil edilmez. Büyük sayı, yukarıda gösterilen dönemdeki haftalık ortalama seans sayındır.',
  'Minutos de treino em cada semana (de segunda a domingo), da mesma lista que Mexer > Treinos: o seu relógio, o Health Connect e as sessões que escreveu. As sessões que ocultou lá ficam de fora. O número grande é a sua média de sessões por semana no período mostrado acima.',
  'Minuti di allenamento di ogni settimana (da lunedì a domenica), dalla stessa lista di Movimento > Allenamenti: il tuo orologio, Health Connect e le sessioni inserite a mano. Le sessioni nascoste lì sono escluse. Il numero grande è la tua media di sessioni a settimana nel periodo mostrato sopra.',
  'Minuty treningu w każdym tygodniu (od poniedziałku do niedzieli) z tej samej listy co Ruch > Treningi: zegarek, Health Connect i wpisane ręcznie sesje. Sesje ukryte tam nie są liczone. Duża liczba to średnia liczba sesji tygodniowo w okresie pokazanym wyżej.',
  'Workoutminuten per week (maandag tot zondag), uit dezelfde lijst als Bewegen > Workouts: je horloge, Health Connect en zelf ingevoerde sessies. Daar verborgen sessies tellen niet mee. Het grote getal is je gemiddelde aantal sessies per week in de hierboven getoonde periode.'],
}
if __name__ == '__main__': apply(T)
