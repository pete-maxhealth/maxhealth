#!/usr/bin/env python3
"""22 Nov 2026 (v3.10.1469): the Monthly Summary line no longer says GBM for other conditions, and the AI-use help line for Research Digest / Trial Watch / Monthly Summary changed wording in v3.10.1458 and lost its translation. Columns: es, de, fr, tr, pt, it, pl, nl. Machine-assisted."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'Research Digest / Trial Watch / Monthly Summary': (
  'Resumen de investigación / Seguimiento de ensayos / Resumen mensual',
  'Forschungsüberblick / Studienbeobachtung / Monatsübersicht',
  'Veille recherche / Suivi des essais / Résumé mensuel',
  'Araştırma Özeti / Deney Takibi / Aylık Özet',
  'Resumo de investigação / Acompanhamento de ensaios / Resumo mensal',
  'Sintesi della ricerca / Monitoraggio degli studi / Riepilogo mensile',
  'Przegląd badań / Śledzenie badań klinicznych / Podsumowanie miesięczne',
  'Onderzoeksoverzicht / Trialmonitor / Maandoverzicht'),
 '— for GBM or any condition you track; narrative generation only, explicitly categorised Proven / Early Stage / Speculative rather than presented as one undifferentiated answer.': (
  '— para GBM o cualquier afección que sigas; solo generación de narrativa, categorizada explícitamente como Probado / Fase temprana / Especulativo en lugar de presentarse como una respuesta indiferenciada.',
  '— für GBM oder jede Erkrankung, die du erfasst; nur Textgenerierung, ausdrücklich eingeteilt in Belegt / Frühes Stadium / Spekulativ, statt als eine undifferenzierte Antwort dargestellt.',
  '— pour le GBM ou toute affection que tu suis ; génération de texte uniquement, explicitement classée Prouvé / Stade précoce / Spéculatif plutôt que présentée comme une réponse indifférenciée.',
  '— GBM veya takip ettiğin herhangi bir durum için; yalnızca anlatı üretimi; tek bir ayrımsız yanıt olarak sunulmak yerine açıkça Kanıtlanmış / Erken aşama / Spekülatif olarak sınıflandırılır.',
  '— para GBM ou qualquer condição que acompanhes; apenas geração de narrativa, explicitamente categorizada como Comprovado / Fase inicial / Especulativo em vez de apresentada como uma resposta indiferenciada.',
  '— per il GBM o qualsiasi condizione che segui; solo generazione di testo, esplicitamente categorizzata come Provato / Fase iniziale / Speculativo invece di essere presentata come un’unica risposta indifferenziata.',
  '— dla GBM lub dowolnego schorzenia, które śledzisz; tylko generowanie narracji, wyraźnie podzielone na Potwierdzone / Wczesny etap / Spekulacyjne, zamiast przedstawiane jako jedna niezróżnicowana odpowiedź.',
  '— voor GBM of elke aandoening die je bijhoudt; alleen tekstgeneratie, uitdrukkelijk ingedeeld als Bewezen / Vroeg stadium / Speculatief in plaats van gepresenteerd als één ongedifferentieerd antwoord.'),
 'A structured monthly review of your protocol.': (
  'Una revisión mensual estructurada de tu protocolo.',
  'Eine strukturierte monatliche Auswertung deines Protokolls.',
  'Un bilan mensuel structuré de votre protocole.',
  'Protokolünüzün yapılandırılmış aylık değerlendirmesi.',
  'Uma revisão mensal estruturada do seu protocolo.',
  'Una revisione mensile strutturata del tuo protocollo.',
  'Uporządkowany miesięczny przegląd Twojego protokołu.',
  'Een gestructureerde maandelijkse evaluatie van je protocol.'),
}
apply(T)
