import sys, os; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
# order: es,de,fr,tr,pt,it,pl,nl
apply({
 "not in your cupboards": ["no está en tu despensa","nicht in deinen Vorräten","pas dans vos placards","dolaplarınızda yok","não está na sua despensa","non in dispensa","nie ma w szafkach","niet in je voorraad"],
 "Swapped in \"{0}\"": ["Cambiado por \"{0}\"","\"{0}\" eingesetzt","\"{0}\" ajouté à la place","\"{0}\" ile değiştirildi","Trocado por \"{0}\"","Sostituito con \"{0}\"","Zamieniono na \"{0}\"","Gewisseld naar \"{0}\""],
})
