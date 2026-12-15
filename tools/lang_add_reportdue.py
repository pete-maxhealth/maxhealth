#!/usr/bin/env python3
"""15 Dec 2026 (v3.10.1792): report-due notification. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Your {0} report for {1} is ready to send.': ['Tu informe {0} para {1} está listo para enviar.', 'Dein {0}er Bericht für {1} ist versandbereit.', 'Votre rapport {0} pour {1} est prêt à envoyer.', '{1} için {0} raporunuz gönderilmeye hazır.', 'O seu relatório {0} para {1} está pronto para enviar.', 'Il tuo report {0} per {1} è pronto da inviare.', 'Twój raport {0} dla {1} jest gotowy do wysłania.', 'Je {0} rapport voor {1} staat klaar om te verzenden.'],
 'weekly': ['semanal', 'wöchentlich', 'hebdomadaire', 'haftalık', 'semanal', 'settimanale', 'tygodniowy', 'wekelijks'],
 'fortnightly': ['quincenal', 'zweiwöchentlich', 'bimensuel', 'iki haftalık', 'quinzenal', 'quindicinale', 'dwutygodniowy', 'tweewekelijks'],
 'monthly': ['mensual', 'monatlich', 'mensuel', 'aylık', 'mensal', 'mensile', 'miesięczny', 'maandelijks'],
 'your report': ['tu informe', 'dein Bericht', 'votre rapport', 'raporunuz', 'o seu relatório', 'il tuo report', 'twój raport', 'je rapport'],
 'A report is due to send (the days you set in Report Profiles, at this time)': ['Hay un informe por enviar (los días que fijes en Perfiles de informe, a esta hora)', 'Ein Bericht ist zu versenden (an den Tagen aus den Berichtsprofilen, zu dieser Uhrzeit)', 'Un rapport est à envoyer (les jours définis dans Profils de rapport, à cette heure)', 'Gönderilecek bir rapor var (Rapor Profilleri\'nde belirlediğiniz günlerde, bu saatte)', 'Há um relatório para enviar (nos dias definidos em Perfis de relatório, a esta hora)', 'C\'è un report da inviare (nei giorni impostati in Profili report, a quest\'ora)', 'Jest raport do wysłania (w dni ustawione w Profilach raportów, o tej godzinie)', 'Er is een rapport te verzenden (op de dagen uit Rapportprofielen, op dit tijdstip)'],
}
apply(T)
