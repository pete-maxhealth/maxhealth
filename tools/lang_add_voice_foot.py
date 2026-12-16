#!/usr/bin/env python3
"""v3.10.1839: help lines for the two voice sheets. Order: es, de, fr, tr, pt, it, pl, nl. Machine-written."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {
 'The things you can say. Say them in Max or anywhere you see the microphone.': ['Lo que puedes decir. Dilo en Max o donde veas el micrófono.', 'Was du sagen kannst. Sag es in Max oder überall, wo du das Mikrofon siehst.', 'Ce que vous pouvez dire. Dites-le dans Max ou partout où vous voyez le micro.', 'Söyleyebileceklerin. Max’te veya mikrofonu gördüğün her yerde söyle.', 'O que pode dizer. Diga no Max ou onde vir o microfone.', 'Cosa puoi dire. Dillo in Max o ovunque vedi il microfono.', 'Co możesz powiedzieć. Powiedz to w Max lub wszędzie tam, gdzie widzisz mikrofon.', 'Wat je kunt zeggen. Zeg het in Max of overal waar je de microfoon ziet.'],
 'Say each food with its amount. Nothing outside your library is added.': ['Di cada alimento con su cantidad. No se añade nada fuera de tu biblioteca.', 'Sag jedes Lebensmittel mit Menge. Nichts außerhalb deiner Bibliothek wird hinzugefügt.', 'Dites chaque aliment avec sa quantité. Rien en dehors de votre bibliothèque n’est ajouté.', 'Her yiyeceği miktarıyla söyle. Kitaplığın dışındaki hiçbir şey eklenmez.', 'Diga cada alimento com a quantidade. Nada fora da sua biblioteca é adicionado.', 'Di’ ogni alimento con la quantità. Nulla fuori dalla tua libreria viene aggiunto.', 'Powiedz każdy produkt z ilością. Nic spoza twojej biblioteki nie zostanie dodane.', 'Zeg elk voedingsmiddel met de hoeveelheid. Niets buiten je bibliotheek wordt toegevoegd.'],
}
if __name__ == '__main__': apply(T)
