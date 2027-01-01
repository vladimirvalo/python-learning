# ZADATAK: koliko ima kilometara od Beograda? (čitanje iz rečnika)
#
# U sva tri zadatka koristiš ovaj rečnik, već je napravljen:
kilometri = {"Nis": 240, "Subotica": 185, "Zlatibor": 230}


# 1. Iz rečnika kilometri ispiši broj za "Nis".
#    treba: 240

# Piši ispod:
print(kilometri["Nis"])


# 2. Promenljiva grad je već napravljena:
grad = "Zlatibor"
#    U jednom redu ispiši ime grada i broj kilometara za taj grad.
#    Koristi promenljivu grad, reč "Zlatibor" ne pišeš ponovo.
#    treba: Zlatibor 230
#    Provera: gore promeni "Zlatibor" u "Subotica". Treba: Subotica 185

# Piši ispod:
print(grad,kilometri[grad])


# 3. Pitaj korisnika "Kuda: " i sačuvaj odgovor u promenljivoj izbor.
#    U jednom redu ispiši ime tog grada i broj kilometara.
#    Provera: ukucaj Nis. Treba: Nis 240

# Piši ispod:
izbor=input("Kuda :")
print(izbor,kilometri[izbor])

# Ctrl+S pa F5.

