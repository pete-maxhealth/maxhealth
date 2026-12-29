#!/usr/bin/env python3
"""Missed day: pickers and a clear save (v3.10.1922). Order: es, de, fr, tr, pt, it, pl, nl. Machine-assisted wording."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
"Nothing to save": ["Nada que guardar","Nichts zu speichern","Rien à enregistrer","Kaydedilecek bir şey yok","Nada para guardar","Niente da salvare","Nie ma nic do zapisania","Niets om op te slaan"],
"Saved to History ✓ Days added: {0}": ["Guardado en el Historial ✓ Días añadidos: {0}","Im Verlauf gespeichert ✓ Tage hinzugefügt: {0}","Enregistré dans l’historique ✓ Jours ajoutés : {0}","Geçmişe kaydedildi ✓ Eklenen gün: {0}","Guardado no Histórico ✓ Dias adicionados: {0}","Salvato nello Storico ✓ Giorni aggiunti: {0}","Zapisano w historii ✓ Dodane dni: {0}","Opgeslagen in Geschiedenis ✓ Dagen toegevoegd: {0}"],
"Choose a date": ["Elige una fecha","Wähle ein Datum","Choisissez une date","Bir tarih seçin","Escolha uma data","Scegli una data","Wybierz datę","Kies een datum"],
})
