import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Better swaps": r("Mejores cambios","Bessere Alternativen","Meilleurs remplacements","Daha iyi alternatifler","Melhores trocas","Scambi migliori","Lepsze zamienniki","Betere wissels"),
 "Fewer carbs": r("Menos carbohidratos","Weniger Kohlenhydrate","Moins de glucides","Daha az karbonhidrat","Menos hidratos","Meno carboidrati","Mniej węglowodanów","Minder koolhydraten"),
 "Less fat": r("Menos grasa","Weniger Fett","Moins de graisses","Daha az yağ","Menos gordura","Meno grassi","Mniej tłuszczu","Minder vet"),
 "Fewer calories": r("Menos calorías","Weniger Kalorien","Moins de calories","Daha az kalori","Menos calorias","Meno calorie","Mniej kalorii","Minder calorieën"),
 "More protein": r("Más proteína","Mehr Eiweiß","Plus de protéines","Daha fazla protein","Mais proteína","Più proteine","Więcej białka","Meer eiwit"),
 "Per serving": r("Por ración","Pro Portion","Par portion","Porsiyon başına","Por porção","Per porzione","Na porcję","Per portie"),
 "Swap": r("Cambiar","Tauschen","Remplacer","Değiştir","Trocar","Sostituisci","Zamień","Wissel"),
 "No better swap found among the like-for-like foods in your library.": r("No hay un cambio mejor entre los alimentos equivalentes de tu biblioteca.","Keine bessere Alternative unter den vergleichbaren Lebensmitteln in deiner Bibliothek.","Aucun meilleur remplacement parmi les aliments équivalents de votre bibliothèque.","Kitaplığınızdaki benzer yiyecekler arasında daha iyi bir alternatif yok.","Não há troca melhor entre os alimentos equivalentes da sua biblioteca.","Nessuno scambio migliore tra gli alimenti simili della tua libreria.","Brak lepszego zamiennika wśród podobnych produktów w Twojej bibliotece.","Geen betere wissel tussen de vergelijkbare producten in je bibliotheek."),
 "Only your own library figures are used, for the same number of grams.": r("Solo se usan las cifras de tu biblioteca, con los mismos gramos.","Es werden nur die Werte aus deiner Bibliothek verwendet, bei gleicher Grammzahl.","Seuls les chiffres de votre bibliothèque sont utilisés, pour le même poids.","Yalnızca kitaplığınızdaki değerler, aynı gramaj için kullanılır.","Só são usados os valores da sua biblioteca, para o mesmo peso.","Si usano solo i valori della tua libreria, a parità di grammi.","Używane są tylko dane z Twojej biblioteki, dla tej samej gramatury.","Alleen je eigen bibliotheekwaarden worden gebruikt, bij hetzelfde aantal gram."),
})
