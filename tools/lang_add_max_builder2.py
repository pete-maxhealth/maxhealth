#!/usr/bin/env python3
"""v3.10.1803: Build a question gains between / has data / has no data / tagged, and the original Reports filter sits in a fold. Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written: flag for native review."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'between': ['entre', 'zwischen', 'entre', 'arasında', 'entre', 'tra', 'między', 'tussen'],
 'has data': ['tiene datos', 'hat Daten', 'a des données', 'verisi var', 'tem dados', 'ha dati', 'ma dane', 'heeft gegevens'],
 'has no data': ['no tiene datos', 'hat keine Daten', 'n’a pas de données', 'verisi yok', 'não tem dados', 'non ha dati', 'nie ma danych', 'heeft geen gegevens'],
 'tagged': ['con la etiqueta', 'mit Tag', 'avec l’étiquette', 'etiketli', 'com a etiqueta', 'con l’etichetta', 'z tagiem', 'met label'],
 'and': ['y', 'und', 'et', 've', 'e', 'e', 'i', 'en'],
 'TAGGED': ['ETIQUETA', 'TAG', 'ÉTIQUETTE', 'ETİKET', 'ETIQUETA', 'ETICHETTA', 'TAG', 'LABEL'],
 'any tag (optional)': ['cualquier etiqueta (opcional)', 'beliebiger Tag (optional)', 'toute étiquette (facultatif)', 'herhangi bir etiket (isteğe bağlı)', 'qualquer etiqueta (opcional)', 'qualsiasi etichetta (facoltativo)', 'dowolny tag (opcjonalnie)', 'elk label (optioneel)'],
 'The original filter (one condition, shows the matching days)': ['El filtro original (una condición, muestra los días que coinciden)', 'Der ursprüngliche Filter (eine Bedingung, zeigt die passenden Tage)', 'Le filtre d’origine (une condition, affiche les jours correspondants)', 'Özgün filtre (tek koşul, eşleşen günleri gösterir)', 'O filtro original (uma condição, mostra os dias correspondentes)', 'Il filtro originale (una condizione, mostra i giorni corrispondenti)', 'Oryginalny filtr (jeden warunek, pokazuje pasujące dni)', 'Het oorspronkelijke filter (één voorwaarde, toont de passende dagen)'],
}
if __name__ == '__main__': apply(T)
