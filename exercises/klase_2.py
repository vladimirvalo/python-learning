# ZADATAK: radnici i plate (klasa od nule, objekti u listi, funkcija u klasi)
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.
# Pored sebe drži PODSETNIK.html, deo "Klasa i objekat".


# 1. KLASA OD NULE.
#    1) Napravi klasu Radnik.
#    2) U klasi napravi funkciju __init__ sa parametrima self, ime, sati, satnica.
#    3) U njoj sačuvaj sva tri podatka u objekat.
#    4) U klasi napravi funkciju plata sa parametrom self.
#    5) Ona vraća sate pomnožene sa satnicom.
#    6) Ispod klase, skroz levo, napravi objekat marko: ime "Marko", sati 40, satnica 500.
#    7) Napravi objekat jelena: ime "Jelena", sati 30, satnica 600.
#    8) Ispiši Markovo ime i njegovu platu, u jednom redu.
#    9) Ispiši Jelenino ime i njenu platu, u jednom redu.
#    treba: Marko 20000
#    treba: Jelena 18000

# Piši ispod:
class Radnik:
    def __init__(self, ime, sati, satnica):
        self.ime=ime
        self.sati=sati
        self.satnica=satnica
    def plata(self):
        return self.sati*self.satnica
    def puno_vreme(self):
        if self.sati>=40:
            return "Puno" 
        else:
            return "skraceno"
marko=Radnik("Marko",40,500)
jelena=Radnik("Jelena", 30, 600)
print(marko.ime,marko.plata())
print(jelena.ime,jelena.plata())




# 2. KOLIKO UKUPNO ZA PLATE.
#    Koristiš klasu Radnik i objekte marko i jelena iz prvog zadatka.
#    1) Napravi objekat petar: ime "Petar", sati 20, satnica 500.
#    2) Napravi listu radnici i stavi u nju marko, jelena, petar.
#    3) Napravi promenljivu ukupno i stavi u nju 0.
#    4) Napravi for petlju kroz listu radnici. Promenljiva u petlji je osoba.
#    5) U petlji na ukupno dodaj platu te osobe.
#    6) Posle petlje, skroz levo, ispiši ukupno.
#    treba: 48000

# Piši ispod:
petar=Radnik("Petar",20, 500)
radnici=[marko, jelena,petar]
ukupno=0
for osoba in radnici:
    ukupno+=(osoba.plata())
print(ukupno)



# 3. BEZ KORAKA: ko je radio puno radno vreme.
#    Koristiš klasu Radnik iz prvog zadatka i listu radnici iz drugog.
#    Puno radno vreme je 40 sati ili više.
#    Dodaj u klasu funkciju puno_vreme, koja za radnika vraća "puno" ili "skraceno".
#    Ovde dole ispiši za svakog radnika iz liste njegovo ime i taj odgovor.
#    treba: Marko puno
#    treba: Jelena skraceno
#    treba: Petar skraceno

# Piši ispod:
for osoba in radnici:
    print(osoba.ime,osoba.puno_vreme())



# Ctrl+S pa F5.
