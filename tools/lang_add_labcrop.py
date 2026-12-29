import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
apply({
 "HIDE YOUR DETAILS": ["OCULTA TUS DATOS", "DATEN VERDECKEN", "MASQUEZ VOS DONNÉES", "BİLGİLERİNİZİ GİZLEYİN", "OCULTE OS SEUS DADOS", "NASCONDI I TUOI DATI", "UKRYJ SWOJE DANE", "VERBERG JE GEGEVENS"],
 "Read": ["Leer", "Lesen", "Lire", "Oku", "Ler", "Leggi", "Odczytaj", "Lezen"],
 "Slide until your name and NHS number are blacked out. Nothing is sent until you tap Read.": ["Desliza hasta tapar tu nombre y número de paciente. No se envía nada hasta que pulses Leer.", "Schiebe, bis Name und Patientennummer geschwärzt sind. Erst mit Lesen wird etwas gesendet.", "Faites glisser jusqu'à masquer votre nom et votre numéro de patient. Rien n'est envoyé avant Lire.", "Adınız ve hasta numaranız kararana kadar kaydırın. Oku'ya dokunmadan hiçbir şey gönderilmez.", "Deslize até tapar o nome e o número de utente. Nada é enviado até tocar em Ler.", "Scorri finché nome e numero paziente sono oscurati. Nulla viene inviato finché non tocchi Leggi.", "Przesuwaj, aż imię i numer pacjenta będą zaczernione. Nic nie jest wysyłane przed stuknięciem Odczytaj.", "Schuif tot je naam en patiëntnummer zwart zijn. Er wordt niets verstuurd tot je op Lezen tikt."],
 "Only the first 6 pictures will be read.": ["Solo se leerán las 6 primeras imágenes.", "Nur die ersten 6 Bilder werden gelesen.", "Seules les 6 premières images seront lues.", "Yalnızca ilk 6 resim okunacak.", "Só serão lidas as primeiras 6 imagens.", "Verranno lette solo le prime 6 immagini.", "Odczytanych zostanie tylko 6 pierwszych obrazów.", "Alleen de eerste 6 afbeeldingen worden gelezen."],
 "Cut from top": ["Cortar arriba", "Oben abschneiden", "Couper en haut", "Üstten kes", "Cortar em cima", "Taglia in alto", "Przytnij od góry", "Boven wegsnijden"],
 "Cut from bottom": ["Cortar abajo", "Unten abschneiden", "Couper en bas", "Alttan kes", "Cortar em baixo", "Taglia in basso", "Przytnij od dołu", "Onder wegsnijden"],
})
apply({
 "Last {0} on {1}": ["Último: {0} el {1}", "Zuletzt {0} am {1}", "Dernier : {0} le {1}", "Son: {0} ({1})", "Último: {0} em {1}", "Ultimo: {0} il {1}", "Ostatnio {0} dnia {1}", "Laatst {0} op {1}"],
})
apply({
 "No lab panels in this date range.": ["No hay análisis en este periodo.", "Keine Laborwerte in diesem Zeitraum.", "Aucune analyse sur cette période.", "Bu tarih aralığında tahlil yok.", "Sem análises neste período.", "Nessun esame in questo periodo.", "Brak wyników w tym okresie.", "Geen uitslagen in deze periode."],
 "In range": ["En rango", "Im Bereich", "Dans la norme", "Aralıkta", "Dentro do intervalo", "Nella norma", "W normie", "Binnen bereik"],
 "Out of range": ["Fuera de rango", "Außerhalb", "Hors norme", "Aralık dışı", "Fora do intervalo", "Fuori norma", "Poza normą", "Buiten bereik"],
})
