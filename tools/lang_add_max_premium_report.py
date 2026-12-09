#!/usr/bin/env python3
"""Max says report-writing is Premium (v3.10.1695). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'Writing and reading a report out to you is part of the full Max (Premium). I have opened Reports for you.': [
 'Redactar y leerte un informe es parte del Max completo (Premium). Te he abierto Informes.',
 'Einen Bericht für dich zu schreiben und vorzulesen gehört zum vollen Max (Premium). Ich habe die Berichte für dich geöffnet.',
 'Rédiger un rapport et te le lire fait partie du Max complet (Premium). J’ai ouvert les Rapports pour toi.',
 'Rapor yazıp sana okumak tam Max’in (Premium) bir parçasıdır. Raporlar’ı senin için açtım.',
 'Escrever e ler-te um relatório faz parte do Max completo (Premium). Abri os Relatórios para ti.',
 'Scrivere e leggerti un rapporto fa parte del Max completo (Premium). Ho aperto i Rapporti per te.',
 'Napisanie i przeczytanie raportu na głos to część pełnego Maxa (Premium). Otworzyłem dla ciebie Raporty.',
 'Een rapport schrijven en voorlezen hoort bij de volledige Max (Premium). Ik heb Rapporten voor je geopend.']}
if __name__ == '__main__': apply(T)
