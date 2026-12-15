#!/usr/bin/env python3
"""v3.10.1781: Monthly summary > Talk this summary through with Max. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. ('Talk this through with Max' was added in v3.10.1779.)"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
'Talk this summary through with me: what matters most, and what should I try first?': ['Repasa conmigo este resumen: qué es lo más importante y qué debería probar primero.', 'Gehe diese Zusammenfassung mit mir durch: was ist am wichtigsten und was sollte ich zuerst ausprobieren?', 'Passe ce résumé en revue avec moi : qu\'est-ce qui compte le plus et que dois-je essayer en premier ?', 'Bu özeti benimle birlikte değerlendir: en önemli şey ne ve önce neyi denemeliyim?', 'Analisa comigo este resumo: o que importa mais e o que devo experimentar primeiro?', 'Rivedi con me questo riepilogo: cosa conta di più e cosa dovrei provare per primo?', 'Przejdź ze mną to podsumowanie: co jest najważniejsze i co powinienem wypróbować najpierw?', 'Loop deze samenvatting met me door: wat is het belangrijkst en wat moet ik eerst proberen?'],
}
if __name__ == '__main__': apply(T)
