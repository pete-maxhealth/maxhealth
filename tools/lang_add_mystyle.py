import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "My style": r("Mi estilo","Mein Stil","Mon style","Benim stilim","O meu estilo","Il mio stile","Mój styl","Mijn stijl"),
 "Happy with how it looks? Keep it as your own style and come back to it in one tap.": r("¿Te gusta cómo se ve? Guárdalo como tu estilo y vuelve a él con un toque.","Gefällt dir das Aussehen? Speichere es als deinen Stil und kehre mit einem Tipp zurück.","Ce rendu vous plaît ? Gardez-le comme votre style et revenez-y d'un geste.","Görünümü beğendiniz mi? Kendi stiliniz olarak kaydedin, tek dokunuşla geri dönün.","Gosta do aspeto? Guarde-o como o seu estilo e volte a ele com um toque.","Ti piace l'aspetto? Salvalo come il tuo stile e torna a esso con un tocco.","Podoba Ci się ten wygląd? Zapisz go jako swój styl i wróć do niego jednym dotknięciem.","Bevalt het uiterlijk? Bewaar het als je eigen stijl en ga er met één tik naar terug."),
 "Save as my style": r("Guardar como mi estilo","Als meinen Stil speichern","Enregistrer comme mon style","Stilim olarak kaydet","Guardar como o meu estilo","Salva come mio stile","Zapisz jako mój styl","Bewaar als mijn stijl"),
 "This is your own style.": r("Este es tu estilo.","Das ist dein eigener Stil.","C'est votre style.","Bu sizin stiliniz.","Este é o seu estilo.","Questo è il tuo stile.","To jest Twój styl.","Dit is je eigen stijl."),
 "You are trying a different look.": r("Estás probando otro aspecto.","Du probierst ein anderes Aussehen aus.","Vous essayez un autre rendu.","Farklı bir görünüm deniyorsunuz.","Está a experimentar outro aspeto.","Stai provando un altro aspetto.","Sprawdzasz inny wygląd.","Je probeert een ander uiterlijk."),
 "Back to my style": r("Volver a mi estilo","Zurück zu meinem Stil","Revenir à mon style","Stilime dön","Voltar ao meu estilo","Torna al mio stile","Wróć do mojego stylu","Terug naar mijn stijl"),
 "Make this my style": r("Hacer de este mi estilo","Als meinen Stil übernehmen","En faire mon style","Bunu stilim yap","Fazer deste o meu estilo","Rendi questo il mio stile","Ustaw jako mój styl","Maak dit mijn stijl"),
 "Keep this as your own style?": r("¿Guardar esto como tu estilo?","Als deinen Stil behalten?","Garder comme votre style ?","Bunu kendi stiliniz olarak saklayın mı?","Guardar isto como o seu estilo?","Tenere questo come tuo stile?","Zachować to jako swój styl?","Dit als je eigen stijl bewaren?"),
 "Not now": r("Ahora no","Jetzt nicht","Pas maintenant","Şimdi değil","Agora não","Non ora","Nie teraz","Niet nu"),
 "Saved as your own style.": r("Guardado como tu estilo.","Als dein Stil gespeichert.","Enregistré comme votre style.","Stiliniz olarak kaydedildi.","Guardado como o seu estilo.","Salvato come tuo stile.","Zapisano jako Twój styl.","Bewaard als je eigen stijl."),
})
