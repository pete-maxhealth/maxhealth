#!/usr/bin/env python3
"""Adds the Plan my week source/swap/re-fit labels (v3.10.1515) and the Log chat 2nd-photo button (v3.10.1514) to lang/*.json. Only adds absent keys. Column order: es, de, fr, tr, pt, it, pl, nl.
Machine-assisted wording, not native-speaker checked (same as the other packs)."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 '📦 Cupboards only': ['📦 Solo despensa', '📦 Nur Vorrat', '📦 Placards seulement', '📦 Yalnızca dolaplar', '📦 Só despensa', '📦 Solo dispensa', '📦 Tylko spiżarnia', '📦 Alleen voorraad'],
 '📦 + 🛒 Shopping list': ['📦 + 🛒 Lista de la compra', '📦 + 🛒 Einkaufsliste', '📦 + 🛒 Liste de courses', '📦 + 🛒 Alışveriş listesi', '📦 + 🛒 Lista de compras', '📦 + 🛒 Lista della spesa', '📦 + 🛒 Lista zakupów', '📦 + 🛒 Boodschappenlijst'],
 '↔ Swap when out': ['↔ Cambiar si falta', '↔ Tauschen, wenn aus', '↔ Remplacer si épuisé', '↔ Bittiyse değiştir', '↔ Trocar se acabar', '↔ Sostituisci se finito', '↔ Zamień, gdy brak', '↔ Wisselen als op'],
 '↺ Re-fit the days ahead': ['↺ Reajustar los días siguientes', '↺ Kommende Tage anpassen', '↺ Réajuster les jours à venir', '↺ Önümüzdeki günleri uyarla', '↺ Reajustar os próximos dias', '↺ Riadatta i giorni a venire', '↺ Dopasuj nadchodzące dni', '↺ Komende dagen aanpassen'],
 'Re-fit my planned week': ['Reajustar mi semana planificada', 'Meine geplante Woche anpassen', 'Réajuster ma semaine planifiée', 'Planlanan haftamı uyarla', 'Reajustar a minha semana planeada', 'Riadatta la mia settimana pianificata', 'Dopasuj mój zaplanowany tydzień', 'Mijn geplande week aanpassen'],
 'Your targets changed after you planned this week.': ['Tus objetivos cambiaron después de planificar esta semana.', 'Deine Ziele haben sich geändert, nachdem du diese Woche geplant hast.', 'Vos objectifs ont changé après la planification de cette semaine.', 'Bu haftayı planladıktan sonra hedeflerin değişti.', 'Os teus objetivos mudaram depois de planeares esta semana.', 'I tuoi obiettivi sono cambiati dopo aver pianificato questa settimana.', 'Twoje cele zmieniły się po zaplanowaniu tego tygodnia.', 'Je doelen zijn veranderd nadat je deze week plande.'],
 '➕ Add 2nd photo (pack + label)': ['➕ Añadir 2.ª foto (envase + etiqueta)', '➕ 2. Foto hinzufügen (Packung + Etikett)', '➕ Ajouter une 2e photo (paquet + étiquette)', '➕ 2. fotoğraf ekle (paket + etiket)', '➕ Adicionar 2.ª foto (embalagem + rótulo)', '➕ Aggiungi 2ª foto (confezione + etichetta)', '➕ Dodaj 2. zdjęcie (opakowanie + etykieta)', '➕ 2e foto toevoegen (verpakking + etiket)'],
 '📷 Two photos (pack + label)': ['📷 Dos fotos (envase + etiqueta)', '📷 Zwei Fotos (Packung + Etikett)', '📷 Deux photos (paquet + étiquette)', '📷 İki fotoğraf (paket + etiket)', '📷 Duas fotos (embalagem + rótulo)', '📷 Due foto (confezione + etichetta)', '📷 Dwa zdjęcia (opakowanie + etykieta)', '📷 Twee foto’s (verpakking + etiket)'],
}
if __name__ == '__main__': apply(T)
