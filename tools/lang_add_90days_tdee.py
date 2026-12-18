#!/usr/bin/env python3
"""18 Dec 2026 (v3.10.1881): '90 Days' range buttons and the 'Use N as my TDEE' button. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
 '90 Days': ['90 días', '90 Tage', '90 jours', '90 gün', '90 dias', '90 giorni', '90 dni', '90 dagen'],
 '90 days': ['90 días', '90 Tage', '90 jours', '90 gün', '90 dias', '90 giorni', '90 dni', '90 dagen'],
 'Use {0} as my TDEE': ['Usar {0} como mi TDEE', '{0} als mein TDEE übernehmen', 'Utiliser {0} comme mon TDEE', '{0} değerini TDEE’m olarak kullan', 'Usar {0} como o meu TDEE', 'Usa {0} come mio TDEE', 'Użyj {0} jako mojego TDEE', 'Gebruik {0} als mijn TDEE'],
})
