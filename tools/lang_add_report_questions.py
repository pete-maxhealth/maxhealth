#!/usr/bin/env python3
"""v3.10.1812: saved reports carry questions. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written, native review wanted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Add to a saved report': ['Añadir a un informe guardado', 'Zu einem gespeicherten Bericht hinzufügen', 'Ajouter à un rapport enregistré', 'Kayıtlı bir rapora ekle', 'Adicionar a um relatório guardado', 'Aggiungi a un report salvato', 'Dodaj do zapisanego raportu', 'Toevoegen aan een opgeslagen rapport'],
 'Add to which report?': ['¿A qué informe?', 'Zu welchem Bericht?', 'À quel rapport ?', 'Hangi rapora?', 'A que relatório?', 'A quale report?', 'Do którego raportu?', 'Aan welk rapport?'],
 'Added to {0} ✓': ['Añadido a {0} ✓', 'Zu {0} hinzugefügt ✓', 'Ajouté à {0} ✓', '{0} raporuna eklendi ✓', 'Adicionado a {0} ✓', 'Aggiunto a {0} ✓', 'Dodano do {0} ✓', 'Toegevoegd aan {0} ✓'],
 'My report': ['Mi informe', 'Mein Bericht', 'Mon rapport', 'Raporum', 'O meu relatório', 'Il mio report', 'Mój raport', 'Mijn rapport'],
 'QUESTIONS IN THIS REPORT': ['PREGUNTAS EN ESTE INFORME', 'FRAGEN IN DIESEM BERICHT', 'QUESTIONS DANS CE RAPPORT', 'BU RAPORDAKİ SORULAR', 'PERGUNTAS NESTE RELATÓRIO', 'DOMANDE IN QUESTO REPORT', 'PYTANIA W TYM RAPORCIE', 'VRAGEN IN DIT RAPPORT'],
 'Each ticked question is worked out from your own days when the report is made.': ['Cada pregunta marcada se calcula con tus propios días al crear el informe.', 'Jede angekreuzte Frage wird beim Erstellen des Berichts aus deinen eigenen Tagen berechnet.', 'Chaque question cochée est calculée à partir de vos propres jours lors de la création du rapport.', 'İşaretli her soru, rapor hazırlanırken kendi günlerinden hesaplanır.', 'Cada pergunta marcada é calculada a partir dos seus próprios dias quando o relatório é criado.', 'Ogni domanda spuntata viene calcolata dai tuoi giorni quando il report viene creato.', 'Każde zaznaczone pytanie jest liczone z twoich dni w chwili tworzenia raportu.', 'Elke aangevinkte vraag wordt berekend uit je eigen dagen wanneer het rapport wordt gemaakt.'],
 'No saved questions yet. Build one in Max, then add it here.': ['Aún no hay preguntas guardadas. Crea una en Max y añádela aquí.', 'Noch keine gespeicherten Fragen. Baue eine in Max und füge sie hier hinzu.', 'Pas encore de questions enregistrées. Créez-en une dans Max, puis ajoutez-la ici.', 'Henüz kayıtlı soru yok. Max’te bir tane oluştur, sonra buraya ekle.', 'Ainda não há perguntas guardadas. Crie uma no Max e adicione-a aqui.', 'Nessuna domanda salvata. Creane una in Max, poi aggiungila qui.', 'Brak zapisanych pytań. Zbuduj jedno w Max i dodaj tutaj.', 'Nog geen opgeslagen vragen. Bouw er een in Max en voeg hem hier toe.'],
 'Questions about your days:': ['Preguntas sobre tus días:', 'Fragen zu deinen Tagen:', 'Questions sur vos jours :', 'Günlerin hakkında sorular:', 'Perguntas sobre os seus dias:', 'Domande sui tuoi giorni:', 'Pytania o twoich dniach:', 'Vragen over je dagen:'],
 'No days matched.': ['Ningún día coincide.', 'Keine Tage passen.', 'Aucun jour ne correspond.', 'Eşleşen gün yok.', 'Nenhum dia corresponde.', 'Nessun giorno corrisponde.', 'Brak pasujących dni.', 'Geen dagen komen overeen.'],
 'question': ['pregunta', 'Frage', 'question', 'soru', 'pergunta', 'domanda', 'pytanie', 'vraag'],
 'questions': ['preguntas', 'Fragen', 'questions', 'soru', 'perguntas', 'domande', 'pytania', 'vragen'],
}
if __name__ == '__main__': apply(T)
