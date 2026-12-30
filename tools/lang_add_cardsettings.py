import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Sets all four at once. The 🎨 button on a card sets just that one.": r("Cambia las cuatro a la vez. El botón 🎨 de una tarjeta cambia solo esa.","Ändert alle vier auf einmal. Die Taste 🎨 auf einer Karte ändert nur diese.","Change les quatre d'un coup. Le bouton 🎨 d'une carte ne change qu'elle.","Dördünü birden ayarlar. Karttaki 🎨 düğmesi yalnızca o kartı ayarlar.","Altera os quatro de uma vez. O botão 🎨 de um cartão altera só esse.","Imposta tutte e quattro insieme. Il pulsante 🎨 su una scheda imposta solo quella.","Ustawia wszystkie cztery naraz. Przycisk 🎨 na karcie ustawia tylko tę jedną.","Stelt alle vier tegelijk in. De knop 🎨 op een kaart stelt alleen die in."),
 "My sleep target": r("Mi objetivo de sueño","Mein Schlafziel","Mon objectif de sommeil","Uyku hedefim","A minha meta de sono","Il mio obiettivo di sonno","Mój cel snu","Mijn slaapdoel"),
})
