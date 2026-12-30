# ZADATAK: petlja u petlji, zbir za svaki red posebno (bez novih komandi)

# Ovu listu koristiš u oba zadatka, već je napravljena.
# Svaki red je jedan radnik, a brojevi su sati koje je radio po danima:
sati = [
    [8, 7, 9],     # Marko
    [5, 6, 4],     # Ana
    [10, 8, 9],    # Petar
]


# 1. Ispiši koliko je sati ukupno radio svaki radnik.
#    1) Napravi for petlju kroz listu sati. Promenljiva u petlji je radnik.
#    2) U toj petlji napravi drugu for petlju, kroz radnik. Promenljiva je dan.
#    3) U drugoj petlji dodaj dan na ukupno.
#    4) Sam odluči gde ide ukupno=0, a gde print(ukupno).
#       Zbir svakog radnika počinje od 0 i ispisuje se jednom.
#    treba: 24
#    treba: 15
#    treba: 27

# Piši ispod:
for radnik in sati:
    ukupno=0
    for dan in radnik:
        ukupno+=dan
    print(ukupno)



# 2. Ispiši samo zbirove veće od 20.
#    1) Napiši ponovo petlje iz prvog zadatka.
#    2) Pre ispisa proveri da li je ukupno veće od 20.
#    3) Ako jeste, ispiši ukupno.
#    treba: 24
#    treba: 27

# Piši ispod:
for radnik in sati:
    ukupno=0
    for dan in radnik:
        ukupno+=dan
    if  ukupno>20:
          print (ukupno)


# Ctrl+S pa F5.
