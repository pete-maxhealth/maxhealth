#!/usr/bin/env python3
"""21 Dec 2026 (v3.10.1889): new lab markers (iron, B12, folate, red cell indices) and the lab-flag choice. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted; existing keys skipped."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
 'Iron, B12 & Folate': ['Hierro, B12 y folato', 'Eisen, B12 & Folat', 'Fer, B12 et folate', 'Demir, B12 ve folat', 'Ferro, B12 e folato', 'Ferro, B12 e folato', 'Żelazo, B12 i folian', 'IJzer, B12 & foliumzuur'],
 'Red Blood Cell Count': ['Recuento de glóbulos rojos', 'Rote Blutkörperchen', 'Globules rouges', 'Kırmızı kan hücresi sayısı', 'Contagem de glóbulos vermelhos', 'Conta dei globuli rossi', 'Liczba czerwonych krwinek', 'Rode bloedcellen'],
 'Ferritin': ['Ferritina', 'Ferritin', 'Ferritine', 'Ferritin', 'Ferritina', 'Ferritina', 'Ferrytyna', 'Ferritine'],
 'Iron Saturation': ['Saturación de hierro', 'Eisensättigung', 'Saturation du fer', 'Demir satürasyonu', 'Saturação de ferro', 'Saturazione del ferro', 'Wysycenie żelaza', 'IJzerverzadiging'],
 'Vitamin B12': ['Vitamina B12', 'Vitamin B12', 'Vitamine B12', 'B12 vitamini', 'Vitamina B12', 'Vitamina B12', 'Witamina B12', 'Vitamine B12'],
 'Folate': ['Folato', 'Folat', 'Folate', 'Folat', 'Folato', 'Folato', 'Folian', 'Foliumzuur'],
 'Lab flag: not given': ['Marca del laboratorio: no indicada', 'Laborhinweis: nicht angegeben', 'Indicateur du labo : non fourni', 'Laboratuvar işareti: belirtilmedi', 'Sinalização do laboratório: não indicada', 'Segnalazione del laboratorio: non indicata', 'Oznaczenie laboratorium: brak', 'Labmarkering: niet opgegeven'],
 'In range': ['En rango', 'Im Bereich', 'Dans la norme', 'Aralıkta', 'Dentro do intervalo', 'Nella norma', 'W normie', 'Binnen bereik'],
 'Out of range': ['Fuera de rango', 'Außerhalb des Bereichs', 'Hors norme', 'Aralık dışında', 'Fora do intervalo', 'Fuori norma', 'Poza normą', 'Buiten bereik'],
})
