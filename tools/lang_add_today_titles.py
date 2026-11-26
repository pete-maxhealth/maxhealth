#!/usr/bin/env python3
"""Today tile titles and "?" texts for Weight, Day mode, Ketosis / Carbs, Calories & macros, Goal check; Settings > About Screen check (v3.10.1523).
Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording. The Screen check RESULT is deliberately English (it is read by the developer)."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Day mode': ['Modo del día', 'Tagesmodus', 'Mode du jour', 'Gün modu', 'Modo do dia', 'Modalità del giorno', 'Tryb dnia', 'Dagmodus'],
 'Ketosis / Carbs': ['Cetosis / Carbohidratos', 'Ketose / Kohlenhydrate', 'Cétose / Glucides', 'Ketoz / Karbonhidrat', 'Cetose / Carboidratos', 'Chetosi / Carboidrati', 'Ketoza / Węglowodany', 'Ketose / Koolhydraten'],
 'Calories & macros': ['Calorías y macros', 'Kalorien & Makros', 'Calories et macros', 'Kalori ve makrolar', 'Calorias e macros', 'Calorie e macro', 'Kalorie i makroskładniki', 'Calorieën & macro’s'],
 'Goal check': ['Revisión del objetivo', 'Zielcheck', 'Vérification de l’objectif', 'Hedef kontrolü', 'Verificação da meta', 'Controllo dell’obiettivo', 'Kontrola celu', 'Doelcheck'],
 '⚖️ Weight': ['⚖️ Peso', '⚖️ Gewicht', '⚖️ Poids', '⚖️ Kilo', '⚖️ Peso', '⚖️ Peso', '⚖️ Waga', '⚖️ Gewicht'],
 'Tell the app what kind of day this is. Standard is a normal day, Occasion is for something different (a treatment day, travel, a social event) and Holiday has its own looser carb ceiling. Tap a mode to add tags for the day.': [
  'Dile a la app qué tipo de día es. Estándar es un día normal, Ocasión es para algo distinto (un día de tratamiento, un viaje, un evento social) y Vacaciones tiene su propio tope de carbohidratos, más flexible. Toca un modo para añadir etiquetas al día.',
  'Sag der App, was für ein Tag heute ist. Standard ist ein normaler Tag, Anlass ist für etwas Besonderes (ein Behandlungstag, eine Reise, ein gesellschaftliches Ereignis) und Urlaub hat eine eigene, lockerere Kohlenhydratgrenze. Tippe auf einen Modus, um Tags für den Tag hinzuzufügen.',
  'Dites à l’appli quel type de jour c’est. Standard est un jour normal, Occasion est pour quelque chose de différent (un jour de traitement, un voyage, un événement social) et Vacances a son propre plafond de glucides, plus souple. Touchez un mode pour ajouter des étiquettes à la journée.',
  'Uygulamaya bugünün nasıl bir gün olduğunu söyle. Standart normal bir gündür, Özel durum farklı bir şey içindir (tedavi günü, seyahat, sosyal bir etkinlik) ve Tatil’in kendine ait, daha esnek bir karbonhidrat sınırı vardır. Güne etiket eklemek için bir moda dokun.',
  'Diga à app que tipo de dia é. Padrão é um dia normal, Ocasião é para algo diferente (um dia de tratamento, uma viagem, um evento social) e Férias tem o seu próprio limite de hidratos de carbono, mais flexível. Toque num modo para adicionar etiquetas ao dia.',
  'Di’ all’app che tipo di giorno è. Standard è un giorno normale, Occasione è per qualcosa di diverso (un giorno di terapia, un viaggio, un evento sociale) e Vacanza ha un proprio limite di carboidrati, più flessibile. Tocca una modalità per aggiungere etichette al giorno.',
  'Powiedz aplikacji, jaki to dzień. Standardowy to zwykły dzień, Okazja jest na coś innego (dzień leczenia, podróż, wydarzenie towarzyskie), a Urlop ma własny, luźniejszy limit węglowodanów. Dotknij trybu, aby dodać tagi do dnia.',
  'Vertel de app wat voor dag het is. Standaard is een gewone dag, Gelegenheid is voor iets anders (een behandeldag, een reis, een sociaal evenement) en Vakantie heeft een eigen, ruimere koolhydraatgrens. Tik op een modus om labels aan de dag toe te voegen.'],
 'Shows how today’s carbs sit against your carb zones, plus your logging streak. Tap the bar to see the zones and the GKI note. It updates as you log.': [
  'Muestra cómo están los carbohidratos de hoy frente a tus zonas de carbohidratos, además de tu racha de registros. Toca la barra para ver las zonas y la nota sobre el GKI. Se actualiza a medida que registras.',
  'Zeigt, wo die heutigen Kohlenhydrate in deinen Kohlenhydratzonen liegen, dazu deine Eintragsserie. Tippe auf den Balken, um die Zonen und den GKI-Hinweis zu sehen. Er aktualisiert sich, während du einträgst.',
  'Montre où se situent les glucides d’aujourd’hui par rapport à vos zones de glucides, ainsi que votre série de saisies. Touchez la barre pour voir les zones et la note sur le GKI. Elle se met à jour au fil de vos saisies.',
  'Bugünkü karbonhidratların karbonhidrat bölgelerine göre nerede olduğunu ve kayıt serini gösterir. Bölgeleri ve GKI notunu görmek için çubuğa dokun. Kayıt girdikçe güncellenir.',
  'Mostra onde estão os hidratos de carbono de hoje em relação às suas zonas de hidratos, e a sua sequência de registos. Toque na barra para ver as zonas e a nota sobre o GKI. Atualiza-se à medida que regista.',
  'Mostra dove si collocano i carboidrati di oggi rispetto alle tue zone di carboidrati, più la tua serie di registrazioni. Tocca la barra per vedere le zone e la nota sul GKI. Si aggiorna man mano che registri.',
  'Pokazuje, jak dzisiejsze węglowodany mają się do twoich stref węglowodanów, oraz twoją serię wpisów. Dotknij paska, aby zobaczyć strefy i uwagę o GKI. Aktualizuje się w miarę zapisywania.',
  'Laat zien hoe de koolhydraten van vandaag zich verhouden tot je koolhydraatzones, plus je reeks aan registraties. Tik op de balk om de zones en de GKI-opmerking te zien. Het wordt bijgewerkt terwijl je registreert.'],
 'Today’s calories, protein, carbs and fat against your targets, then food in, exercise out and what is left. Tap a tile to see its chart.': [
  'Las calorías, proteínas, carbohidratos y grasas de hoy frente a tus objetivos, y después lo que entra con la comida, lo que sale con el ejercicio y lo que queda. Toca un recuadro para ver su gráfico.',
  'Die heutigen Kalorien, Eiweiß, Kohlenhydrate und Fett im Vergleich zu deinen Zielen, dazu Nahrung rein, Bewegung raus und was übrig bleibt. Tippe auf eine Kachel, um ihr Diagramm zu sehen.',
  'Les calories, protéines, glucides et lipides d’aujourd’hui face à vos objectifs, puis ce qui entre avec les repas, ce qui sort avec l’exercice et ce qu’il reste. Touchez une tuile pour voir son graphique.',
  'Bugünkü kalori, protein, karbonhidrat ve yağın hedeflerinle karşılaştırması; ardından yemekle giren, egzersizle çıkan ve kalan miktar. Grafiğini görmek için bir kutucuğa dokun.',
  'As calorias, proteínas, hidratos de carbono e gorduras de hoje face aos seus objetivos, depois o que entra com a comida, o que sai com o exercício e o que resta. Toque num mosaico para ver o gráfico.',
  'Le calorie, proteine, carboidrati e grassi di oggi rispetto ai tuoi obiettivi, poi cibo in entrata, esercizio in uscita e quello che resta. Tocca un riquadro per vedere il suo grafico.',
  'Dzisiejsze kalorie, białko, węglowodany i tłuszcz na tle twoich celów, a potem jedzenie na wejściu, ćwiczenia na wyjściu i to, co zostało. Dotknij kafelka, aby zobaczyć jego wykres.',
  'De calorieën, eiwitten, koolhydraten en vet van vandaag tegenover je doelen, daarna eten erin, beweging eruit en wat er over is. Tik op een tegel om de grafiek te zien.'],
 'Compares where your weight has actually moved over the chosen period with the direction your goal needs, and tells you if they do not match. Pick the period with the date range control.': [
  'Compara hacia dónde se ha movido realmente tu peso en el periodo elegido con la dirección que necesita tu objetivo, y te avisa si no coinciden. Elige el periodo con el control de rango de fechas.',
  'Vergleicht, wohin sich dein Gewicht im gewählten Zeitraum tatsächlich bewegt hat, mit der Richtung, die dein Ziel braucht, und sagt dir, wenn sie nicht zusammenpassen. Wähle den Zeitraum mit der Datumsbereichs-Auswahl.',
  'Compare l’évolution réelle de votre poids sur la période choisie avec la direction qu’exige votre objectif, et vous prévient si elles ne correspondent pas. Choisissez la période avec le sélecteur de dates.',
  'Seçilen dönemde kilonun gerçekte nereye gittiğini hedefinin gerektirdiği yönle karşılaştırır ve uyuşmuyorlarsa söyler. Dönemi tarih aralığı denetimiyle seç.',
  'Compara para onde o seu peso realmente se moveu no período escolhido com a direção que a sua meta exige, e avisa se não coincidirem. Escolha o período com o controlo do intervalo de datas.',
  'Confronta come si è mosso davvero il tuo peso nel periodo scelto con la direzione richiesta dal tuo obiettivo e ti avvisa se non coincidono. Scegli il periodo con il controllo dell’intervallo di date.',
  'Porównuje, jak twoja waga faktycznie zmieniła się w wybranym okresie, z kierunkiem, którego wymaga twój cel, i informuje, gdy się nie zgadzają. Okres wybierzesz kontrolką zakresu dat.',
  'Vergelijkt hoe je gewicht zich in de gekozen periode echt heeft bewogen met de richting die je doel nodig heeft, en meldt het als ze niet overeenkomen. Kies de periode met de datumbereikknop.'],
 'Your latest logged weight, when it was last updated and your target. The lines under it show how far you are from the target and where the recent trend is heading. Tap Update to log a new weight.': [
  'Tu último peso registrado, cuándo se actualizó y tu objetivo. Las líneas de debajo muestran cuánto te falta para el objetivo y hacia dónde va la tendencia reciente. Toca Actualizar para registrar un peso nuevo.',
  'Dein zuletzt eingetragenes Gewicht, wann es zuletzt aktualisiert wurde, und dein Ziel. Die Zeilen darunter zeigen, wie weit du vom Ziel entfernt bist und wohin der jüngste Trend geht. Tippe auf Aktualisieren, um ein neues Gewicht einzutragen.',
  'Votre dernier poids saisi, la date de sa dernière mise à jour et votre objectif. Les lignes dessous montrent la distance à l’objectif et la direction de la tendance récente. Touchez Mettre à jour pour saisir un nouveau poids.',
  'Kaydettiğin son kilo, ne zaman güncellendiği ve hedefin. Altındaki satırlar hedefe ne kadar kaldığını ve son eğilimin nereye gittiğini gösterir. Yeni bir kilo girmek için Güncelle’ye dokun.',
  'O seu último peso registado, quando foi atualizado e a sua meta. As linhas por baixo mostram quanto falta para a meta e para onde vai a tendência recente. Toque em Atualizar para registar um novo peso.',
  'Il tuo ultimo peso registrato, quando è stato aggiornato e il tuo obiettivo. Le righe sotto mostrano quanto manca all’obiettivo e dove sta andando la tendenza recente. Tocca Aggiorna per registrare un nuovo peso.',
  'Twoja ostatnio zapisana waga, kiedy została zaktualizowana i twój cel. Linie pod spodem pokazują, ile brakuje do celu i dokąd zmierza ostatni trend. Dotknij Aktualizuj, aby zapisać nową wagę.',
  'Je laatst vastgelegde gewicht, wanneer het voor het laatst is bijgewerkt en je doel. De regels eronder tonen hoe ver je van het doel af bent en waar de recente trend naartoe gaat. Tik op Bijwerken om een nieuw gewicht vast te leggen.'],
 '📐 SCREEN CHECK': ['📐 REVISAR PANTALLA', '📐 BILDSCHIRM-CHECK', '📐 VÉRIFIER L’ÉCRAN', '📐 EKRAN KONTROLÜ', '📐 VERIFICAR O ECRÃ', '📐 CONTROLLO SCHERMO', '📐 SPRAWDŹ EKRAN', '📐 SCHERMCHECK'],
 'Screen check': ['Revisar pantalla', 'Bildschirm-Check', 'Vérifier l’écran', 'Ekran kontrolü', 'Verificar o ecrã', 'Controllo schermo', 'Sprawdź ekran', 'Schermcheck'],
 'If part of the screen is cut off on the right, tap this and send a screenshot of the result. It shows your screen width and which part of the page is wider than it.': [
  'Si parte de la pantalla aparece cortada a la derecha, toca esto y envía una captura del resultado. Muestra el ancho de tu pantalla y qué parte de la página es más ancha.',
  'Wenn ein Teil des Bildschirms rechts abgeschnitten ist, tippe hier und sende einen Screenshot des Ergebnisses. Er zeigt deine Bildschirmbreite und welcher Teil der Seite breiter ist.',
  'Si une partie de l’écran est coupée à droite, touchez ceci et envoyez une capture du résultat. Il indique la largeur de votre écran et quelle partie de la page est plus large.',
  'Ekranın sağ tarafı kesiliyorsa buna dokun ve sonucun ekran görüntüsünü gönder. Ekran genişliğini ve sayfanın hangi bölümünün ondan geniş olduğunu gösterir.',
  'Se parte do ecrã aparecer cortada à direita, toque aqui e envie uma captura do resultado. Mostra a largura do seu ecrã e que parte da página é mais larga.',
  'Se una parte dello schermo è tagliata a destra, tocca qui e invia una schermata del risultato. Mostra la larghezza del tuo schermo e quale parte della pagina è più larga.',
  'Jeśli część ekranu jest ucięta po prawej, dotknij tego i wyślij zrzut wyniku. Pokazuje szerokość twojego ekranu i która część strony jest od niej szersza.',
  'Als een deel van het scherm rechts is afgesneden, tik hierop en stuur een schermafbeelding van het resultaat. Het toont je schermbreedte en welk deel van de pagina breder is.'],
}
if __name__ == '__main__': apply(T)
