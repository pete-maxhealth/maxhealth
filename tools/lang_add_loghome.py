import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Good morning.": r("Buenos días.","Guten Morgen.","Bonjour.","Günaydın.","Bom dia.","Buongiorno.","Dzień dobry.","Goedemorgen."),
 "Good afternoon.": r("Buenas tardes.","Guten Tag.","Bon après-midi.","İyi günler.","Boa tarde.","Buon pomeriggio.","Miłego popołudnia.","Goedemiddag."),
 "Good evening.": r("Buenas noches.","Guten Abend.","Bonsoir.","İyi akşamlar.","Boa noite.","Buonasera.","Dobry wieczór.","Goedenavond."),
 "What are you having?": r("¿Qué vas a tomar?","Was gibt es bei dir?","Qu'est-ce que vous prenez ?","Ne yiyorsunuz?","O que vai comer?","Cosa mangi?","Co dziś jesz?","Wat eet je?"),
 "Today so far": r("Hoy hasta ahora","Heute bisher","Aujourd'hui jusqu'ici","Bugün şu ana kadar","Hoje até agora","Oggi finora","Dzisiaj do tej pory","Vandaag tot nu toe"),
 "Photo": r("Foto","Foto","Photo","Fotoğraf","Foto","Foto","Zdjęcie","Foto"),
 "Snap your plate": r("Fotografía tu plato","Teller fotografieren","Photographiez l'assiette","Tabağını çek","Fotografe o prato","Fotografa il piatto","Sfotografuj talerz","Fotografeer je bord"),
 "Barcode": r("Código de barras","Barcode","Code-barres","Barkod","Código de barras","Codice a barre","Kod kreskowy","Barcode"),
 "Scan the pack": r("Escanea el envase","Packung scannen","Scannez le paquet","Paketi tara","Leia a embalagem","Scansiona la confezione","Zeskanuj opakowanie","Scan de verpakking"),
 "My foods": r("Mis alimentos","Meine Lebensmittel","Mes aliments","Yiyeceklerim","Os meus alimentos","I miei alimenti","Moje produkty","Mijn voedsel"),
 "Search your library": r("Busca en tu biblioteca","Bibliothek durchsuchen","Cherchez dans la bibliothèque","Kitaplığında ara","Procure na biblioteca","Cerca nella libreria","Szukaj w bibliotece","Zoek in je bibliotheek"),
 "Speak": r("Hablar","Sprechen","Parler","Konuş","Falar","Parla","Mów","Spreek"),
 "Say what you ate": r("Di lo que comiste","Sag, was du gegessen hast","Dites ce que vous avez mangé","Ne yediğini söyle","Diga o que comeu","Di' cosa hai mangiato","Powiedz, co jadłeś","Zeg wat je at"),
 "Recipes": r("Recetas","Rezepte","Recettes","Tarifler","Receitas","Ricette","Przepisy","Recepten"),
 "Your saved dishes": r("Tus platos guardados","Gespeicherte Gerichte","Vos plats enregistrés","Kayıtlı yemeklerin","Os seus pratos guardados","I tuoi piatti salvati","Twoje zapisane dania","Je bewaarde gerechten"),
 "Type it": r("Escríbelo","Eintippen","Saisir","Yaz","Escrever","Scrivilo","Wpisz","Typ het"),
 "Log or ask": r("Registra o pregunta","Erfassen oder fragen","Noter ou demander","Kaydet veya sor","Registe ou pergunte","Registra o chiedi","Zapisz lub zapytaj","Noteer of vraag"),
 "Show or hide the start panel": r("Mostrar u ocultar el panel inicial","Startfeld ein- oder ausblenden","Afficher ou masquer le panneau d'accueil","Başlangıç panelini göster veya gizle","Mostrar ou ocultar o painel inicial","Mostra o nascondi il pannello iniziale","Pokaż lub ukryj panel startowy","Startpaneel tonen of verbergen"),
})
