
# ==========================================
# PRÁCE SE SOUBORY V PYTHONU
# ==========================================

# ------------------------------------------
# 1. OTEVŘENÍ A ČTENÍ SOUBORU
# ------------------------------------------

# Otevřeme soubor pro čtení
with open("mesta.txt", "r", encoding="utf-8") as f:

    # Načteme všechny řádky do listu
    mesta = f.readlines()

# Odstraníme znak nového řádku \n
mesta = [mesto.strip() for mesto in mesta]

# Vypíšeme celý list
print(mesta)


# ------------------------------------------
# 2. PRÁCE S LISTEM
# ------------------------------------------

# Vypíšeme první město
print(mesta[0])

# Vypíšeme poslední město
print(mesta[-1])

# Přidáme město do listu
mesta.append("Olomouc")

# Změníme město na indexu 1
mesta[1] = "Zlin"

# Odstraníme konkrétní město
mesta.remove("Ostrava")

# Odstraníme prvek na indexu 0
mesta.pop(0)

# Zjistíme počet měst
print(len(mesta))

# Zkontrolujeme, zda list obsahuje Brno
print("Brno" in mesta)

# Projdeme všechna města
for mesto in mesta:
    print(mesto)


# ------------------------------------------
# 3. ULOŽENÍ LISTU DO SOUBORU
# ------------------------------------------

# Otevřeme soubor pro zápis
# Režim "w" přepíše původní obsah
with open("mesta.txt", "w", encoding="utf-8") as f:

    # Zapíšeme každé město na nový řádek
    for mesto in mesta:
        f.write(mesto + "\n")


# ------------------------------------------
# 4. PŘIDÁNÍ NOVÉHO ŘÁDKU DO SOUBORU
# ------------------------------------------

# Otevřeme soubor v režimu přidávání
with open("mesta.txt", "a", encoding="utf-8") as f:

    # Přidáme nové město na konec souboru
    f.write("Liberec\n")


# ------------------------------------------
# 5. NAČTENÍ ČÍSEL ZE SOUBORU
# ------------------------------------------

# Soubor cisla.txt obsahuje například:
# 10
# 20
# 5
# 30

# Načteme čísla do listu a převedeme je na int
with open("cisla.txt", "r", encoding="utf-8") as f:
    cisla = [int(radek.strip()) for radek in f]

# Vypíšeme list
print(cisla)

# Sečteme všechna čísla
print(sum(cisla))

# Najdeme největší číslo
print(max(cisla))

# Najdeme nejmenší číslo
print(min(cisla))

# Seřadíme čísla
cisla.sort()

# Vybereme čísla větší než 10
vetsi = [cislo for cislo in cisla if cislo > 10]

print(vetsi)


# ------------------------------------------
# 6. NAČTENÍ CSV SOUBORU
# ------------------------------------------

import csv

# Načteme data z CSV souboru
with open("mesta.csv", "r", encoding="utf-8") as f:

    # Vytvoříme čtečku CSV
    reader = csv.reader(f)

    # Uložíme data do listu
    mesta = list(reader)

# Vypíšeme celý list
print(mesta)

# Vypíšeme první město
print(mesta[0][0])

# Vypíšeme počet obyvatel prvního města
print(mesta[0][1])


# ------------------------------------------
# 7. CSV - PŘEVOD TEXTU NA ČÍSLA
# ------------------------------------------

import csv

# Načteme města z CSV
with open("mesta.csv", "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    mesta = list(reader)

# Převedeme počet obyvatel na číslo
for mesto in mesta:
    mesto[1] = int(mesto[1])

# Vybereme města s více než 300000 obyvateli
velka_mesta = []

for mesto in mesta:
    if mesto[1] > 300000:
        velka_mesta.append(mesto)

# Uložíme vybraná města do nového CSV souboru
with open("velka_mesta.csv", "w", encoding="utf-8", newline="") as f:

    # Vytvoříme zapisovač CSV
    writer = csv.writer(f)

    # Zapíšeme všechna vybraná města
    writer.writerows(velka_mesta)


# ------------------------------------------
# 8. REŽIMY OTEVÍRÁNÍ SOUBORŮ
# ------------------------------------------

# "r" - čtení souboru
# "w" - zápis, přepíše původní obsah
# "a" - přidání na konec souboru
# "x" - vytvoření nového souboru
