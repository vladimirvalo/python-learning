# Pregled 5: jedna opomena za svaku mušteriju
# Kod je iz invoice_reminders/letters.py, skraćen za vežbu.
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.
#
# Ako ista mušterija duguje po dva računa, ne šalje joj dva pisma, nego jedno.
# Zato program prvo skupi sve njene račune na jedno mesto.
#
# Reči: invoice = račun,
#customer = mušterija,
#amount = iznos, late = koliko dana kasni
#paid = plaćeno,
#groups = grupe,
#oldest = najstariji, owes = duguje
#
# Novo: not invoice["paid"]    "nije plaćen"
#       rečnik sa listama      levo je ime, a desno cela lista: {"Ana": [100, 50]}


# ---------- 1. ČITANJE ----------
# invoices je lista računa. Svaki račun je jedan rečnik.
# Funkcija group_late vraća rečnik: za svaku mušteriju lista iznosa koje duguje.
# Ovaj kod je tačan, ne menjaj ga.
invoices = [
    {"customer": "Olivia", "amount": 300, "late": 10, "paid": False},
    {"customer": "Walter", "amount": 150, "late": 60, "paid": False},
    {"customer": "Olivia", "amount": 200, "late": 20, "paid": False},
    {"customer": "Maria", "amount": 500, "late": 30, "paid": True},
]

def group_late(invoices):
    groups = {}
    for invoice in invoices:
        if not invoice["paid"] and invoice["late"] > 0:
            name = invoice["customer"]
            if name not in groups:
                groups[name] = []
            groups[name].append(invoice["amount"])
    return groups

groups = group_late(invoices)
print(groups["Olivia"])
print(groups["Walter"])
print("Maria" in groups)

# Pre nego što pokreneš: šta piše u svakom od tri reda?
# mislim:
#
#
#


# ---------- 2. NAĐI GREŠKU ----------
# Funkcija oldest_days prima listu: koliko dana kasni svaki račun jedne mušterije.
# Vraća najveći broj, jer najstariji račun odlučuje koliko će pismo biti strogo.
#
# Pravilo:
#   napravi promenljivu oldest i stavi u nju 0
#   prođi kroz sve brojeve u listi
#   ako je broj veći od dosad najvećeg, sačuvaj ga u oldest
#   kad prođeš celu listu, vrati oldest
#
# U kodu sam namerno napravio jednu grešku. Uporedi pravilo sa kodom red po red, pa ispravi.
def oldest_days(late_days):
    oldest = 0
    for days in late_days:
        if days > oldest :
           oldest=days
    return oldest

print(oldest_days([10, 60, 20]))
# treba: 60


# ---------- 3. MALA IZMENA ----------
# Šef firme hoće spisak: ko duguje i koliko ukupno.
# Koristiš rečnik groups iz zadatka 1, već je napravljen. U njemu su imena i liste iznosa.
#
# Podsetnik: sum([5, 8]) daje 13.
#
# Nema koraka. Prvo odgovori sebi, običnim rečima:
#    Šta imam?
#    Šta hoću?
#    Da li to radim jednom ili za svakog?
# Za svaku mušteriju ispiši ime, reč "owes" i ukupan iznos.
#    treba: Olivia owes 500
#    treba: Walter owes 150

# Piši ispod:
for osoba in groups:
    print(osoba , "owes : ", sum(groups[osoba]))



# Ctrl+S pa F5.
