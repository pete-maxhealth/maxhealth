#!/usr/bin/env python3
"""Spoken labels for icon-only controls (v3.10.1584). Only adds absent keys. Order: es, de, fr, tr, pt, it, pl, nl."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Close': ['Cerrar','Schließen','Fermer','Kapat','Fechar','Chiudi','Zamknij','Sluiten'],
 'Remove': ['Quitar','Entfernen','Retirer','Kaldır','Remover','Rimuovi','Usuń','Verwijderen'],
 'Decrease': ['Disminuir','Verringern','Diminuer','Azalt','Diminuir','Diminuisci','Zmniejsz','Verlagen'],
 'Increase': ['Aumentar','Erhöhen','Augmenter','Artır','Aumentar','Aumenta','Zwiększ','Verhogen'],
 'Add': ['Añadir','Hinzufügen','Ajouter','Ekle','Adicionar','Aggiungi','Dodaj','Toevoegen'],
 'Search': ['Buscar','Suchen','Rechercher','Ara','Pesquisar','Cerca','Szukaj','Zoeken'],
 'Back': ['Atrás','Zurück','Retour','Geri','Voltar','Indietro','Wstecz','Terug'],
 'Back to top': ['Volver arriba','Nach oben','Retour en haut','Başa dön','Voltar ao topo','Torna su','Do góry','Naar boven'],
 'Down to the end': ['Ir al final','Nach unten','Aller en bas','Sona git','Ir para o fim','Vai in fondo','Na dół','Naar beneden'],
 'Move up': ['Subir','Nach oben verschieben','Monter','Yukarı taşı','Mover para cima','Sposta su','Przesuń w górę','Omhoog'],
 'Move down': ['Bajar','Nach unten verschieben','Descendre','Aşağı taşı','Mover para baixo','Sposta giù','Przesuń w dół','Omlaag'],
 'Show or hide': ['Mostrar u ocultar','Ein- oder ausblenden','Afficher ou masquer','Göster veya gizle','Mostrar ou ocultar','Mostra o nascondi','Pokaż lub ukryj','Tonen of verbergen'],
 'Settings': ['Ajustes','Einstellungen','Réglages','Ayarlar','Definições','Impostazioni','Ustawienia','Instellingen'],
 'Favourite': ['Favorito','Favorit','Favori','Favori','Favorito','Preferito','Ulubione','Favoriet'],
 'Hide': ['Ocultar','Ausblenden','Masquer','Gizle','Ocultar','Nascondi','Ukryj','Verbergen'],
 'Help': ['Ayuda','Hilfe','Aide','Yardım','Ajuda','Aiuto','Pomoc','Help'],
 'Copy': ['Copiar','Kopieren','Copier','Kopyala','Copiar','Copia','Kopiuj','Kopiëren'],
 'Edit': ['Editar','Bearbeiten','Modifier','Düzenle','Editar','Modifica','Edytuj','Bewerken'],
 'Previous day': ['Día anterior','Vorheriger Tag','Jour précédent','Önceki gün','Dia anterior','Giorno precedente','Poprzedni dzień','Vorige dag'],
 'Next day': ['Día siguiente','Nächster Tag','Jour suivant','Sonraki gün','Dia seguinte','Giorno successivo','Następny dzień','Volgende dag'],
 'Score': ['Puntuación','Bewertung','Note','Puan','Pontuação','Punteggio','Ocena','Score'],
 'Delete': ['Eliminar','Löschen','Supprimer','Sil','Eliminar','Elimina','Usuń','Verwijderen'],
}
if __name__ == '__main__': apply(T)
