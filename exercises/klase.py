 # ZADATAK: mušterije i dugovi (klasa, objekti, funkcija u klasi)
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.

# PODSETNIK, ne uči napamet, gledaj ovde dok radiš.
# Klasa je prazan obrazac. Objekat je jedan popunjen obrazac.
#
#    KLASA      class Auto:
#                   def__init__(self, marka, km):
#                       self.marka = marka
#                       self.km = km
#
#    FUNKCIJA         def u_hiljadama(self):
#    U KLASI              return self.km / 1000
#
#    OBJEKAT    golf = Auto("Golf", 12000)
#
#    ČITANJE    golf.marka              podatak, bez zagrada
#               golf.u_hiljadama()      funkcija, sa zagradama
#
#    self       znači "ovaj objekat". Kad praviš objekat, self ne upisuješ.
#    __init__   ima dve donje crte ispred i dve iza. Python ga sam pokrene
#               kad praviš objekat.


# 1. KLASA I DVA OBJEKTA.
#    1) Napravi klasu Musterija.
#    2) U klasi napravi funkciju __init__ sa parametrima self, ime, dug.
#    3) U njoj sačuvaj ime u self.ime.
#    4) U njoj sačuvaj dug u self.dug.
#    5) Ispod klase, skroz levo, napravi objekat marko: ime "Marko", dug 5000.
#    6) Napravi objekat ana: ime "Ana", dug 0.
#    7) Ispiši ime i dug objekta marko, u jednom redu.
#    8) Ispiši ime i dug objekta ana, u jednom redu.
#    treba: Marko 5000
#    treba: Ana 0

# Piši ispod:
class Musterija:
    def __init__(self, ime, dug):
        self.ime=ime
        self.dug=dug
    def poruka(self):
        if self.dug>0:
            return "posalji opomenu"
        else:
            return "sve placeno"
marko=Musterija("Marko", 5000)
ana=Musterija("Ana", 0)
print(marko.ime, marko.dug)
print(ana.ime, ana.dug)

        



# 2. OBJEKTI U LISTI: saberi sve dugove.
#    Koristiš klasu Musterija i objekte marko i ana iz prvog zadatka.
#    1) Napravi objekat petar: ime "Petar", dug 12000.
#    2) Napravi listu musterije i stavi u nju marko, ana, petar, bez navodnika.
#    3) Napravi promenljivu ukupno i stavi u nju 0.
#    4) Napravi for petlju kroz listu musterije. Promenljiva u petlji je osoba.
#    5) U petlji na ukupno dodaj dug te osobe.
#    6) Posle petlje, skroz levo, ispiši ukupno.
#    treba: 17000

# Piši ispod:
petar=Musterija("Petar", 12000)
musterije=[ana,petar,marko]
ukupno=0
for osoba in musterije:
    ukupno+=osoba.dug
print(ukupno)



# 3. FUNKCIJA U KLASI: ko treba da dobije opomenu.
#    Koristiš klasu Musterija iz prvog zadatka i listu musterije iz drugog.
#    1) Vrati se gore u klasu Musterija. Ispod funkcije __init__, u ravni sa
#       njenim def, napravi funkciju poruka sa parametrom self.
#    2) U njoj napravi if: ako je self.dug veći od 0, vrati "posalji opomenu".
#    3) U else delu vrati "sve placeno".
#    4) Ovde dole napravi for petlju kroz listu musterije. Promenljiva u petlji je osoba.
#    5) U petlji, u jednom redu, ispiši ime te osobe i njenu poruku.
#    treba: Marko posalji opomenu
#    treba: Ana sve placeno
#    treba: Petar posalji opomenu

# Piši ispod:
for osoba in musterije:
    print(osoba.ime,osoba.poruka())



# Ctrl+S pa F5.
