import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Card design": r("Diseño de la tarjeta","Kartendesign","Style de la carte","Kart tasarımı","Estilo do cartão","Stile della scheda","Wygląd karty","Kaartontwerp"),
 "Classic": r("Clásico","Klassisch","Classique","Klasik","Clássico","Classico","Klasyczny","Klassiek"),
 "Rings and charts": r("Anillos y gráficos","Ringe und Diagramme","Anneaux et graphiques","Halkalar ve grafikler","Anéis e gráficos","Anelli e grafici","Pierścienie i wykresy","Ringen en grafieken"),
 "Bars and gauge": r("Barras e indicador","Balken und Anzeige","Barres et jauge","Çubuklar ve gösterge","Barras e medidor","Barre e indicatore","Paski i wskaźnik","Balken en meter"),
 "Big numbers": r("Números grandes","Große Zahlen","Grands chiffres","Büyük sayılar","Números grandes","Numeri grandi","Duże liczby","Grote cijfers"),
 "Use this style on all cards": r("Usar este estilo en todas las tarjetas","Diesen Stil für alle Karten","Utiliser ce style partout","Bu stili tüm kartlarda kullan","Usar este estilo em todos os cartões","Usa questo stile su tutte le schede","Użyj tego stylu na wszystkich kartach","Gebruik deze stijl op alle kaarten"),
 "Not enough readings in 30 days for a trend.": r("No hay suficientes lecturas en 30 días para ver la tendencia.","Zu wenige Werte in 30 Tagen für einen Trend.","Pas assez de mesures en 30 jours pour une tendance.","Eğilim için 30 günde yeterli ölçüm yok.","Leituras insuficientes em 30 dias para uma tendência.","Letture insufficienti in 30 giorni per una tendenza.","Za mało pomiarów w 30 dni na trend.","Niet genoeg metingen in 30 dagen voor een trend."),
 "over 30 days": r("en 30 días","in 30 Tagen","sur 30 jours","30 günde","em 30 dias","in 30 giorni","w ciągu 30 dni","in 30 dagen"),
 "Target": r("Objetivo","Ziel","Objectif","Hedef","Meta","Obiettivo","Cel","Doel"),
 "UPDATE": r("ACTUALIZAR","AKTUALISIEREN","METTRE À JOUR","GÜNCELLE","ATUALIZAR","AGGIORNA","AKTUALIZUJ","BIJWERKEN"),
 "you": r("tú","du","vous","siz","você","tu","ty","jij"),
 "target": r("objetivo","Ziel","objectif","hedef","meta","obiettivo","cel","doel"),
 "kcal left today": r("kcal restantes hoy","kcal heute übrig","kcal restantes aujourd'hui","bugün kalan kcal","kcal restantes hoje","kcal rimaste oggi","kcal zostało na dziś","kcal over vandaag"),
 "kcal over today": r("kcal de más hoy","kcal heute darüber","kcal en trop aujourd'hui","bugün fazla kcal","kcal a mais hoje","kcal in più oggi","kcal ponad limit dziś","kcal te veel vandaag"),
 "Calories": r("Calorías","Kalorien","Calories","Kalori","Calorias","Calorie","Kalorie","Calorieën"),
 "Protein": r("Proteína","Eiweiß","Protéines","Protein","Proteína","Proteine","Białko","Eiwit"),
 "Carbs": r("Carbohidratos","Kohlenhydrate","Glucides","Karbonhidrat","Hidratos","Carboidrati","Węglowodany","Koolhydraten"),
 "Fat": r("Grasa","Fett","Lipides","Yağ","Gordura","Grassi","Tłuszcz","Vet"),
})
