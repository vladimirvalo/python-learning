# ZADATAK: ponavljanje, lista rečnika i for (bez novih komandi)
# Probaj bez gledanja u stare vežbe.

# Ovu listu koristiš u oba zadatka, već je napravljena:
voznje = [
    {"mesto": "Futog", "km": 12},
    {"mesto": "Zrenjanin", "km": 51},
    {"mesto": "Sombor", "km": 100},
]


# 1. Ispiši mesta koja su dalja od 50 km.
#    1) Napravi for petlju kroz listu voznje. Promenljiva u petlji je voznja.
#    2) U petlji proveri da li je km te vožnje veći od 50.
#    3) Ako jeste, ispiši mesto te vožnje.
#    treba: Zrenjanin
#    treba: Sombor

# Piši ispod:
for voznja in voznje:
    if  voznja ["km"]>50:
        print(voznja["mesto"])
    

    
    
        



# 2. Saberi sve kilometre, ali u funkciji.
#    1) Napravi funkciju zbir_km sa jednim parametrom: lista (npr. voznje).
#    2) U funkciji napravi promenljivu ukupno i stavi u nju 0.
#    3) Napravi for petlju kroz lista. Promenljiva u petlji je voznja.
#    4) U petlji dodaj km te vožnje na ukupno.
#    5) Posle petlje vrati ukupno.
#    6) Ispod funkcije, skroz levo, ispiši šta funkcija vraća za listu voznje.
#    treba: 163

# Piši ispod:
def zbir_km (voznje):
    ukupno=0
    for voznja in voznje:
        ukupno+=voznja["km"]
    return ukupno
        
        
        
print(zbir_km(voznje))
    



# Ctrl+S pa F5.
