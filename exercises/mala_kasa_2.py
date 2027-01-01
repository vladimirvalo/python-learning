# ZADATAK: kasa u kafiću
#
# Konobar kuca pića jedno po jedno. Kad ukuca kraj, kasa ispiše ukupan račun.
#
# Koristiš ove dve promenljive, već su napravljene:
cenovnik = {"kafa": 150, "voda": 100, "sok": 220, "limunada": 250}
racun = 0         # koliko gost treba da plati
#
# Podsetnik:  !=  znači "nije jednako"
#
# 1. Pre petlje pitaj konobara "Piće: " i sačuvaj odgovor u promenljivoj pice.
# 2. Napravi while petlju koja radi dok pice nije jednako "kraj".
#    U petlji, ovim redom:
#       ako pice postoji u rečniku cenovnik:
#           ispiši pice i njegovu cenu u jednom redu
#           povećaj racun za tu cenu
#       inače ispiši "nemamo"
#       posle if i else, a i dalje u petlji, ponovo pitaj "Piće: "
#       i sačuvaj odgovor u pice
# 3. Posle petlje, bez uvlačenja, ispiši tekst "Račun:" i promenljivu racun.
#
# Provera: ukucaj redom kafa, voda, vino, sok, kraj. Treba da izgleda ovako:
#   Piće: kafa
#   kafa 150
#   Piće: voda
#   voda 100
#   Piće: vino
#   nemamo
#   Piće: sok
#   sok 220
#   Piće: kraj
#   Račun: 470
#
# Ctrl+S pa F5. Ako ispis ne staje: Ctrl+C.

# Piši ispod:

pice=input("piće : ")
while pice!="kraj":
     if pice in cenovnik:
      print (pice,(cenovnik[pice]))
      racun+=(cenovnik[pice])
     else:
         print("nemamo")
     pice=input("pice :")

         
         

         
print("Racun:",racun, "din")
