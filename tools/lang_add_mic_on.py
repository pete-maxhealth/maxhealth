#!/usr/bin/env python3
"""Hey Max listening switched on by voice (v3.10.1864). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
'Listening for "Hey Max" is on. Say "turn mic off" to stop it.': ['La escucha de "Hey Max" está activada. Di "apagar micrófono" para detenerla.', 'Das Hören auf „Hey Max“ ist an. Sage „Mikrofon aus“, um es zu beenden.', 'L’écoute de « Hey Max » est activée. Dis « coupe le micro » pour l’arrêter.', '"Hey Max" dinleme açık. Durdurmak için "mikrofonu kapat" de.', 'A escuta de "Hey Max" está ativada. Diga "desligar microfone" para parar.', 'L’ascolto di "Hey Max" è attivo. Di’ "spegni il microfono" per fermarlo.', 'Nasłuchiwanie „Hey Max” jest włączone. Powiedz „wyłącz mikrofon”, aby je zatrzymać.', 'Luisteren naar "Hey Max" staat aan. Zeg "microfoon uit" om te stoppen.'],
}
if __name__ == '__main__': apply(T)
