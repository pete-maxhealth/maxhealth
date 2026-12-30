import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
def r(*a): return list(a)
apply({
 "Hello there.": r("¡Hola!","Hallo!","Bonjour !","Merhaba!","Olá!","Ciao!","Cześć!","Hallo!"),
 "What can I do for you?": r("¿Qué puedo hacer por ti?","Was kann ich für dich tun?","Que puis-je faire pour vous ?","Sizin için ne yapabilirim?","Em que posso ajudar?","Cosa posso fare per te?","Co mogę dla Ciebie zrobić?","Wat kan ik voor je doen?"),
})
