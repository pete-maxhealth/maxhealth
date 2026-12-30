import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Find it online": r("Búscalo en línea","Online finden","Trouver en ligne","Çevrimiçi bul","Procurar online","Cercalo online","Znajdź w sieci","Online zoeken"),
 "Scan the pack": r("Escanea el envase","Packung scannen","Scanner le paquet","Paketi tara","Ler a embalagem","Scansiona la confezione","Zeskanuj opakowanie","Scan het pak"),
 "Type it in": r("Escríbelo","Eintippen","Saisir","Yazın","Escrever","Scrivilo","Wpisz","Typ het in"),
 "Say it": r("Dilo","Einsprechen","Dictez-le","Söyleyin","Dizer","Dillo","Powiedz","Spreek het in"),
})
