#!/usr/bin/env python3
"""Today "?" texts for the Symptoms and Treatment cards (v3.10.1524). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Score each symptom from 1 (worst) to 5 (best) once a day. Tap a number to log it, tap it again to change it. You choose what is tracked in Settings > Symptom Tracking, and a past day can be scored from the link at the bottom.': [
  'Puntúa cada síntoma de 1 (peor) a 5 (mejor) una vez al día. Toca un número para registrarlo y tócalo de nuevo para cambiarlo. Tú eliges qué se sigue en Ajustes > Seguimiento de síntomas, y puedes puntuar un día pasado desde el enlace de abajo.',
  'Bewerte jedes Symptom einmal am Tag von 1 (am schlechtesten) bis 5 (am besten). Tippe auf eine Zahl, um sie zu erfassen, und noch einmal, um sie zu ändern. Was erfasst wird, legst du unter Einstellungen > Symptomerfassung fest, und einen vergangenen Tag kannst du über den Link unten nachtragen.',
  'Note chaque symptôme de 1 (le pire) à 5 (le meilleur) une fois par jour. Touchez un chiffre pour l’enregistrer, touchez-le encore pour le modifier. Vous choisissez ce qui est suivi dans Réglages > Suivi des symptômes, et vous pouvez noter un jour passé avec le lien en bas.',
  'Her belirtiyi günde bir kez 1 (en kötü) ile 5 (en iyi) arasında puanla. Kaydetmek için bir sayıya dokun, değiştirmek için tekrar dokun. Neyin izleneceğini Ayarlar > Belirti takibi bölümünden sen seçersin; geçmiş bir günü alttaki bağlantıdan puanlayabilirsin.',
  'Dê a cada sintoma uma nota de 1 (pior) a 5 (melhor) uma vez por dia. Toque num número para registar e toque de novo para alterar. Você escolhe o que é acompanhado em Definições > Acompanhamento de sintomas, e pode avaliar um dia passado pelo link no fim.',
  'Dai a ogni sintomo un punteggio da 1 (peggiore) a 5 (migliore) una volta al giorno. Tocca un numero per registrarlo, toccalo di nuovo per cambiarlo. Scegli tu cosa monitorare in Impostazioni > Monitoraggio sintomi e puoi valutare un giorno passato dal link in fondo.',
  'Oceń każdy objaw raz dziennie od 1 (najgorzej) do 5 (najlepiej). Dotknij liczby, aby ją zapisać, i dotknij ponownie, aby zmienić. To, co jest śledzone, wybierasz w Ustawienia > Śledzenie objawów, a minione dni możesz ocenić linkiem na dole.',
  'Geef elk symptoom één keer per dag een score van 1 (slechtst) tot 5 (beste). Tik op een cijfer om het vast te leggen en tik nogmaals om het te wijzigen. Wat wordt bijgehouden kies je zelf in Instellingen > Symptomen bijhouden, en een eerdere dag kun je scoren via de link onderaan.'],
 'Tap a treatment when you have had a session. It is logged with the time, and the ✕ beside it takes it off again. You choose which treatments are tracked in Settings > Treatment Tracking.': [
  'Toca un tratamiento cuando hayas tenido una sesión. Se registra con la hora y la ✕ que hay a su lado lo quita. Tú eliges qué tratamientos se siguen en Ajustes > Seguimiento de tratamientos.',
  'Tippe auf eine Behandlung, wenn du eine Sitzung hattest. Sie wird mit der Uhrzeit erfasst, und das ✕ daneben nimmt sie wieder heraus. Welche Behandlungen erfasst werden, legst du unter Einstellungen > Behandlungserfassung fest.',
  'Touchez un traitement lorsque vous avez eu une séance. Elle est enregistrée avec l’heure et la ✕ à côté la retire. Vous choisissez les traitements suivis dans Réglages > Suivi des traitements.',
  'Bir seans yaptığında ilgili tedaviye dokun. Saatiyle birlikte kaydedilir ve yanındaki ✕ onu tekrar kaldırır. Hangi tedavilerin izleneceğini Ayarlar > Tedavi takibi bölümünden sen seçersin.',
  'Toque num tratamento quando tiver feito uma sessão. É registado com a hora e o ✕ ao lado remove-o. Você escolhe os tratamentos acompanhados em Definições > Acompanhamento de tratamentos.',
  'Tocca un trattamento quando hai fatto una seduta. Viene registrata con l’ora e la ✕ accanto la rimuove. Scegli tu quali trattamenti monitorare in Impostazioni > Monitoraggio trattamenti.',
  'Dotknij zabiegu, gdy odbyła się sesja. Zapisuje się z godziną, a ✕ obok usuwa wpis. To, które zabiegi są śledzone, wybierasz w Ustawienia > Śledzenie zabiegów.',
  'Tik op een behandeling als je een sessie hebt gehad. Die wordt met de tijd vastgelegd en het ✕ ernaast haalt hem er weer af. Welke behandelingen worden bijgehouden kies je zelf in Instellingen > Behandelingen bijhouden.'],
}
if __name__ == '__main__': apply(T)
