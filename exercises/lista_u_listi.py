# ZADATAK: lista u listi i petlja u petlji

# Ovu listu koristiš u sva tri zadatka, već je napravljena.
# Svaki red je jedan dan, a brojevi su koliko je komada prodato:
prodaja = [
    [3, 5, 2],    # ponedeljak
    [4, 1, 6],    # utorak
]

# Novo: prva zagrada bira red, druga zagrada bira broj u tom redu.
# Brojanje počinje od 0, kao i kod svake liste.


# 1. Pročitaj iz liste prodaja.
#    1) Ispiši ceo red za utorak.
#    2) Ispiši prvi broj iz ponedeljka.
#    3) Ispiši treći broj iz utorka.
#    treba: [4, 1, 6]
#    treba: 3
#    treba: 6

# Piši ispod:
print(prodaja[1])
print(prodaja[0][0])
print(prodaja[1][2])



# 2. Ispiši svaki broj iz liste prodaja, jedan ispod drugog.
#    1) Napravi for petlju kroz listu prodaja. Promenljiva u petlji je dan.
#    2) U toj petlji napravi drugu for petlju, kroz dan. Promenljiva je komada.
#    3) U drugoj petlji ispiši komada.
#    treba: 3
#    treba: 5
#    treba: 2
#    treba: 4
#    treba: 1
#    treba: 6

# Piši ispod:
for dan in prodaja:
    for komada in dan:
            print(komada)

    



# 3. Saberi sve prodate komade.
#    1) Napravi promenljivu ukupno i stavi u nju 0.
#    2) Napravi for petlju kroz listu prodaja. Promenljiva u petlji je dan.
#    3) U toj petlji napravi drugu for petlju, kroz dan. Promenljiva je komada.
#    4) U drugoj petlji dodaj komada na ukupno.
#    5) Posle obe petlje, skroz levo, ispiši ukupno.
#    treba: 21

# Piši ispod:
ukupno=0
for dan in prodaja:
    for komada in dan:
         ukupno+=komada
        
print(ukupno)



# Ctrl+S pa F5.
