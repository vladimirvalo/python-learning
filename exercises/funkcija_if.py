# ZADATAK: if i else unutar funkcije (ponavljanje, bez novih komandi)


# 1. Popust za veće kupovine.
#    Napravi funkciju popust sa jednim parametrom: iznos (broj, npr. 12000).
#       ako je iznos 10000 ili više, funkcija vraća iznos umanjen za 1000
#       inače vraća iznos bez promene
#    Ispod funkcije, skroz levo, ispiši šta vraća za 12000, pa za 8000.
#    treba: 11000
#    treba: 8000

# Piši ispod:
def popust(iznos):
    if iznos>=10000 :
        return iznos-1000
    else:
        return iznos
print(popust(12000))
print(popust(8000))
        
    



# 2. Koliko komada ima u magacinu? Koristiš ovaj rečnik, već je napravljen:
magacin = {"stub": 40, "panel": 15, "kapija": 3}
#    Napravi funkciju stanje sa jednim parametrom: naziv (tekst, npr. "stub").
#       pomoću .get nađi u rečniku magacin broj za naziv i sačuvaj ga u promenljivu komada
#       ako je komada jednako None, funkcija vraća tekst "Nemamo"
#       inače vraća komada
#    Ispod funkcije, skroz levo, ispiši šta vraća za "panel", pa za "trava".
#    treba: 15
#    treba: Nemamo

# Piši ispod:
def stanje(naziv):
    komada=magacin.get(naziv)
    if komada==None:
        return "Nemamo"
    
    else:
            return komada

    

    

    

print(stanje("panel"))
print(stanje("trava"))


# Ctrl+S pa F5.
