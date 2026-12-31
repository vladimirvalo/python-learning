# ZADATAK: delovi u radionici (rečnik, funkcija i try, bez novih komandi)

# Ovaj rečnik koristiš u oba zadatka, već je napravljen.
# Cene su upisane kao tekst, a jedna nije broj:
delovi = {
    "filter": "850",
    "kais": "2200",
    "svecice": "nema na stanju",
    "disk": "6400",
}


# 1. Funkcija koja daje cenu jednog dela kao broj.
#    1) Napravi funkciju cena_dela sa jednim parametrom: naziv (npr. "kais").
#    2) U funkciji napravi try: vrati cenu tog dela iz rečnika delovi,
#       pretvorenu sa float.
#    3) U except ValueError delu vrati None.
#    4) Ispod funkcije, skroz levo, ispiši šta vraća za "kais".
#    5) U sledećem redu ispiši šta vraća za "svecice".
#    treba: 2200.0
#    treba: None

# Piši ispod:
def cena_dela(naziv):
    try:
        return float(delovi[naziv])
    except ValueError:
        return None
print(cena_dela("kais"))
print(cena_dela("svecice"))




# 2. Izbroj koliko delova IMA cenu.
#    Ovde nema koraka. Prvo odgovori sebi na ova pitanja, pa piši kod:
#       Šta treba da dobijem na kraju, i od čega to počinje?
#       Kroz šta prolazim, jedno po jedno?
#       Kako znam da deo ima cenu?
#       Gde onda povećavam broj za 1?
#    Za deo bez cene ispiši njegovo ime i tekst "nema cenu", a na kraju ispiši broj.
#    treba: svecice nema cenu
#    treba: 3

# Piši ispod:
broj=0
for stavke in delovi:
    try:
        cena=float(delovi[stavke])
        broj+=1
    except ValueError:
        print(stavke, "Nema Cenu")
print(broj)

# Ctrl+S pa F5.
