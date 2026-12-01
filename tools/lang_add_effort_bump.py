#!/usr/bin/env python3
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from lang_lib import apply
T = {'a long distance counts as harder': ['una distancia larga cuenta como más dura','eine lange Strecke zählt als anstrengender','une longue distance compte comme plus dure','uzun mesafe daha zor sayılır','uma distância longa conta como mais difícil','una lunga distanza conta come più impegnativa','długi dystans liczy się jako cięższy','een lange afstand telt als zwaarder']}
if __name__ == '__main__': apply(T)
