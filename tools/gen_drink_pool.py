#!/usr/bin/env python3
"""Builds the starter DRINKS pool (v3.10.1629) and injects `const MH_DRINK_POOL = {...};` into maxhealth.html after MH_FOOD_POOL.
Every figure is derived the same way, so nothing is a free guess:
  alcohol g = ml x ABV% /100 x 0.789 ; kcal = alcohol g x 7 + 4 x (carbs g + protein g)   (per portion, rounded)
ABV is the typical UK label strength for the brand. Carbs/protein are typical for the TYPE (stated per 100ml below), not a brand's label.
Cocktails are exactly the recipe in their name. Items are marked source:'starter' so one tap removes them. Run: python3 tools/gen_drink_pool.py"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# type -> (carbs g/100ml, protein g/100ml[, fat g/100ml])
T = {'spirit': (0, 0), 'lager': (2.3, 0.4), 'stout': (1.8, 0.4), 'afl': (5.0, 0.3), 'dry white': (1.5, 0.1), 'red': (1.2, 0.1), 'rose': (2.5, 0.1), 'fizz': (1.8, 0.1),
     'cola': (10.6, 0), 'pepsi': (10.9, 0), 'zero': (0, 0), 'fanta': (4.6, 0), 'redbull': (11, 0), 'oj': (8.5, 0.7), 'apple': (11, 0.1), 'tonic': (8.5, 0), 'slim': (0, 0), 'soda': (0, 0), 'tomato': (3.5, 0.8), 'tea': (0, 0), 'milk': (4.7, 3.5, 1.8)}   # milk: semi-skimmed, carbs, protein, fat per 100ml
# name, ml, abv, type          (portion = ml)
D = [
 # spirits, one UK single (25ml)
 ('Gin, London dry (single)',25,40,'spirit'),("Gordon's London Dry Gin",25,37.5,'spirit'),('Bombay Sapphire Gin',25,40,'spirit'),("Hendrick's Gin",25,41.4,'spirit'),('Tanqueray London Dry Gin',25,43.1,'spirit'),
 ('Vodka (single)',25,40,'spirit'),('Smirnoff Red Label Vodka',25,37.5,'spirit'),('Absolut Vodka',25,40,'spirit'),('Grey Goose Vodka',25,40,'spirit'),
 ('Whisky (single)',25,40,'spirit'),("Jack Daniel's Tennessee Whiskey",25,40,'spirit'),('Jameson Irish Whiskey',25,40,'spirit'),('Johnnie Walker Red Label',25,40,'spirit'),('The Famous Grouse',25,40,'spirit'),("Jim Beam White Label",25,40,'spirit'),('Glenfiddich 12 Year Old',25,40,'spirit'),
 ('Rum, white (single)',25,37.5,'spirit'),('Bacardi Carta Blanca',25,37.5,'spirit'),('Havana Club 3 Year Old',25,37.5,'spirit'),
 ('Brandy (single)',25,40,'spirit'),('Tequila (single)',25,40,'spirit'),('Patrón Silver Tequila',25,40,'spirit'),
 # lager and beer: draught pint 568ml, bottle 330ml
 ('Lager, 4% (pint)',568,4,'lager'),('Lager, 5% (330ml bottle)',330,5,'lager'),
 ('Carling (pint)',568,4,'lager'),("Foster's (pint)",568,4,'lager'),('Stella Artois (pint)',568,4.6,'lager'),('Carlsberg (pint)',568,3.8,'lager'),('Heineken (pint)',568,4,'lager'),('Coors Light (pint)',568,4,'lager'),('Kronenbourg 1664 (pint)',568,5,'lager'),('Madri (pint)',568,4.6,'lager'),
 ('Budweiser (330ml bottle)',330,4.5,'lager'),('Corona Extra (330ml bottle)',330,4.5,'lager'),('Peroni Nastro Azzurro (330ml bottle)',330,5,'lager'),('San Miguel (330ml bottle)',330,5,'lager'),
 ('Guinness Draught (pint)',568,4.1,'stout'),
 ('Alcohol-free lager (330ml)',330,0,'afl'),('Alcohol-free lager (pint)',568,0,'afl'),
 # wine: 175ml glass; fizz 125ml flute
 ('White wine, dry 12% (175ml)',175,12,'dry white'),('Red wine 13.5% (175ml)',175,13.5,'red'),('Rosé wine 11.5% (175ml)',175,11.5,'rose'),('Prosecco 11% (125ml)',125,11,'fizz'),('Champagne 12% (125ml)',125,12,'fizz'),
 ('Oyster Bay Sauvignon Blanc (175ml)',175,12.5,'dry white'),('Casillero del Diablo Cabernet Sauvignon (175ml)',175,13.5,'red'),('Jacob\'s Creek Shiraz Cabernet (175ml)',175,13.5,'red'),('Yellow Tail Shiraz (175ml)',175,13.5,'red'),('Freixenet Cava (125ml)',125,11.5,'fizz'),
 # soft drinks
 ('Coca-Cola (330ml can)',330,0,'cola'),('Diet Coke (330ml can)',330,0,'zero'),('Coca-Cola Zero Sugar (330ml can)',330,0,'zero'),('Pepsi (330ml can)',330,0,'pepsi'),('Pepsi Max (330ml can)',330,0,'zero'),
 ('Fanta Orange (330ml can)',330,0,'fanta'),('Red Bull (250ml can)',250,0,'redbull'),('Red Bull Sugarfree (250ml can)',250,0,'zero'),
 ('Orange juice (250ml glass)',250,0,'oj'),('Apple juice (250ml glass)',250,0,'apple'),('Tonic water (150ml)',150,0,'tonic'),('Slimline tonic water (150ml)',150,0,'slim'),('Soda water (150ml)',150,0,'soda'),('Sparkling or still water (250ml)',250,0,'soda'),
]
# cocktails: name, [(ml, abv, type)], extra carbs g (stated in the name)
C = [
 ('Gin and tonic (25ml gin, 150ml tonic)',[(25,40,'spirit'),(150,0,'tonic')],0),
 ('Gin and slimline tonic (25ml gin, 150ml slimline tonic)',[(25,40,'spirit'),(150,0,'slim')],0),
 ('Vodka and soda (25ml vodka, 150ml soda)',[(25,40,'spirit'),(150,0,'soda')],0),
 ('Vodka and orange juice (25ml vodka, 150ml juice)',[(25,40,'spirit'),(150,0,'oj')],0),
 ('Rum and Coke (25ml rum, 150ml Coca-Cola)',[(25,37.5,'spirit'),(150,0,'cola')],0),
 ('Rum and Diet Coke (25ml rum, 150ml Diet Coke)',[(25,37.5,'spirit'),(150,0,'zero')],0),
 ("Jack and Coke (25ml whiskey, 150ml Coca-Cola)",[(25,40,'spirit'),(150,0,'cola')],0),
 ('Bloody Mary (50ml vodka, 150ml tomato juice)',[(50,40,'spirit'),(150,0,'tomato')],0),
 ('Old Fashioned (50ml bourbon, 1 sugar cube 4 g)',[(50,40,'spirit')],4),
 ('Mojito (50ml rum, 25ml lime juice, 2 tsp sugar 8 g, 100ml soda)',[(50,37.5,'spirit'),(25,0,'soda'),(100,0,'soda')],8.4),
 ('White wine spritzer (125ml dry white wine 12%, 125ml soda)',[(125,12,'dry white'),(125,0,'soda')],0),
]
CAT = {'spirit': 'shorts', 'lager': 'beer', 'stout': 'beer', 'afl': '0% alcohol', 'dry white': 'wine', 'red': 'wine', 'rose': 'wine', 'fizz': 'wine'}
def item(name, parts, extra=0, cat=None):
    ml = sum(p[0] for p in parts); alc = sum(p[0]*p[1]/100*0.789 for p in parts)
    c = sum(p[0]/100*T[p[2]][0] for p in parts) + extra; pr = sum(p[0]/100*T[p[2]][1] for p in parts)
    fat = sum(p[0]/100*(T[p[2]][2] if len(T[p[2]]) > 2 else 0) for p in parts)
    k = alc*7 + 4*(c+pr) + 9*fat; abv = round(sum(p[0]*p[1]/100 for p in parts)/ml*100, 1)
    return {'n': name, 'ml': ml, 'abv': abv, 'k': int(round(k)), 'p': round(pr, 1), 'c': round(c, 1), 'f': round(fat, 1), 'w': 1 if alc == 0 else 0, 'cat': cat or CAT.get(parts[0][2], 'soft')}
H = [  # hot drinks, each exactly its recipe
 ('Tea, black (250ml)',[(250,0,'tea')],0),
 ('Tea, herbal or green (250ml)',[(250,0,'tea')],0),
 ('Tea with semi-skimmed milk (225ml tea, 25ml milk)',[(225,0,'tea'),(25,0,'milk')],0),
 ('Coffee, black (250ml)',[(250,0,'tea')],0),
 ('Coffee with semi-skimmed milk (225ml coffee, 25ml milk)',[(225,0,'tea'),(25,0,'milk')],0),
 ('Latte or flat white (30ml espresso, 200ml semi-skimmed milk)',[(30,0,'tea'),(200,0,'milk')],0),
]
drinks = [item(n, [(ml, abv, t)]) for n, ml, abv, t in D] + [item(n, p, e, 'hot') for n, p, e in H] + [item(n, p, e, 'cocktails') for n, p, e in C]
pool = {'v': 1, 'note': 'Typical figures per portion, worked out from the label strength (% ABV) and typical carbohydrate for the type of drink (alcohol 7 kcal per g, carbohydrate and protein 4 kcal per g). Brand strengths are typical UK label values. Check against your own labels.', 'drinks': drinks}
p = os.path.join(ROOT, 'maxhealth.html'); s = open(p, encoding='utf-8').read()
line = 'const MH_DRINK_POOL = ' + json.dumps(pool, ensure_ascii=False, separators=(',', ':')) + ';\n'
if 'const MH_DRINK_POOL = ' in s: s = re.sub(r'const MH_DRINK_POOL = .*?;\n', lambda m: line, s, count=1, flags=re.S)
else:
    i = s.index('const MH_FOOD_POOL = '); j = s.index(';\n', i) + 2; s = s[:j] + '// Starter drinks (v3.10.1629): see tools/gen_drink_pool.py; same figures method for every drink, brand strengths typical UK label values.\n' + line + s[j:]
open(p, 'w', encoding='utf-8').write(s)
print(len(drinks), 'drinks'); [print(d) for d in drinks if d['n'].startswith(('Guinness','Gin and','Mojito','Stella','Coca-Cola (','Red wine','Prosecco','Alcohol-free','Gordon'))]
