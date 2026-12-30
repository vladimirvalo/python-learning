# Pregled 4: provera odgovora koji da AI
# Kod je iz inbox_triage/checks.py, skraćen za vežbu.
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.
#
# AI pročita mejl mušterije i vrati rečnik: vrsta mejla, kratak opis i da li je siguran.
# AI ume da pogreši, pa ovaj kod proverava njegov odgovor pre nego što ga iko koristi.
#
# Reči: answer = odgovor, kind = vrsta, summary = kratak opis, sure = siguran
#       problems = problemi, unknown = nepoznato, emergency = hitno
#       quote = traži cenu, booking = zakazivanje, spam = reklama
#
# Novo: not in   znači "nije u"         5 not in [1, 2, 3]   daje True
#       and      znači "i jedno i drugo", oba uslova moraju da budu tačna


# ---------- 1. ČITANJE ----------
# Funkcija find_problems prima jedan odgovor (rečnik), a vraća listu problema.
# Prazna lista [] znači da je odgovor dobar.
# Ovaj kod je tačan, ne menjaj ga.
KINDS = ["emergency", "quote", "booking", "spam"]

def find_problems(answer):
    problems = []
    if answer.get("kind") not in KINDS:
        problems.append("unknown kind")
    if answer.get("summary") == None:
        problems.append("no summary")
    if answer.get("sure") != True:
        problems.append("the AI is not sure")
    return problems

print(find_problems({"kind": "quote", "summary": "Wants a price", "sure": True}))
print(find_problems({"kind": "pizza", "summary": "Asks about Monday", "sure": True}))
print(find_problems({"kind": "booking", "sure": False}))

# Pre nego što pokreneš: šta piše u svakom od tri reda?
# mislim:
#[]
['unknown kind']
['no summary', 'the AI is not sure']
#
#


# ---------- 2. NAĐI GREŠKU ----------
# Funkcija missed_gas proverava da li je AI propustio opasan mejl.
# Prima tekst mejla (text) i vrstu koju je dao AI (kind).
#
# Pravilo:
#   vrati True samo ako su tačne obe stvari:
#      u tekstu piše "smell gas"
#      vrsta nije "emergency"
#   u svakom drugom slučaju vrati False
#
# U kodu sam namerno napravio jednu grešku. Uporedi pravilo sa kodom red po red, pa ispravi.
def missed_gas(text, kind):
    if "smell gas" in text and kind != "emergency":
        return True
    else:
        return False

print(missed_gas("we smell gas", "booking"))
# treba: True
print(missed_gas("we smell gas", "emergency"))
# treba: False
print(missed_gas("price for a new door", "quote"))
# treba: False


# ---------- 3. MALA IZMENA ----------
# Šef firme hoće spisak: koji mejl je koje vrste.
# Koristiš ovaj rečnik u rečniku, već je napravljen.
# Levo je ime mejla, desno je odgovor koji je dao AI:
answers = {
    "burst_pipe": {"kind": "emergency", "sure": True},
    "fence_price": {"kind": "quote", "sure": True},
    "friday_visit": {"kind": "booking", "sure": False},
}

#    1) Napravi for petlju kroz rečnik answers. Promenljiva u petlji je mail.
#    2) U petlji ispiši ime mejla i njegovu vrstu (kind) u jednom redu.
#    treba: burst_pipe emergency
#    treba: fence_price quote
#    treba: friday_visit booking

# Piši ispod:
for mail in answers :
    print(mail,answers[mail]["kind"])



# Ctrl+S pa F5.
