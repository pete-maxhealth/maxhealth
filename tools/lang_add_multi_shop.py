#!/usr/bin/env python3
"""Items sold in more than one shop (v3.10.1580). Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'SOLD AT': ['VENDIDO EN','ERHÄLTLICH BEI','VENDU CHEZ','SATIŞ YERİ','VENDIDO EM','VENDUTO DA','DOSTĘPNE W','VERKRIJGBAAR BIJ'],
 '(only if you buy it in more than one shop)': ['(solo si lo compras en más de una tienda)','(nur wenn du es in mehr als einem Geschäft kaufst)','(seulement si vous l’achetez dans plus d’un magasin)','(yalnızca birden fazla mağazadan alıyorsanız)','(só se o comprar em mais de uma loja)','(solo se lo compri in più di un negozio)','(tylko jeśli kupujesz w więcej niż jednym sklepie)','(alleen als je het in meer dan één winkel koopt)'],
 'also at {0}': ['también en {0}','auch bei {0}','aussi chez {0}','ayrıca {0}','também em {0}','anche da {0}','także w {0}','ook bij {0}'],
 'Where will you buy it?': ['¿Dónde lo comprarás?','Wo kaufst du es?','Où l’achèterez-vous ?','Nereden alacaksınız?','Onde o vai comprar?','Dove lo comprerai?','Gdzie to kupisz?','Waar ga je het kopen?'],
 '{0} is already on your {1} list, and you buy it at {2} too. It stays on one list so you do not buy it twice.': ['{0} ya está en tu lista de {1}, y también lo compras en {2}. Se queda en una sola lista para no comprarlo dos veces.','{0} steht schon auf deiner {1}-Liste, und du kaufst es auch bei {2}. Es bleibt auf einer Liste, damit du es nicht doppelt kaufst.','{0} est déjà sur votre liste {1}, et vous l’achetez aussi chez {2}. Il reste sur une seule liste pour ne pas l’acheter deux fois.','{0} zaten {1} listenizde ve onu {2} mağazasından da alıyorsunuz. İki kez almamanız için tek listede kalır.','{0} já está na sua lista {1}, e também o compra em {2}. Fica numa só lista para não o comprar duas vezes.','{0} è già nella tua lista {1}, e lo compri anche da {2}. Resta in una sola lista per non comprarlo due volte.','{0} jest już na Twojej liście {1}, a kupujesz to też w {2}. Zostaje na jednej liście, żebyś nie kupił dwa razy.','{0} staat al op je {1}-lijst en je koopt het ook bij {2}. Het blijft op één lijst, zodat je het niet twee keer koopt.'],
 'Keep it at {0}': ['Dejarlo en {0}','Bei {0} lassen','Le garder chez {0}','{0} listesinde kalsın','Manter em {0}','Tienilo da {0}','Zostaw w {0}','Houden bij {0}'],
 'Move it to {0}': ['Pasarlo a {0}','Zu {0} verschieben','Le déplacer vers {0}','{0} listesine taşı','Passar para {0}','Spostalo su {0}','Przenieś do {0}','Verplaatsen naar {0}'],
 'Open the ingredient': ['Abrir el ingrediente','Zutat öffnen','Ouvrir l’ingrédient','Malzemeyi aç','Abrir o ingrediente','Apri l’ingrediente','Otwórz składnik','Ingrediënt openen'],
 '{0} moved to your {1} list': ['{0} pasado a tu lista de {1}','{0} auf deine {1}-Liste verschoben','{0} déplacé vers votre liste {1}','{0}, {1} listenize taşındı','{0} passou para a sua lista {1}','{0} spostato nella tua lista {1}','{0} przeniesiono na Twoją listę {1}','{0} verplaatst naar je {1}-lijst'],
}
if __name__ == '__main__': apply(T)
