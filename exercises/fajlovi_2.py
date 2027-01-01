# ZADATAK: sati i plata (čitanje, pisanje i dopisivanje, iste komande kao u fajlovi.py)
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.

# PODSETNIK, ne uči napamet, gledaj ovde dok radiš.
# Uvek tri koraka: OTVORI, URADI, ZATVORI.
#
#    OTVORI     open("ime.txt", "r")    r = čitaj
#               open("ime.txt", "w")    w = obriši staro, pa piši
#               open("ime.txt", "a")    a = ostavi staro, dopiši na kraj
#
#    URADI      fajl.readlines()        svi redovi, ide uz for
#               fajl.read()             ceo fajl odjednom, ide u print
#               fajl.write(tekst)       upiši tekst
#
#    ZATVORI    fajl.close()


# 1. ČITANJE: saberi sate koje je radnik radio.
#    Koristiš fajl sati.txt, već je napravljen, u istom je folderu. U njemu piše:
#       8
#       6
#       slobodan dan
#       9
#    1) Otvori sati.txt za čitanje i sačuvaj ga u promenljivu fajl.
#    2) Napravi promenljivu ukupno i stavi u nju 0.
#    3) Napravi for petlju kroz sve redove fajla. Promenljiva u petlji je red.
#    4) U petlji napravi try: na ukupno dodaj red pretvoren sa float.
#    5) U except ValueError delu ispiši tekst "nije radio".
#    6) Posle petlje, skroz levo, zatvori fajl.
#    7) Ispiši ukupno.
#    treba: nije radio
#    treba: 23.0

# Piši ispod:
fajl=open("sati.txt", "r")
ukupno=0
for red in fajl:
    try:
        ukupno+=(float(red))
    except ValueError:
        print("nije radio")
fajl.close()
print(ukupno)


# 2. PISANJE: izračunaj platu i upiši je u novi fajl.
#    Koristiš promenljivu ukupno iz prvog zadatka, u njoj je 23.0.
#    1) Napravi promenljivu plata i stavi u nju ukupno puta 500.
#    2) Otvori plata.txt za pisanje i sačuvaj ga u promenljivu izvestaj.
#    3) Upiši u njega tekst f"Plata: {plata}".
#    4) Zatvori ga.
#    5) Otvori plata.txt za čitanje i sačuvaj ga u promenljivu izvestaj.
#    6) Ispiši ceo sadržaj.
#    7) Zatvori ga.
#    treba: Plata: 11500.0

# Piši ispod:
plata=ukupno*500
izvestaj=open("plata.txt", "w")
izvestaj.write(f"Plata : {plata}")
izvestaj.close()
izvestaj=open("plata.txt", "r")
print(izvestaj.read())
izvestaj.close()



# 3. DOPISIVANJE: dodaj reč na kraj istog fajla.
#    Koristiš fajl plata.txt iz drugog zadatka, u njemu piše Plata: 11500.0
#    1) Otvori plata.txt za dopisivanje i sačuvaj ga u promenljivu izvestaj.
#    2) Upiši u njega tekst " dinara", sa razmakom ispred.
#    3) Zatvori ga.
#    4) Otvori ga ponovo za čitanje, ispiši ceo sadržaj i zatvori ga.
#    treba: Plata: 11500.0 dinara

# Piši ispod:
izvestaj=open("plata.txt", "a")
izvestaj.write( " dinara ")
izvestaj.close()
izvestaj=open("plata.txt", "r")
print(izvestaj.read())
izvestaj.close()




# Ctrl+S pa F5.
