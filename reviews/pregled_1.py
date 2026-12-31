# Pregled 1: kako aplikacija odlučuje šta je hitno
# Ovo je deo prave aplikacije (inbox_triage/rules.py). Treba ti samo def, return, if, elif, else i ==.
# Radi redom, jedan po jedan. F5, pa uporedi. Kad završiš zadatak, reci mi.
#
# Reči: priority = hitnost, kind = vrsta mejla, level = nivo, hours = sati, late = kasni
# Vrste: "emergency" = opasnost, "unsorted" = nejasno, "complaint" = žalba, "quote" = pita za cenu, "booking" = termin


# ---------- 1. ČITANJE ----------
# Ovaj kod je tačan, ne menjaj ga.
def priority(kind):
    if kind == "emergency":
        return 1
    elif kind == "unsorted":
        return 2
    elif kind == "complaint":
        return 2
    elif kind == "quote":
        return 3
    elif kind == "booking":
        return 3
    elif kind == "invoice":
        return 3
    else:
        return 4

# Pre nego što pokreneš: šta će ispisati svaki red? Upiši broj posle znaka #.
print(priority("quote"))        # mislim:
print(priority("emergency"))    # mislim:
print(priority("spam"))         # mislim:
# Zatim F5 i uporedi. Za "spam" mi reci i zašto je baš taj broj.


# ---------- 2. NAĐI GREŠKU ----------
# Pravilo firme, koliko sati mušterija sme da čeka odgovor:
#   nivo 1: 1 sat
#   nivo 2: 4 sata
#   nivo 3: 24 sata
#   sve ostalo: 72 sata
# U ovoj funkciji sam namerno napravio grešku. Program radi i ne javlja ništa, ali ne poštuje pravilo.
# Uporedi pravilo sa kodom red po red, pa ispravi kod.
def hours_allowed(level):
    if level == 1:
        return 1
    elif level == 2:
        return 4
    elif level == 3:
        return 24
    else:
        return 72


# ---------- 3. MALA IZMENA ----------
# Nova vrsta mejla: "invoice" (račun). Hitnost treba da bude 3.
# Dodaj je u funkciju priority iz zadatka 1: jedan elif i jedan return, iznad else.
# Zatim ovde ispiši priority("invoice")
# treba: 3
print(priority("invoice"))
