import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Work it out": r("Calcularlo","Berechnen lassen","Le calculer","Hesapla","Calcular","Calcolalo","Oblicz","Uitrekenen"),
 "From a photo": r("Desde una foto","Aus einem Foto","D’une photo","Fotoğraftan","De uma foto","Da una foto","Ze zdjęcia","Van een foto"),
})
