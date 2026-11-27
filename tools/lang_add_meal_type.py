#!/usr/bin/env python3
"""Meal type chips on the library meal / recipe forms (v3.10.1533). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Breakfast': ['Desayuno', 'Frühstück', 'Petit-déjeuner', 'Kahvaltı', 'Pequeno-almoço', 'Colazione', 'Śniadanie', 'Ontbijt'],
 'Main meal': ['Comida principal', 'Hauptmahlzeit', 'Repas principal', 'Ana öğün', 'Refeição principal', 'Pasto principale', 'Główny posiłek', 'Hoofdmaaltijd'],
 'Either': ['Cualquiera', 'Beides', 'Les deux', 'Hangisi olursa', 'Qualquer', 'Indifferente', 'Dowolny', 'Beide'],
 '(used by Plan my week)': ['(lo usa Planificar mi semana)', '(wird von „Meine Woche planen“ genutzt)', '(utilisé par Planifier ma semaine)', '(Haftamı planla tarafından kullanılır)', '(usado por Planear a minha semana)', '(usato da Pianifica la mia settimana)', '(używane przez Zaplanuj mój tydzień)', '(gebruikt door Mijn week plannen)'],
}
if __name__ == '__main__': apply(T)
