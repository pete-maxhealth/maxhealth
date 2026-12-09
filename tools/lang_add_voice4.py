#!/usr/bin/env python3
"""In-app Emma voice download (v3.10.1704). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Download now': ['Descargar ahora', 'Jetzt laden', 'Télécharger maintenant', 'Şimdi indir', 'Descarregar agora', 'Scarica ora', 'Pobierz teraz', 'Nu downloaden'],
 'About 90 MB. Best on Wi-Fi. The voice stays on this phone and reads English only. Tap Download now to start.': ['Unos 90 MB. Mejor con Wi-Fi. La voz se queda en este teléfono y solo lee en inglés. Toca Descargar ahora para empezar.', 'Ca. 90 MB. Am besten per WLAN. Die Stimme bleibt auf diesem Telefon und liest nur Englisch. Tippe auf Jetzt laden, um zu starten.', 'Environ 90 Mo. De préférence en Wi-Fi. La voix reste sur ce téléphone et ne lit que l’anglais. Touche Télécharger maintenant pour commencer.', 'Yaklaşık 90 MB. En iyisi Wi-Fi ile. Ses bu telefonda kalır ve yalnızca İngilizce okur. Başlamak için Şimdi indir’e dokun.', 'Cerca de 90 MB. Melhor com Wi-Fi. A voz fica neste telemóvel e só lê em inglês. Toca em Descarregar agora para começar.', 'Circa 90 MB. Meglio con il Wi-Fi. La voce resta su questo telefono e legge solo in inglese. Tocca Scarica ora per iniziare.', 'Ok. 90 MB. Najlepiej przez Wi-Fi. Głos zostaje na tym telefonie i czyta tylko po angielsku. Dotknij Pobierz teraz, aby zacząć.', 'Ongeveer 90 MB. Het best via wifi. De stem blijft op deze telefoon en leest alleen Engels voor. Tik op Nu downloaden om te starten.'],
 'Starting the download…': ['Iniciando la descarga…', 'Download startet…', 'Démarrage du téléchargement…', 'İndirme başlıyor…', 'A iniciar a descarga…', 'Avvio del download…', 'Rozpoczynam pobieranie…', 'Download wordt gestart…'],
}
if __name__ == '__main__': apply(T)
