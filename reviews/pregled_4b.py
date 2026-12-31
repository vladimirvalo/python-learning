# Pregled 4b: da li je AI izmislio ime ili telefon
# Kod je iz inbox_triage/checks.py, skraćen za vežbu.
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.
#
# AI iz mejla prepiše ime i telefon mušterije. Ponekad ih izmisli.
# Provera je prosta: ako toga nema u tekstu mejla, izmišljeno je.
#
# Reči: field = polje (koji podatak gledamo), value = vrednost, made up = izmišljeno
#       tiles = pločice, stove = šporet, summary = kratak opis, too long = predugačak
#
# Novo: continue   preskoči ostatak ovog kruga i idi na sledeći
#       f"..."     tekst u koji se ubacuje promenljiva:
#                  ako je grad = "Nis", onda f"{grad} je daleko" daje "Nis je daleko"


# ---------- 1. ČITANJE ----------
# Funkcija made_up prima odgovor AI-ja (rečnik) i tekst mejla, a vraća listu problema.
# Ovaj kod je tačan, ne menjaj ga.
def made_up(answer, text):
    problems = []
    for field in ["name", "phone"]:
        value = answer.get(field)
        if value == None:
            continue
        if value not in text:
            problems.append(f"{field} is not in the email")
    return problems

email = "Hi, this is Olivia. How much for new tiles?"

print(made_up({"name": "Olivia", "phone": None}, email))
print(made_up({"name": "Olivia", "phone": "555-0100"}, email))
print(made_up({"name": "Maria", "phone": "555-0100"}, email))

# Pre nego što pokreneš: šta piše u svakom od tri reda?
# mislim:
#
#
#


# ---------- 2. NAĐI GREŠKU ----------
# Funkcija safe_phone vraća telefon koji smeš da pozoveš.
#
# Pravilo:
#   ako telefon piše u tekstu mejla, vrati telefon
#   ako ne piše, vrati None, jer ga je AI izmislio
#
# U kodu sam namerno napravio jednu grešku. Uporedi pravilo sa kodom red po red, pa ispravi.
def safe_phone(answer, text):
    name = answer.get("name")
    phone = answer.get("phone")
    if phone in text:
        return phone
    else:
        return None

email_2 = "Walter here, call me on 555-0163 about the stove."

print(safe_phone({"name": "Walter", "phone": "555-0163"}, email_2))
# treba: 555-0163
print(safe_phone({"name": "Walter", "phone": "555-9999"}, email_2))
# treba: None


# ---------- 3. MALA IZMENA ----------
# Šef firme hoće kratke opise. Nađi mejlove čiji je opis predugačak.
# Koristiš ovo, već je napravljeno:
MAX_SUMMARY = 40
answers = {
    "tiles": {"kind": "quote", "summary": "Wants a price for new tiles"},
    "stove": {"kind": "booking", "summary": "Wants someone to look at the stove because it smells strange"},
    "hours": {"kind": "other", "summary": "Asks if you are open on Friday"},
}

# Podsetnik: len("Nis") daje 3, broj slova u tekstu.
#
# Ovde nema koraka, samo pitanja:
#    Kroz šta prolazim, i šta mi for daje u svakom krugu?
#    Kako dolazim do opisa jednog mejla?
#    Kako dobijam dužinu tog opisa, i sa čim je poredim?
# Za svaki predugačak opis ispiši ime mejla i tekst "summary is too long".
#    treba: stove summary is too long

# Piši ispod:
for ime in answers:
    opis=(answers[ime]["summary"])
    if (len(opis))>MAX_SUMMARY :
        
         print (ime, "summary is too long")
        
       



# Ctrl+S pa F5.
