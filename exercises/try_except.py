# ZADATAK: try i except, kad podatak nije dobar
# Iznosi od mušterija i iz fajlova stižu kao tekst, a neki uopšte nisu broj.

# Novo: ValueError je greška koju Python javi kad tekst ne može da pretvori u broj.


# 1. Pretvori tekst u broj, ali da program ne pukne.
#    Koristiš ovu promenljivu, već je napravljena:
unos = "12"
#    1) U try delu pretvori unos u broj sa float i sačuvaj u promenljivu broj.
#    2) U try delu, u sledećem redu, ispiši broj.
#    3) U except ValueError delu ispiši tekst "To nije broj".
#    treba: To nije broj
#    4) Provera: promeni unos u "12" i pokreni. Treba da ispiše 12.0.
#       Posle toga vrati "12a".

# Piši ispod:
try:
    broj=float(unos)
    print(broj)
except ValueError:
        print("To nije broj")

    
    



# 2. Isto to, ali u funkciji.
#    1) Napravi funkciju u_broj sa jednim parametrom: tekst (npr. "250").
#    2) U try delu vrati tekst pretvoren u broj sa float.
#    3) U except ValueError delu vrati None.
#    4) Ispod funkcije, skroz levo, ispiši šta vraća za "250".
#    5) U sledećem redu ispiši šta vraća za "nema".
#    treba: 250.0
#    treba: None

# Piši ispod:
def u_broj(tekst):
    try:
        return float(tekst)
    except ValueError :
       return None
    
print (u_broj("250"))
print (u_broj("nema"))

     



# 3. Saberi iznose, a loše preskoči.
#    Koristiš ovu listu, već je napravljena:
iznosi = ["1500", "pet", "3000"]
#    1) Napravi promenljivu ukupno i stavi u nju 0.
#    2) Napravi for petlju kroz listu iznosi. Promenljiva u petlji je iznos.
#    3) U petlji napravi try: dodaj na ukupno iznos pretvoren u broj sa float.
#    4) U except ValueError delu ispiši tekst "Preskačem:" i iznos u istom redu.
#    5) Posle petlje, skroz levo, ispiši ukupno.
#    treba: Preskačem: pet
#    treba: 4500.0

# Piši ispod:
ukupno=0
for iznos in iznosi:
    try:
        ukupno+=float(iznos)
    except ValueError :
        print ("Preskacem : " ,(iznos))
print(ukupno)


# Ctrl+S pa F5.
