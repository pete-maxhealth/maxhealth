#!/usr/bin/env python3
"""v3.10.1782: Max stop speaking / thanks. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
'Stop speaking': ['Dejar de hablar', 'Sprechen beenden', 'Arrêter de parler', 'Konuşmayı durdur', 'Parar de falar', 'Smetti di parlare', 'Przestań mówić', 'Stop met praten'],
'Okay.': ['Vale.', 'Okay.', "D'accord.", 'Tamam.', 'Está bem.', 'Va bene.', 'Dobrze.', 'Oké.'],
'Okay. I am here when you need me.': ['Vale. Estoy aquí cuando me necesites.', 'Okay. Ich bin da, wenn du mich brauchst.', "D'accord. Je suis là quand tu as besoin de moi.", 'Tamam. Bana ihtiyacın olduğunda buradayım.', 'Está bem. Estou aqui quando precisares.', 'Va bene. Sono qui quando hai bisogno.', 'Dobrze. Jestem tu, gdy mnie potrzebujesz.', 'Oké. Ik ben er als je me nodig hebt.'],
}
if __name__ == '__main__': apply(T)
