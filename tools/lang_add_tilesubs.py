import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "From an order": r("De un pedido","Aus einer Bestellung","D’une commande","Bir siparişten","De uma encomenda","Da un ordine","Z zamówienia","Uit een bestelling"),
 "From a receipt": r("De un recibo","Vom Kassenbon","D’un ticket","Fişten","De um talão","Da uno scontrino","Z paragonu","Van een bon"),
 "Always bought": r("Lo de siempre","Immer gekauft","Toujours achetés","Hep alınanlar","Compras habituais","Sempre comprati","Zawsze kupowane","Altijd gekocht"),
 "Tick common items": r("Marca lo común","Häufiges abhaken","Cochez le courant","Sık alınanları seç","Marque o habitual","Spunta i comuni","Zaznacz typowe","Vink gewone aan"),
 "Its ingredients": r("Sus ingredientes","Seine Zutaten","Ses ingrédients","Malzemeleri","Os ingredientes","I suoi ingredienti","Jego składniki","De ingrediënten"),
 "From your library": r("De tu biblioteca","Aus deiner Bibliothek","De votre bibliothèque","Kitaplığınızdan","Da sua biblioteca","Dalla tua libreria","Z Twojej biblioteki","Uit je bibliotheek"),
 "What it needs": r("Lo que necesita","Was er braucht","Ce qu’il faut","Gerekenler","O que precisa","Cosa serve","Czego wymaga","Wat nodig is"),
 "Use one again": r("Reutiliza una","Wieder verwenden","Réutiliser","Birini yeniden kullan","Voltar a usar","Riusane una","Użyj ponownie","Opnieuw gebruiken"),
 "Send or receive": r("Enviar o recibir","Senden oder empfangen","Envoyer ou recevoir","Gönder veya al","Enviar ou receber","Invia o ricevi","Wyślij lub odbierz","Versturen of ontvangen"),
 "Put it away": r("Guárdalo","Einräumen","Ranger","Yerleştir","Arrumar","Mettili via","Odłóż na miejsce","Opbergen"),
 "Tidy them up": r("Ordénalos","Aufräumen","Faire le tri","Düzenle","Organizar","Fai ordine","Uporządkuj","Opruimen"),
})
