# ZADATAK: ponuda za mušteriju (lista, rečnik, funkcija i try, bez novih komandi)

# Ovaj rečnik koristiš u sva tri zadatka, već je napravljen.
# Cene su upisane kao tekst, a jedna nije broj:
cenovnik = {
    "ograda": "3100",
    "kapija": "60000",
    "montaza": "po dogovoru",
    "roletna": "12000",
}


# 1. Saberi šta mušterija traži, a ono bez cene preskoči.
#    Koristiš rečnik cenovnik i ovu listu, već je napravljena:
trazeno = ["kapija", "montaza", "roletna"]
#    1) Napravi promenljivu ukupno i stavi u nju 0.
#    2) Napravi for petlju kroz listu trazeno. Promenljiva u petlji je stavka.
#    3) U petlji napravi try: na ukupno dodaj cenu te stavke pretvorenu sa float.
#    4) U except ValueError delu ispiši stavku i tekst "nema cenu" u istom redu.
#    5) Posle petlje, skroz levo, ispiši ukupno.
#    treba: montaza nema cenu
#    treba: 72000.0

# Piši ispod:
ukupno=0
for stavka in trazeno:
    try:
        ukupno+=(float(cenovnik[stavka]))
    except ValueError:
        print(stavka,"nema cenu")
print(ukupno)



# 2. Isto to, ali u funkciji, da važi za svaku mušteriju.
#    1) Napravi funkciju ponuda sa jednim parametrom: stavke (lista, npr. trazeno).
#    2) U funkciju stavi sve iz prvog zadatka, samo for ide kroz stavke.
#    3) Umesto ispisa na kraju, vrati ukupno.
#    4) Ispod funkcije, skroz levo, ispiši šta vraća za ["ograda", "kapija"].
#    treba: 63100.0

# Piši ispod:
def ponuda(stavke):
    ukupno=0
    for stavka in stavke:
        try:
            ukupno+=(float(cenovnik[stavka]))
        except ValueError:
                    print(stavka,"nema cenu")
    return ukupno
print(ponuda(["ograda", "kapija"]))


    


# 3. Izbroj koliko stavki u cenovniku nema cenu.
#    1) Napravi promenljivu broj i stavi u nju 0.
#    2) Napravi for petlju kroz rečnik cenovnik. Promenljiva u petlji je naziv.
#    3) U petlji napravi try: cenu te stavke pretvori sa float
#       i sačuvaj u promenljivu cena.
#    4) U except ValueError delu povećaj broj za 1.
#    5) Posle petlje, skroz levo, ispiši broj.
#    treba: 1

# Piši ispod:
broj=0
for naziv in cenovnik:
    try :
        cena=float(cenovnik[naziv])
    except ValueError:
        broj+=1
print(broj)



# Ctrl+S pa F5.
