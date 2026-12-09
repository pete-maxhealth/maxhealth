#!/usr/bin/env python3
"""Max shopping list shop questions (v3.10.1699). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'I do not have a shop called {0}.': ['No tengo una tienda llamada {0}.', 'Ich habe kein Geschäft namens {0}.', 'Je n’ai pas de magasin appelé {0}.', '{0} adında bir mağazam yok.', 'Não tenho uma loja chamada {0}.', 'Non ho un negozio chiamato {0}.', 'Nie mam sklepu o nazwie {0}.', 'Ik heb geen winkel met de naam {0}.'],
 '{0} is not open on your shopping list at the moment.': ['{0} no está abierta en tu lista de la compra ahora mismo.', '{0} ist in deiner Einkaufsliste gerade nicht geöffnet.', '{0} n’est pas ouvert dans ta liste de courses pour le moment.', '{0} şu anda alışveriş listende açık değil.', '{0} não está aberta na tua lista de compras neste momento.', '{0} non è aperto nella tua lista della spesa al momento.', '{0} nie jest teraz otwarty na twojej liście zakupów.', '{0} staat op dit moment niet open op je boodschappenlijst.'],
 'Which shop is {0} for? Tap one.': ['¿Para qué tienda es {0}? Toca una.', 'Für welches Geschäft ist {0}? Tippe eines an.', 'Pour quel magasin est {0} ? Touches-en un.', '{0} hangi mağaza için? Birine dokun.', 'Para que loja é {0}? Toca numa.', 'Per quale negozio è {0}? Tocca uno.', 'Do którego sklepu jest {0}? Dotknij jednego.', 'Voor welke winkel is {0}? Tik er een aan.'],
}
if __name__ == '__main__': apply(T)
