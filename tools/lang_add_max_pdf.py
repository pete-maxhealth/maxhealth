#!/usr/bin/env python3
"""16 Dec 2026 (v3.10.1825): Build a question > Save as PDF. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Save as PDF': ['Guardar como PDF', 'Als PDF speichern', 'Enregistrer en PDF', 'PDF olarak kaydet', 'Guardar como PDF', 'Salva come PDF', 'Zapisz jako PDF', 'Opslaan als pdf'],
 'Run a question that has a result first.': ['Primero ejecuta una pregunta que tenga resultado.', 'Führe zuerst eine Frage mit Ergebnis aus.', 'Lancez d\'abord une question qui donne un résultat.', 'Önce sonucu olan bir soru çalıştırın.', 'Execute primeiro uma pergunta com resultado.', 'Esegui prima una domanda con un risultato.', 'Najpierw uruchom pytanie z wynikiem.', 'Voer eerst een vraag met een resultaat uit.'],
 'The PDF maker did not load. Close the app, open it again and retry.': ['El creador de PDF no se cargó. Cierra la app, ábrela de nuevo y reintenta.', 'Der PDF-Ersteller wurde nicht geladen. App schließen, neu öffnen und wiederholen.', 'Le créateur de PDF ne s\'est pas chargé. Fermez l\'application, rouvrez-la et réessayez.', 'PDF oluşturucu yüklenmedi. Uygulamayı kapatıp açın ve yeniden deneyin.', 'O gerador de PDF não carregou. Feche a app, abra-a de novo e tente outra vez.', 'Il generatore PDF non si è caricato. Chiudi l\'app, riaprila e riprova.', 'Narzędzie PDF się nie wczytało. Zamknij aplikację, otwórz ponownie i spróbuj.', 'De pdf-maker is niet geladen. Sluit de app, open hem opnieuw en probeer het nog eens.'],
 'PDF saved to your downloads': ['PDF guardado en tus descargas', 'PDF in deinen Downloads gespeichert', 'PDF enregistré dans vos téléchargements', 'PDF indirilenlere kaydedildi', 'PDF guardado nas transferências', 'PDF salvato nei download', 'PDF zapisany w pobranych', 'Pdf opgeslagen in je downloads'],
}
apply(T)
