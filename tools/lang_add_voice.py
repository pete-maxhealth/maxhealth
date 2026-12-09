#!/usr/bin/env python3
"""Read-aloud voice picker (v3.10.1700). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Read-aloud voice': ['Voz de lectura en voz alta', 'Stimme zum Vorlesen', 'Voix de lecture à voix haute', 'Sesli okuma sesi', 'Voz de leitura em voz alta', 'Voce di lettura ad alta voce', 'Głos czytania na głos', 'Stem voor voorlezen'],
 'Try': ['Probar', 'Testen', 'Essayer', 'Dene', 'Experimentar', 'Prova', 'Spróbuj', 'Probeer'],
 'Phone default': ['Predeterminada del teléfono', 'Standard des Telefons', 'Par défaut du téléphone', 'Telefon varsayılanı', 'Predefinição do telemóvel', 'Predefinita del telefono', 'Domyślny telefonu', 'Standaard van de telefoon'],
 'Hello, this is how I will sound when I read to you.': ['Hola, así sonaré cuando te lea.', 'Hallo, so klinge ich, wenn ich dir vorlese.', 'Bonjour, voici ma voix quand je te lis quelque chose.', 'Merhaba, sana okurken böyle ses çıkaracağım.', 'Olá, é assim que vou soar quando te ler algo.', 'Ciao, ecco come suonerò quando ti leggo qualcosa.', 'Cześć, tak będę brzmieć, gdy ci czytam.', 'Hallo, zo klink ik als ik je voorlees.'],
 "Choose the voice that reads recipes and answers to you. These are the voices installed on this phone; phones differ, and a better one can usually be added in the phone's own text-to-speech settings. The first choice is your phone's own default voice.": [
  'Elige la voz que te lee recetas y respuestas. Son las voces instaladas en este teléfono; varían según el teléfono y normalmente se puede añadir una mejor en los ajustes de texto a voz del propio teléfono. La primera opción es la voz predeterminada de tu teléfono.',
  'Wähle die Stimme, die dir Rezepte und Antworten vorliest. Das sind die auf diesem Telefon installierten Stimmen; Telefone unterscheiden sich, und in den Text-zu-Sprache-Einstellungen des Telefons lässt sich meist eine bessere hinzufügen. Die erste Auswahl ist die Standardstimme deines Telefons.',
  'Choisis la voix qui te lit les recettes et les réponses. Ce sont les voix installées sur ce téléphone ; elles varient, et on peut souvent en ajouter une meilleure dans les réglages de synthèse vocale du téléphone. Le premier choix est la voix par défaut de ton téléphone.',
  'Sana tarifleri ve yanıtları okuyan sesi seç. Bunlar bu telefonda kurulu seslerdir; telefonlar farklıdır ve telefonun metin okuma ayarlarından genellikle daha iyisi eklenebilir. İlk seçenek telefonunun varsayılan sesidir.',
  'Escolhe a voz que te lê receitas e respostas. São as vozes instaladas neste telemóvel; variam e normalmente pode juntar-se uma melhor nas definições de texto para voz do telemóvel. A primeira opção é a voz predefinida do telemóvel.',
  'Scegli la voce che ti legge ricette e risposte. Sono le voci installate su questo telefono; variano e di solito se ne può aggiungere una migliore nelle impostazioni di sintesi vocale del telefono. La prima scelta è la voce predefinita del telefono.',
  'Wybierz głos, który czyta ci przepisy i odpowiedzi. To głosy zainstalowane na tym telefonie; telefony się różnią, a lepszy głos zwykle można dodać w ustawieniach zamiany tekstu na mowę telefonu. Pierwszy wybór to domyślny głos telefonu.',
  'Kies de stem die recepten en antwoorden aan je voorleest. Dit zijn de stemmen die op deze telefoon staan; telefoons verschillen en in de tekst-naar-spraak-instellingen van de telefoon kun je meestal een betere toevoegen. De eerste keuze is de standaardstem van je telefoon.'],
}
if __name__ == '__main__': apply(T)
