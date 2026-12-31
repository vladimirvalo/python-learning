# ZADATAK: lista, rečnik i try/except zajedno (bez novih komandi)

# Ovaj rečnik koristiš u oba zadatka, već je napravljen.
# Cene su upisane kao tekst, a jedna uopšte nije broj:
cene = {
    "ulje": "4500",
    "kocnice": "na upit",
    "kvacilo": "25000",
}


# 1. Ispiši naziv i cenu svake usluge, cenu kao broj.
#    1) Napravi for petlju kroz rečnik cene. Promenljiva u petlji je naziv.
#    2) U petlji napravi try: ispiši naziv i cenu te usluge pretvorenu sa float.
#    3) U except ValueError delu ispiši naziv i tekst "nema cenu" u istom redu.
#    treba: ulje 4500.0
#    treba: kocnice nema cenu
#    treba: kvacilo 25000.0

# Piši ispod:
for naziv in cene:
    try :
        print (naziv,float(cene[naziv]))
    except ValueError :
        print(naziv, ("nema cenu"))



# 2. Mušterija traži dve usluge. Saberi koliko koštaju.
#    Koristiš rečnik cene i ovu listu, već je napravljena:
trazeno = ["ulje", "kocnice","kvacilo"]
#    1) Napravi promenljivu ukupno i stavi u nju 0.
#    2) Napravi for petlju kroz listu trazeno. Promenljiva u petlji je usluga.
#    3) U petlji pročitaj cenu te usluge iz rečnika cene, pretvori je sa float
#       i dodaj na ukupno.
#    4) Posle petlje, skroz levo, ispiši ukupno.
#    treba: 29500.0

# Piši ispod:
ukupno=0
for usluga in trazeno:
    try:
       ukupno+=float(cene[usluga])
       print(cene[usluga])
    except ValueError:
        print("nemamo")
    
print(ukupno)


# Ctrl+S pa F5.
