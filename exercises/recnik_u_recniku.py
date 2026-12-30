# ZADATAK: rečnik u rečniku

# Ovaj rečnik koristiš u sva tri zadatka, već je napravljen.
# Svaka usluga ima svoj mali rečnik sa cenom i satima rada:
usluge = {
    "ulje": {"cena": 4500, "sati": 1},
    "kocnice": {"cena": 9000, "sati": 3},
    "kvacilo": {"cena": 25000, "sati": 8},
}

# Novo: prva zagrada bira uslugu, druga zagrada bira podatak o njoj.


# 1. Pročitaj iz rečnika usluge.
#    1) Ispiši ceo mali rečnik za kocnice.
#    2) Ispiši cenu za ulje.
#    3) Ispiši sate za kvacilo.
#    treba: {'cena': 9000, 'sati': 3}
#    treba: 4500
#    treba: 8

# Piši ispod:
print(usluge["kocnice"])
print(usluge["ulje"]["cena"])
print (usluge["kvacilo"]["sati"])



# 2. Pročitaj cenu preko promenljive. Ova promenljiva je već napravljena:
izbor = "kvacilo"
#    1) Ispiši cenu usluge koja je u promenljivoj izbor.
#       Ne piši "kvacilo" rukom, koristi izbor.
#    treba: 25000
#    2) Provera: promeni izbor u "ulje" i pokreni. Treba da ispiše 4500.
#       Posle toga vrati "kvacilo".

# Piši ispod:
print (usluge[izbor]["cena"])


# 3. Ispiši naziv i cenu svake usluge.
#    Novo: for kroz rečnik u svakom krugu daje samo ime, npr. "ulje".
#    1) Napravi for petlju kroz rečnik usluge. Promenljiva u petlji je naziv.
#    2) U petlji ispiši naziv i cenu te usluge u jednom redu.
#    treba: ulje 4500
#    treba: kocnice 9000
#    treba: kvacilo 25000

# Piši ispod:
for naziv in usluge:
    print(naziv, usluge[naziv]["cena"])

for naziv in usluge:
    print(naziv, usluge[naziv]["sati"])



# Ctrl+S pa F5.
