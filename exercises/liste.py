# Vežba: liste (22. 12. 2026)
# Gradovi u koje dostavljamo ograde. Ispod svakog zadatka napiši jedan red koda.
# Pokreni sa F5 i uporedi ispis sa „treba:“. Zadaci idu redom: svaki menja listu za sledeći.
# Tastatura (srpska latinica): [ = AltGr+F, ] = AltGr+G

gradovi = ["Novi Sad", "Futog", "Veternik", "Kać", "Temerin"]

# ---------- DEO 1: biranje iz liste ----------

# 1. Ispiši celu listu.
#    treba: ['Novi Sad', 'Futog', 'Veternik', 'Kać', 'Temerin']
print(gradovi)


# 2. Ispiši prvi grad.
#    treba: Novi Sad
print(gradovi[0])



# 3. Ispiši poslednji grad (koristi minus).
#    treba: Temerin
print(gradovi[-1])


# 4. Ispiši sve gradove od drugog do kraja (dvotačka).
#    treba: ['Futog', 'Veternik', 'Kać', 'Temerin']
print(gradovi[1:])

# 5. Ispiši samo Futog i Veternik.
#    treba: ['Futog', 'Veternik']
print(gradovi[1:3])

# 6. Zameni Veternik sa Petrovaradin (jedan red), pa ispiši listu.
#    treba: ['Novi Sad', 'Futog', 'Petrovaradin', 'Kać', 'Temerin']
gradovi[2]="Petrovaradin"
print (gradovi)



# ---------- DEO 2: funkcije liste (ako ih još nisi učio, stani ovde) ----------

# 7. Dodaj "Sremski Karlovci" na kraj liste, pa ispiši listu.
#    treba: ['Novi Sad', 'Futog', 'Petrovaradin', 'Kać', 'Temerin', 'Sremski Karlovci']
gradovi.append("Sremski Karlovci")
print(gradovi)
# 8. Ubaci "Beočin" na drugo mesto, pa ispiši listu.
#    treba: ['Novi Sad', 'Beočin', 'Futog', 'Petrovaradin', 'Kać', 'Temerin', 'Sremski Karlovci']
gradovi.insert(1, "Beočin")
print(gradovi)


# 9. Izbaci Kać (više ne dostavljamo tamo), pa ispiši listu.
#    treba: ['Novi Sad', 'Beočin', 'Futog', 'Petrovaradin', 'Temerin', 'Sremski Karlovci']
gradovi.remove("Kać")
print(gradovi)


# 10. Ispiši na kom mestu je Temerin.
#     treba: 4
print(gradovi.index("Temerin"))


# 11. Dodaj celu listu daleko na kraj gradova (jednom komandom, ne append), pa ispiši.
daleko = ["Subotica", "Sombor"]
#     treba: ['Novi Sad', 'Beočin', 'Futog', 'Petrovaradin', 'Temerin', 'Sremski Karlovci', 'Subotica', 'Sombor']
gradovi.extend(daleko)
print(gradovi)

# 12. Poređaj gradove po abecedi, pa ispiši.
#     treba: ['Beočin', 'Futog', 'Novi Sad', 'Petrovaradin', 'Sombor', 'Sremski Karlovci', 'Subotica', 'Temerin']

gradovi.sort()
print(gradovi)
# 13. Bonus: ispiši koliko gradova ima u listi.
#     treba: 8
print(len(gradovi))

