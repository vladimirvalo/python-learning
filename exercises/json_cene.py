# ZADATAK: cene iz JSON fajla (učitaj, dodaj, upiši)
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.

# PODSETNIK, ne uči napamet, gledaj ovde dok radiš.
#
#    OTVORI     open("ime.json", "r")    r = čitaj
#               open("ime.json", "w")    w = piši ispočetka
#
#    URADI      json.load(fajl)          iz fajla napravi rečnik, sačuvaj ga u promenljivu
#               json.dump(rečnik, fajl)  ceo rečnik upiši u fajl
#
#    ZATVORI    fajl.close()
#
#    Na vrhu programa mora da stoji:  import json


# 1. UČITAJ cene i ispiši jednu.
#    Koristiš fajl cene.json, već je napravljen, u istom je folderu. U njemu piše:
#       {"kapija": 60000, "ograda": 3100, "montaza": 15000}
#    1) Uključi modul json.
#    2) Otvori cene.json za čitanje i sačuvaj ga u promenljivu fajl.
#    3) Učitaj rečnik iz fajla i sačuvaj ga u promenljivu cene.
#    4) Zatvori fajl.
#    5) Ispiši cenu za "kapija" iz rečnika cene.
#    treba: 60000

# Piši ispod:
import json
fajl=open("cene.json", "r")
cene=json.load(fajl)
fajl.close()
print(cene["kapija"])




# 2. DODAJ novu cenu i UPIŠI sve u novi fajl.
#    Koristiš rečnik cene iz prvog zadatka.
#    1) Dodaj u rečnik cene stavku "roletna" sa cenom 12000.
#    2) Otvori cene_nove.json za pisanje i sačuvaj ga u promenljivu fajl.
#    3) Upiši ceo rečnik cene u fajl.
#    4) Zatvori fajl.
#    5) Ispiši tekst "sacuvano".
#    treba: sacuvano

# Piši ispod:
cene["roletna"]=12000
fajl=open("cene_nove.json", "w")
json.dump(cene,fajl)
fajl.close()
print("sacuvano")





# 3. PROVERI šta je u novom fajlu.
#    Koristiš fajl cene_nove.json iz drugog zadatka.
#    1) Otvori cene_nove.json za čitanje i sačuvaj ga u promenljivu fajl.
#    2) Učitaj rečnik iz fajla i sačuvaj ga u promenljivu nove.
#    3) Zatvori fajl.
#    4) Napravi for petlju kroz rečnik nove. Promenljiva u petlji je naziv.
#    5) U petlji, u jednom redu, ispiši naziv i njegovu cenu.
#    treba: kapija 60000
#    treba: ograda 3100
#    treba: montaza 15000
#    treba: roletna 12000

# Piši ispod:
fajl=open("cene_nove.json", "r")
nove= json.load(fajl)
fajl.close()
for naziv in nove:
    print(naziv, nove [naziv])




# Ctrl+S pa F5.
