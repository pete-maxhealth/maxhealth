#!/usr/bin/env python3
"""v3.10.1815: Reports > Insights shows only what needs a look. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'See the detail': ['Ver el detalle', 'Details ansehen', 'Voir le détail', 'Ayrıntıyı gör', 'Ver o detalhe', 'Vedi il dettaglio', 'Zobacz szczegóły', 'Bekijk het detail'],
 'On track': ['Vas bien', 'Im Plan', 'Dans les clous', 'Yolunda', 'No caminho certo', 'In linea', 'W normie', 'Op koers'],
 'Nothing here needs a look.': ['Aquí nada requiere atención.', 'Hier braucht nichts einen Blick.', 'Rien ici ne demande votre attention.', 'Burada bakılması gereken bir şey yok.', 'Nada aqui precisa de atenção.', 'Qui niente richiede attenzione.', 'Nic tu nie wymaga uwagi.', 'Hier hoeft niets bekeken te worden.'],
}
if __name__ == '__main__': apply(T)
