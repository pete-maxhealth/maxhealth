#!/usr/bin/env python3
"""15 Dec 2026 (v3.10.1794): saved reports row in Make a report. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
 'Your saved reports': ['Tus informes guardados', 'Deine gespeicherten Berichte', 'Vos rapports enregistrés', 'Kayıtlı raporlarınız', 'Os seus relatórios guardados', 'I tuoi report salvati', 'Twoje zapisane raporty', 'Je opgeslagen rapporten'],
 'Report': ['Informe', 'Bericht', 'Rapport', 'Rapor', 'Relatório', 'Report', 'Raport', 'Rapport'],
 'Last sent {0}': ['Último envío {0}', 'Zuletzt gesendet {0}', 'Dernier envoi {0}', 'Son gönderim {0}', 'Último envio {0}', 'Ultimo invio {0}', 'Ostatnio wysłano {0}', 'Laatst verzonden {0}'],
 'Never sent': ['Nunca enviado', 'Nie gesendet', 'Jamais envoyé', 'Hiç gönderilmedi', 'Nunca enviado', 'Mai inviato', 'Nigdy nie wysłano', 'Nooit verzonden'],
 'Generate now': ['Generar ahora', 'Jetzt erstellen', 'Générer maintenant', 'Şimdi oluştur', 'Gerar agora', 'Genera ora', 'Utwórz teraz', 'Nu maken'],
 'Make a new saved report': ['Crear un informe guardado nuevo', 'Neuen gespeicherten Bericht erstellen', 'Créer un nouveau rapport enregistré', 'Yeni kayıtlı rapor oluştur', 'Criar um novo relatório guardado', 'Crea un nuovo report salvato', 'Utwórz nowy zapisany raport', 'Nieuw opgeslagen rapport maken'],
})
