#!/usr/bin/env python3
"""v3.10.1836: Max 'Did you mean' for foods that sound close. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Did you mean one of these? Tap it to set the amount. Nothing is logged until you confirm.': ['¿Quisiste decir alguno de estos? Púlsalo para fijar la cantidad. No se registra nada hasta que confirmes.', 'Meintest du eine davon? Tippe darauf, um die Menge einzustellen. Nichts wird gespeichert, bis du bestätigst.', 'Vouliez-vous dire l’un de ceux-ci ? Touchez-le pour régler la quantité. Rien n’est enregistré avant votre confirmation.', 'Bunlardan birini mi demek istedin? Miktarı ayarlamak için dokun. Onaylayana kadar hiçbir şey kaydedilmez.', 'Quis dizer um destes? Toque para definir a quantidade. Nada é registado até confirmar.', 'Intendevi uno di questi? Toccalo per impostare la quantità. Nulla viene registrato finché non confermi.', 'Czy chodziło o jedno z tych? Dotknij, aby ustawić ilość. Nic nie zostanie zapisane, dopóki nie potwierdzisz.', 'Bedoelde je een van deze? Tik erop om de hoeveelheid in te stellen. Er wordt niets vastgelegd tot je bevestigt.'],
}
if __name__ == '__main__': apply(T)
