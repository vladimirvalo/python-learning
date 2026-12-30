  # ZADATAK: za koliko dana ima goriva u kombiju?
#
# Koristiš ove tri promenljive, već su napravljene:
gorivo = 50     # koliko je litara trenutno u rezervoaru
trosi = 8       # koliko litara kombi potroši svakog dana
dan = 0         # koliko je dana prošlo (brojač)

# Novo: -= oduzima, isto kao što += dodaje.
#
# 1. Napravi while petlju koja radi dok je gorivo veće ili jednako trosi.
#    (Veće ili jednako se piše >=)
# 2. U petlji, ovim redom:
#       povećaj dan za 1
#       smanji gorivo za trosi
#       ispiši dan i gorivo u jednom redu
# 3. Posle petlje, bez uvlačenja, ispiši tekst "Goriva ima za dana:" i promenljivu dan.
#
# Treba da ispiše:
#   1 42
#   2 34
#   3 26
#   4 18
#   5 10
#   6 2
#   Goriva ima za dana: 6
#
# Provera na kraju: promeni trosi u 10. Poslednji red tada treba da kaže 5.
#
# Ctrl+S pa F5. Ako ispis ne staje: Ctrl+C.

# Piši ispod:
while gorivo>=trosi:
    dan+=1
    gorivo-=trosi
    print (dan, (gorivo))
print("goriva ima za dana:", dan)
  

