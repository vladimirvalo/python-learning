# ZADATAK: cena dostave po mestu (.get)
#
# Novo, na drugom primeru:
#   godine = {"Ana": 30, "Marko": 25}
#   godine["Petar"]          greška, program staje (Petra nema u rečniku)
#   godine.get("Ana")        daje 30
#   godine.get("Petar")      daje None, program radi dalje
# None znači „nema ništa“. Piše se bez navodnika, sa velikim N.
#
# U sva tri zadatka koristiš ovaj rečnik, već je napravljen:
dostava = {"Futog": 1200, "Zrenjanin": 5100, "Beograd": 9000}


# 1. Pomoću .get ispiši cenu iz rečnika dostava za "Futog", pa za "Kragujevac".
#    treba: 1200
#    treba: None

# Piši ispod:
print(dostava.get("Futog"))
print(dostava.get("Kragujevac"))



# 2. Promenljiva mesto je već napravljena:
mesto = "Kragujevac"
#    Pomoću .get nađi u rečniku dostava cenu za mesto i sačuvaj je u promenljivu cena.
#       ako je cena jednaka None, ispiši "Pozovite nas"
#       inače ispiši cenu
#    treba: Pozovite nas
#    Provera: gore promeni "Kragujevac" u "Zrenjanin". Treba: 5100

# Piši ispod:
cena=dostava.get(mesto)
if cena== None:
    print ("Pozovite nas")
else:
    print (cena)



# 3. Napravi funkciju ukupno sa dva parametra: roba (cena robe, broj) i grad (tekst).
#       u funkciji pomoću .get nađi u rečniku dostava cenu za grad
#       ako je ta cena None, funkcija vraća tekst "Pozovite nas"
#       inače vraća zbir: roba plus cena dostave
#    Ispod funkcije ispiši rezultat za 50000 i "Futog", pa za 50000 i "Kragujevac".
#    treba: 51200
#    treba: Pozovite nas

# Piši ispod:
def ukupno (roba ,grad):
    dostava.get(grad)
    cena=dostava.get(grad)
    if cena==None:
           return ("Pozovite nas") 
    else:
        return(roba+cena)
print(ukupno(50000, "Futog"))
print(ukupno(50000, "Kragujevac"))

        
    
    

# Ctrl+S pa F5.
