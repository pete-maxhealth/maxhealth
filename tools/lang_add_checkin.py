#!/usr/bin/env python3
"""15 Dec 2026 (v3.10.1796): treatment and symptom check-in reminder + 'On now' line. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
apply({
 'Time to log your treatments and symptoms.': ['Es hora de registrar tus tratamientos y síntomas.', 'Zeit, deine Behandlungen und Symptome einzutragen.', 'C\'est le moment d\'enregistrer vos traitements et symptômes.', 'Tedavilerinizi ve belirtilerinizi kaydetme zamanı.', 'Hora de registar os seus tratamentos e sintomas.', 'È ora di registrare terapie e sintomi.', 'Czas zapisać zabiegi i objawy.', 'Tijd om je behandelingen en klachten vast te leggen.'],
 'Time to log your treatment.': ['Es hora de registrar tu tratamiento.', 'Zeit, deine Behandlung einzutragen.', 'C\'est le moment d\'enregistrer votre traitement.', 'Tedavinizi kaydetme zamanı.', 'Hora de registar o seu tratamento.', 'È ora di registrare la terapia.', 'Czas zapisać zabieg.', 'Tijd om je behandeling vast te leggen.'],
 'Time to log your symptoms.': ['Es hora de registrar tus síntomas.', 'Zeit, deine Symptome einzutragen.', 'C\'est le moment d\'enregistrer vos symptômes.', 'Belirtilerinizi kaydetme zamanı.', 'Hora de registar os seus sintomas.', 'È ora di registrare i sintomi.', 'Czas zapisać objawy.', 'Tijd om je klachten vast te leggen.'],
 'Log your treatments and symptoms (only if you have some set up and none are logged yet today)': ['Registrar tus tratamientos y síntomas (solo si tienes alguno configurado y hoy aún no has registrado ninguno)', 'Behandlungen und Symptome eintragen (nur wenn eingerichtet und heute noch nichts eingetragen)', 'Enregistrer vos traitements et symptômes (seulement si configurés et rien d\'enregistré aujourd\'hui)', 'Tedavilerinizi ve belirtilerinizi kaydedin (yalnızca tanımlıysa ve bugün hiçbiri kaydedilmediyse)', 'Registar os seus tratamentos e sintomas (só se tiver algum configurado e hoje ainda nenhum registado)', 'Registra terapie e sintomi (solo se impostati e nessuno ancora registrato oggi)', 'Zapisz zabiegi i objawy (tylko jeśli są ustawione i dziś nic nie zapisano)', 'Behandelingen en klachten vastleggen (alleen als ingesteld en vandaag nog niets vastgelegd)'],
 'On now: {0}.': ['Activadas ahora: {0}.', 'Jetzt aktiv: {0}.', 'Actives : {0}.', 'Şu an açık: {0}.', 'Ativas agora: {0}.', 'Attive ora: {0}.', 'Włączone: {0}.', 'Nu aan: {0}.'],
 'None switched on yet.': ['Aún no hay ninguna activada.', 'Noch nichts aktiviert.', 'Aucune activée pour l\'instant.', 'Henüz hiçbiri açık değil.', 'Ainda nenhuma ativada.', 'Nessuna attiva per ora.', 'Nic jeszcze nie włączono.', 'Nog niets ingeschakeld.'],
 'end of day': ['fin del día', 'Tagesende', 'fin de journée', 'gün sonu', 'fim do dia', 'fine giornata', 'koniec dnia', 'einde van de dag'],
 'carb warning': ['aviso de hidratos', 'Kohlenhydrat-Warnung', 'alerte glucides', 'karbonhidrat uyarısı', 'aviso de hidratos', 'avviso carboidrati', 'ostrzeżenie o węglowodanach', 'koolhydraatwaarschuwing'],
 'weekly summary': ['resumen semanal', 'Wochenübersicht', 'résumé hebdomadaire', 'haftalık özet', 'resumo semanal', 'riepilogo settimanale', 'podsumowanie tygodnia', 'weekoverzicht'],
 'supplements': ['suplementos', 'Nahrungsergänzung', 'compléments', 'takviyeler', 'suplementos', 'integratori', 'suplementy', 'supplementen'],
 'water': ['agua', 'Wasser', 'eau', 'su', 'água', 'acqua', 'woda', 'water'],
 "what's left": ['lo que queda', 'was übrig ist', 'ce qui reste', 'kalanlar', 'o que resta', 'cosa resta', 'co zostało', 'wat er over is'],
 'badges': ['insignias', 'Abzeichen', 'badges', 'rozetler', 'distintivos', 'badge', 'odznaki', 'badges'],
 'report due': ['informe pendiente', 'Bericht fällig', 'rapport à envoyer', 'rapor zamanı', 'relatório a enviar', 'report da inviare', 'raport do wysłania', 'rapport te verzenden'],
 'treatments and symptoms': ['tratamientos y síntomas', 'Behandlungen und Symptome', 'traitements et symptômes', 'tedaviler ve belirtiler', 'tratamentos e sintomas', 'terapie e sintomi', 'zabiegi i objawy', 'behandelingen en klachten'],
})
