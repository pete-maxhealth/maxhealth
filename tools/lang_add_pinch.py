#!/usr/bin/env python3
"""Allow pinch zoom switch (v3.10.1546). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Allow pinch zoom': ['Permitir zoom con los dedos', 'Zoomen mit zwei Fingern erlauben', 'Autoriser le zoom à deux doigts', 'İki parmakla yakınlaştırmaya izin ver', 'Permitir zoom com os dedos', 'Consenti lo zoom con due dita', 'Zezwól na powiększanie dwoma palcami', 'Knijpzoom toestaan'],
 '🔍 Pinch zoom': ['🔍 Zoom con los dedos', '🔍 Zoomen mit zwei Fingern', '🔍 Zoom à deux doigts', '🔍 İki parmakla yakınlaştırma', '🔍 Zoom com os dedos', '🔍 Zoom con due dita', '🔍 Powiększanie dwoma palcami', '🔍 Knijpzoom'],
 'Pinch zoom is on': ['El zoom con los dedos está activado', 'Zoomen mit zwei Fingern ist an', 'Le zoom à deux doigts est activé', 'İki parmakla yakınlaştırma açık', 'O zoom com os dedos está ligado', 'Lo zoom con due dita è attivo', 'Powiększanie dwoma palcami jest włączone', 'Knijpzoom staat aan'],
 'Pinch zoom is off: the screen stays at normal size': ['El zoom con los dedos está desactivado: la pantalla se mantiene en tamaño normal', 'Zoomen mit zwei Fingern ist aus: der Bildschirm bleibt in Normalgröße', 'Le zoom à deux doigts est désactivé : l’écran reste à la taille normale', 'İki parmakla yakınlaştırma kapalı: ekran normal boyutta kalır', 'O zoom com os dedos está desligado: o ecrã fica no tamanho normal', 'Lo zoom con due dita è disattivato: lo schermo resta a dimensione normale', 'Powiększanie dwoma palcami jest wyłączone: ekran pozostaje w normalnym rozmiarze', 'Knijpzoom staat uit: het scherm blijft op normale grootte'],
 "On by default, so you can enlarge text and pictures by pinching with two fingers. Turn it off if the screen keeps ending up zoomed in by accident: the page is then held at normal size. Your phone's own text size setting still works either way.": [
  'Activado por defecto, para que puedas ampliar texto e imágenes pellizcando con dos dedos. Desactívalo si la pantalla se queda ampliada sin querer: la página se mantiene entonces en tamaño normal. El tamaño de texto del propio teléfono sigue funcionando en ambos casos.',
  'Standardmäßig an, damit du Text und Bilder mit zwei Fingern vergrößern kannst. Schalte es aus, wenn der Bildschirm versehentlich vergrößert bleibt: Die Seite bleibt dann in Normalgröße. Die Textgröße deines Telefons funktioniert in beiden Fällen weiter.',
  'Activé par défaut, pour agrandir le texte et les images en pinçant avec deux doigts. Désactivez-le si l’écran reste agrandi par accident : la page reste alors à la taille normale. La taille de texte de votre téléphone fonctionne dans les deux cas.',
  'Varsayılan olarak açıktır; iki parmakla sıkıştırarak yazıyı ve resimleri büyütebilirsiniz. Ekran yanlışlıkla yakınlaşmış kalıyorsa kapatın: sayfa normal boyutta tutulur. Telefonunuzun kendi yazı boyutu ayarı her iki durumda da çalışır.',
  'Ligado por defeito, para poder ampliar texto e imagens com dois dedos. Desligue se o ecrã ficar ampliado por engano: a página fica então no tamanho normal. O tamanho de texto do telemóvel continua a funcionar nos dois casos.',
  'Attivo per impostazione predefinita, così puoi ingrandire testo e immagini con due dita. Disattivalo se lo schermo resta ingrandito per errore: la pagina resta allora a dimensione normale. La dimensione del testo del telefono funziona in ogni caso.',
  'Domyślnie włączone, aby można było powiększać tekst i obrazy dwoma palcami. Wyłącz, jeśli ekran przypadkiem zostaje powiększony: strona pozostaje wtedy w normalnym rozmiarze. Rozmiar tekstu w telefonie działa w obu przypadkach.',
  'Standaard aan, zodat je tekst en plaatjes kunt vergroten met twee vingers. Zet het uit als het scherm per ongeluk vergroot blijft: de pagina blijft dan op normale grootte. De tekstgrootte van je telefoon werkt in beide gevallen.'],
}
if __name__ == '__main__': apply(T)
