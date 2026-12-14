#!/usr/bin/env python3
"""v3.10.1779: Coach note > Talk this through with Max. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
'Talk this through with Max': ['Hablarlo con Max', 'Mit Max besprechen', 'En parler avec Max', 'Max ile konuş', 'Falar disto com o Max', 'Ne parlo con Max', 'Omów to z Maxem', 'Bespreek dit met Max'],
'Talk this Coach note through with me: what matters most, and what should I try first?': ['Repasa conmigo esta nota del Coach: qué es lo más importante y qué debería probar primero.', 'Gehe diese Coach-Notiz mit mir durch: was ist am wichtigsten und was sollte ich zuerst ausprobieren?', 'Passe cette note du Coach en revue avec moi : qu\'est-ce qui compte le plus et que dois-je essayer en premier ?', 'Bu Coach notunu benimle birlikte değerlendir: en önemli şey ne ve önce neyi denemeliyim?', 'Analisa comigo esta nota do Coach: o que importa mais e o que devo experimentar primeiro?', 'Rivedi con me questa nota del Coach: cosa conta di più e cosa dovrei provare per primo?', 'Przejdź ze mną tę notatkę Coacha: co jest najważniejsze i co powinienem wypróbować najpierw?', 'Loop deze Coach-notitie met me door: wat is het belangrijkst en wat moet ik eerst proberen?'],
}
if __name__ == '__main__': apply(T)
