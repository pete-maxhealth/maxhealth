import lang_lib
L=lambda *a: list(a)
lang_lib.apply({
 'Select all': L('Seleccionar todo','Alle auswählen','Tout sélectionner','Tümünü seç','Selecionar tudo','Seleziona tutto','Zaznacz wszystko','Alles selecteren'),
 'Deselect all': L('Quitar selección','Auswahl aufheben','Tout désélectionner','Seçimi kaldır','Desmarcar tudo','Deseleziona tutto','Odznacz wszystko','Niets selecteren'),
 '☑ Select': L('☑ Seleccionar','☑ Auswählen','☑ Sélectionner','☑ Seç','☑ Selecionar','☑ Seleziona','☑ Zaznacz','☑ Selecteren'),
 'selected': L('seleccionados','ausgewählt','sélectionnés','seçili','selecionados','selezionati','zaznaczonych','geselecteerd'),
 'Move to': L('Mover a','Verschieben nach','Déplacer vers','Taşı','Mover para','Sposta in','Przenieś do','Verplaatsen naar'),
 '🗑 Binned': L('🗑 Tirado','🗑 Weggeworfen','🗑 Jeté','🗑 Atıldı','🗑 Deitado fora','🗑 Buttato','🗑 Wyrzucone','🗑 Weggegooid'),
 '👪 Others ate': L('👪 Lo comieron otros','👪 Andere haben es gegessen','👪 Mangé par d’autres','👪 Başkaları yedi','👪 Outros comeram','👪 Mangiato da altri','👪 Zjedli inni','👪 Anderen aten het'),
 'Past use-by': L('Caducado','Verbrauchsdatum abgelaufen','Date dépassée','Tarihi geçmiş','Fora do prazo','Scaduto','Po terminie','Over de datum'),
 'Use soon': L('Gastar pronto','Bald verbrauchen','À utiliser vite','Yakında tüket','Usar em breve','Da usare presto','Zużyj wkrótce','Snel gebruiken'),
 'Tick the items to move first': L('Marca primero lo que quieres mover','Erst die Artikel ankreuzen','Cochez d’abord les articles','Önce taşınacakları işaretleyin','Marque primeiro os artigos','Seleziona prima gli articoli','Najpierw zaznacz pozycje','Vink eerst de artikelen aan'),
 'Tick the foods first': L('Marca primero los alimentos','Erst die Lebensmittel ankreuzen','Cochez d’abord les aliments','Önce yiyecekleri işaretleyin','Marque primeiro os alimentos','Seleziona prima gli alimenti','Najpierw zaznacz produkty','Vink eerst de producten aan'),
 'Keep as it is': L('Dejar como está','So lassen','Garder tel quel','Olduğu gibi kalsın','Manter como está','Lascia com’è','Zostaw bez zmian','Zo laten'),
 'Swap for': L('Cambiar por productos de','Tauschen gegen','Remplacer par','Şununla değiştir:','Trocar por','Sostituisci con','Zamień na','Wissel voor'),
 'Bought at': L('Comprado en','Gekauft bei','Acheté chez','Alındığı yer','Comprado em','Comprato da','Kupione w','Gekocht bij'),
 'Looking in the public library…': L('Buscando en la biblioteca pública…','Suche in der öffentlichen Bibliothek…','Recherche dans la bibliothèque publique…','Genel kütüphanede aranıyor…','A procurar na biblioteca pública…','Ricerca nella libreria pubblica…','Szukam w bibliotece publicznej…','Zoeken in de openbare bibliotheek…'),
 'The public library did not answer. Try Search again shortly.': L('La biblioteca pública no respondió. Vuelve a buscar en un momento.','Die öffentliche Bibliothek hat nicht geantwortet. Gleich erneut suchen.','La bibliothèque publique n’a pas répondu. Réessayez bientôt.','Genel kütüphane yanıt vermedi. Birazdan tekrar arayın.','A biblioteca pública não respondeu. Procure novamente daqui a pouco.','La libreria pubblica non ha risposto. Riprova tra poco.','Biblioteka publiczna nie odpowiedziała. Spróbuj za chwilę.','De openbare bibliotheek antwoordde niet. Zoek zo opnieuw.'),
 'found: choose above': L('encontrados: elige arriba','gefunden: oben auswählen','trouvés : choisissez ci-dessus','bulundu: yukarıdan seçin','encontrados: escolha acima','trovati: scegli sopra','znaleziono: wybierz powyżej','gevonden: kies hierboven'),
 'Find': L('Buscar','Suchen','Chercher','Bul','Procurar','Trova','Znajdź','Zoek'),
 'Type a word to search for': L('Escribe una palabra para buscar','Ein Suchwort eingeben','Saisissez un mot à chercher','Aranacak bir kelime yazın','Escreva uma palavra para procurar','Scrivi una parola da cercare','Wpisz słowo do wyszukania','Typ een zoekwoord'),
})
