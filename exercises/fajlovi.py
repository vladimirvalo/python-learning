# ZADATAK: troškovi iz fajla (zagrevanje, čitanje fajla, pisanje u fajl)
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.

# Novo:
#    open("ime.txt", "r")   otvara fajl za čitanje (r = read)
#    open("ime.txt", "w")   otvara fajl za pisanje (w = write), ako ne postoji pravi ga
#    fajl.readlines()       daje listu svih redova iz fajla, svaki red je tekst
#    fajl.read()            daje ceo fajl kao jedan tekst
#    fajl.write(tekst)      upisuje tekst u fajl
#    fajl.close()           zatvara fajl, uvek na kraju


# 1. Zagrevanje: ispiši samo imena koja nisu prazna.
#    Koristiš ovu listu, već je napravljena:
imena = ["Ana", "", "Marko", "", "Jelena"]
#    1) Napravi for petlju kroz listu imena. Promenljiva u petlji je ime.
#    2) U petlji napravi if: ako je dužina imena (len) jednaka 0, uradi continue.
#    3) Ispod if, i dalje u petlji, ispiši ime.
#    treba: Ana
#    treba: Marko
#    treba: Jelena

# Piši ispod:
for ime in imena:
    if(len(ime))==0:
            continue
    print(ime)
        




# 2. Saberi troškove iz fajla.
#    Koristiš fajl troskovi.txt, već je napravljen, u istom je folderu. U njemu piše:
#       1200
#       850
#       nema racuna
#       3400
#    1) Otvori troskovi.txt za čitanje i sačuvaj ga u promenljivu fajl.
#    2) Napravi promenljivu ukupno i stavi u nju 0.
#    3) Napravi for petlju kroz fajl.readlines(). Promenljiva u petlji je red.
#    4) U petlji napravi try: na ukupno dodaj red pretvoren sa float.
#    5) U except ValueError delu ispiši tekst "ovaj red nije broj".
#    6) Posle petlje, skroz levo, zatvori fajl.
#    7) Ispiši ukupno.
#    treba: ovaj red nije broj
#    treba: 5450.0

# Piši ispod:
fajl=open("troskovi.txt","r")
ukupno=0
for red in fajl.readlines():
    try:
        ukupno+=float(red)
    except ValueError:
        print("ovaj red nije broj")
fajl.close()
print(ukupno)




# 3. Upiši rezultat u novi fajl, pa ga pročitaj.
#    Koristiš promenljivu ukupno iz drugog zadatka, u njoj je 5450.0.
#    1) Otvori izvestaj.txt za pisanje i sačuvaj ga u promenljivu izvestaj.
#    2) Napravi promenljivu tekst i stavi u nju f"Ukupno: {ukupno}".
#    3) Upiši tekst u izvestaj.
#    4) Zatvori izvestaj.
#    5) Otvori izvestaj.txt ponovo, sada za čitanje, i sačuvaj ga u promenljivu izvestaj.
#    6) Ispiši ceo sadržaj fajla, pomoću read.
#    7) Zatvori izvestaj.
#    treba: Ukupno: 5450.0

# Piši ispod:
izvestaj=open("izvestaj.txt", "w")
text=f"ukupno:{ukupno}"
izvestaj.write(text)
izvestaj.close()
izvestaj=open("izvestaj.txt", "r")
print(izvestaj.read())
izvestaj.close()





# Ctrl+S pa F5.
