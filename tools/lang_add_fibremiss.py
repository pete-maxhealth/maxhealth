import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
apply({
 "Foods today with no figure for it: {0}. The real total may be higher.": ["Alimentos de hoy sin dato: {0}. El total real puede ser mayor.","Lebensmittel heute ohne Angabe dazu: {0}. Die echte Summe kann höher sein.","Aliments du jour sans valeur pour cela : {0}. Le total réel peut être plus élevé.","Bugün bunun için değeri olmayan yiyecek: {0}. Gerçek toplam daha yüksek olabilir.","Alimentos de hoje sem esse valor: {0}. O total real pode ser maior.","Alimenti di oggi senza questo dato: {0}. Il totale reale può essere più alto.","Dzisiejsze produkty bez tej wartości: {0}. Prawdziwa suma może być wyższa.","Voedingsmiddelen van vandaag zonder dit getal: {0}. Het echte totaal kan hoger zijn."],
 "Fibre": ["Fibra","Ballaststoffe","Fibres","Lif","Fibra","Fibre","Błonnik","Vezels"],
 "Sugar": ["Azúcar","Zucker","Sucres","Şeker","Açúcar","Zuccheri","Cukier","Suiker"],
 "Salt": ["Sal","Salz","Sel","Tuz","Sal","Sale","Sól","Zout"],
})
