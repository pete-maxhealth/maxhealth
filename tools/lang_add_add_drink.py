#!/usr/bin/env python3
"""Add a drink (v3.10.1636). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Add a drink': ['Añadir una bebida', 'Getränk hinzufügen', 'Ajouter une boisson', 'İçecek ekle', 'Adicionar uma bebida', 'Aggiungi una bevanda', 'Dodaj napój', 'Drankje toevoegen'],
 'ADD A DRINK': ['AÑADIR UNA BEBIDA', 'GETRÄNK HINZUFÜGEN', 'AJOUTER UNE BOISSON', 'İÇECEK EKLE', 'ADICIONAR UMA BEBIDA', 'AGGIUNGI UNA BEVANDA', 'DODAJ NAPÓJ', 'DRANKJE TOEVOEGEN'],
 'STRENGTH % ABV': ['GRADUACIÓN % VOL', 'STÄRKE % VOL', 'DEGRÉ % VOL', 'ALKOL % HACİM', 'TEOR % VOL', 'GRADAZIONE % VOL', 'MOC % OBJ.', 'STERKTE % VOL'],
 'GROUP': ['GRUPO', 'GRUPPE', 'GROUPE', 'GRUP', 'GRUPO', 'GRUPPO', 'GRUPA', 'GROEP'],
 'Automatic': ['Automático', 'Automatisch', 'Automatique', 'Otomatik', 'Automático', 'Automatico', 'Automatycznie', 'Automatisch'],
 'Shorts (spirits)': ['Licores (destilados)', 'Spirituosen', 'Spiritueux', 'Sert içkiler', 'Destilados', 'Superalcolici', 'Mocne alkohole', 'Sterke drank'],
 'Beer and lager': ['Cerveza', 'Bier', 'Bière', 'Bira', 'Cerveja', 'Birra', 'Piwo', 'Bier'],
 'Wine': ['Vino', 'Wein', 'Vin', 'Şarap', 'Vinho', 'Vino', 'Wino', 'Wijn'],
 'Cocktails': ['Cócteles', 'Cocktails', 'Cocktails', 'Kokteyller', 'Cocktails', 'Cocktail', 'Koktajle', 'Cocktails'],
 '0% (alcohol-free)': ['0% (sin alcohol)', '0% (alkoholfrei)', '0% (sans alcool)', '%0 (alkolsüz)', '0% (sem álcool)', '0% (analcolico)', '0% (bezalkoholowe)', '0% (alcoholvrij)'],
 'Soft drinks': ['Refrescos', 'Softdrinks', 'Boissons gazeuses', 'Alkolsüz içecekler', 'Refrigerantes', 'Bibite analcoliche', 'Napoje bezalkoholowe', 'Frisdranken'],
 'Hot drinks': ['Bebidas calientes', 'Heißgetränke', 'Boissons chaudes', 'Sıcak içecekler', 'Bebidas quentes', 'Bevande calde', 'Napoje gorące', 'Warme dranken'],
 'My own group...': ['Mi propio grupo...', 'Meine eigene Gruppe...', 'Mon propre groupe...', 'Kendi grubum...', 'O meu próprio grupo...', 'Il mio gruppo...', 'Moja własna grupa...', 'Mijn eigen groep...'],
 'Choose...': ['Elegir...', 'Wählen...', 'Choisir...', 'Seç...', 'Escolher...', 'Scegli...', 'Wybierz...', 'Kies...'],
}
if __name__ == '__main__': apply(T)
