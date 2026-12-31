# Pregled 2: kako aplikacija za vreme zna šta je napolju
# Ovo je deo prave aplikacije (sky_clock/rules.py), malo skraćen.
# Radi redom, jedan po jedan. Kad završiš zadatak, reci mi.
#
# Tri nova izraza:
#   broj in [3, 7]        da li je broj jedan od ovih u listi (3 ili 7)
#   10 <= broj <= 20      da li je broj od 10 do 20, računajući i 10 i 20
#   a or b                dovoljno je da je tačno jedno od ta dva


# ---------- 1. ČITANJE ----------
# Prognoza sa interneta šalje broj (code), a funkcija ga pretvara u reč.
# clear = vedro, fog = magla, snow = sneg, drizzle = sitna kiša, rain = kiša, storm = oluja, cloudy = oblačno
# Ovaj kod je tačan, ne menjaj ga.
def kind_of_weather(code):
    if code <= 1:
        return "clear"
    elif code in [45, 48]:
        return "fog"
    elif code in [71, 73, 75]:
        return "snow"
    elif 51 <= code <= 57:
        return "drizzle"
    elif 58 <= code <= 82:
        return "rain"
    elif code >= 95:
        return "storm"
    else:
        return "cloudy"

# Pre nego što pokreneš: šta će ispisati svaki red?
print(kind_of_weather(48))
print(kind_of_weather(90))
print(kind_of_weather(73))
# Za 73 mi reci i zašto.


# ---------- 2. NAĐI GREŠKU ----------
# Funkcija daje savet čoveku koji izlazi napolje. Prima tri stvari:
#   kind = kakvo je vreme (reč), feels = koliko stepeni se oseća, rain_chance = šansa za kišu u procentima
#
# Pravilo, redom:
#   oluja: ostani unutra
#   kiša, ili sitna kiša, ili šansa za kišu 60 i više: ponesi kišobran
#   0 stepeni i manje: kapa i rukavice
#   manje od 12 stepeni: jakna
#   sve ostalo: lepo vreme za šetnju
#
# U kodu sam namerno napravio jednu grešku. Uporedi pravilo sa kodom red po red, pa ispravi.
def advice(kind, feels, rain_chance):
    if kind == "storm":
        return "Stay inside if you can."
    elif kind == "rain" or kind == "drizzle" or rain_chance >= 60:
        return "Take an umbrella."
    elif feels <= 0:
        return "Wear a hat and gloves."
    elif feels < 12:
        return "Take a jacket."
    elif feels >=30:
        return "Drink water and stay in the shade"
    else:
        return "Nice weather for a walk."

print(advice("cloudy", 33, 0))
# treba: Take an umbrella.


# ---------- 3. MALA IZMENA ----------
# Dodaj savet za vrućinu u funkciju advice: kad je feels 30 ili više,
# neka vrati tekst "Drink water and stay in the shade."
# Zatim ovde ispiši advice("clear", 33, 0)
# treba: Drink water and stay in the shade.

