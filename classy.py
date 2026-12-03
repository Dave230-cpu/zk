
# ==========================================
# TŘÍDY A OBJEKTY V PYTHONU
# ==========================================

# ------------------------------------------
# 1. TEORIE
# ------------------------------------------

# Třída (class) je předpis pro vytváření objektů.
#
# Objekt je konkrétní instance třídy.
#
# Atributy jsou vlastnosti objektu.
# Například: jmeno, vek, nazev, obyvatel.
#
# Metody jsou funkce definované uvnitř třídy.
# Například: vypis(), zmen_vek(), vypocet().
#
# __init__ je speciální metoda, která se automaticky
# zavolá při vytvoření nového objektu.
#
# self označuje konkrétní objekt, se kterým pracujeme.
#
# self.jmeno znamená atribut jmeno konkrétního objektu.
#
# Objekt vytváříme pomocí:
# promenna = NazevTridy(argumenty)
#
# Metodu objektu voláme pomocí:
# promenna.nazev_metody()


# ------------------------------------------
# 2. JEDNODUCHÁ TŘÍDA
# ------------------------------------------

# Vytvoříme třídu Student
class Student:

    # Inicializační metoda
    def __init__(self, jmeno, vek):

        # Uložíme jméno do atributu objektu
        self.jmeno = jmeno

        # Uložíme věk do atributu objektu
        self.vek = vek


# Vytvoříme objekt studenta
student1 = Student("Petr", 20)

# Vytvoříme druhý objekt studenta
student2 = Student("Anna", 19)

# Vypíšeme atributy prvního objektu
print(student1.jmeno)
print(student1.vek)

# Vypíšeme atributy druhého objektu
print(student2.jmeno)
print(student2.vek)


# ------------------------------------------
# 3. CO ZNAMENÁ SELF
# ------------------------------------------

# self odkazuje na konkrétní objekt.
#
# Když vytvoříme:
# student1 = Student("Petr", 20)
#
# self.jmeno bude u objektu student1 obsahovat "Petr".
#
# Když vytvoříme:
# student2 = Student("Anna", 19)
#
# self.jmeno bude u objektu student2 obsahovat "Anna".
#
# Každý objekt má své vlastní atributy.


# ------------------------------------------
# 4. TŘÍDA S METODOU
# ------------------------------------------

# Vytvoříme třídu Student
class Student:

    # Nastavíme atributy při vytvoření objektu
    def __init__(self, jmeno, znamka):

        self.jmeno = jmeno
        self.znamka = znamka

    # Metoda pro výpis informací
    def vypis(self):

        print(f"Student {self.jmeno} má známku {self.znamka}.")

    # Metoda pro změnu známky
    def zmen_znamku(self, nova_znamka):

        # Změníme atribut znamka
        self.znamka = nova_znamka


# Vytvoříme objekt studenta
student = Student("Petr", 2)

# Zavoláme metodu pro výpis
student.vypis()

# Změníme známku
student.zmen_znamku(1)

# Znovu vypíšeme informace
student.vypis()


# ------------------------------------------
# 5. METODA S NÁVRATOVOU HODNOTOU
# ------------------------------------------

# Vytvoříme třídu Obdelnik
class Obdelnik:

    # Inicializujeme délku a šířku
    def __init__(self, delka, sirka):

        self.delka = delka
        self.sirka = sirka

    # Metoda vypočítá obsah obdélníku
    def obsah(self):

        # Vrátíme výsledek výpočtu
        return self.delka * self.sirka

    # Metoda vypočítá obvod obdélníku
    def obvod(self):

        # Vrátíme výsledek výpočtu
        return 2 * (self.delka + self.sirka)


# Vytvoříme objekt obdélníku
obdelnik = Obdelnik(5, 3)

# Zavoláme metodu obsah
print(obdelnik.obsah())

# Zavoláme metodu obvod
print(obdelnik.obvod())


# ------------------------------------------
# 6. ZMĚNA ATRIBUTŮ OBJEKTU
# ------------------------------------------

# Vytvoříme třídu Auto
class Auto:

    # Inicializační metoda
    def __init__(self, znacka, rychlost):

        self.znacka = znacka
        self.rychlost = rychlost

    # Metoda pro zvýšení rychlosti
    def zrychli(self, hodnota):

        # Zvýšíme rychlost auta
        self.rychlost += hodnota

    # Metoda pro snížení rychlosti
    def zpomal(self, hodnota):

        # Snížíme rychlost auta
        self.rychlost -= hodnota

    # Metoda pro výpis informací
    def vypis(self):

        print(f"{self.znacka}: {self.rychlost} km/h")


# Vytvoříme objekt auta
auto = Auto("Skoda", 50)

# Vypíšeme aktuální rychlost
auto.vypis()

# Zvýšíme rychlost o 20
auto.zrychli(20)

# Vypíšeme novou rychlost
auto.vypis()

# Snížíme rychlost o 10
auto.zpomal(10)

# Znovu vypíšeme rychlost
auto.vypis()


# ------------------------------------------
# 7. LIST OBJEKTŮ
# ------------------------------------------

# Vytvoříme třídu Mesto
class Mesto:

    # Inicializační metoda
    def __init__(self, nazev, obyvatel):

        self.nazev = nazev
        self.obyvatel = obyvatel

    # Metoda pro výpis města
    def vypis(self):

        print(f"{self.nazev}: {self.obyvatel} obyvatel")


# Vytvoříme prázdný list
mesta = []

# Přidáme objekty do listu
mesta.append(Mesto("Praha", 1300000))
mesta.append(Mesto("Brno", 400000))
mesta.append(Mesto("Ostrava", 280000))

# Projdeme všechny objekty v listu
for mesto in mesta:

    # Zavoláme metodu každého objektu
    mesto.vypis()


# ------------------------------------------
# 8. FILTROVÁNÍ LISTU OBJEKTŮ
# ------------------------------------------

# Vytvoříme list pro velká města
velka_mesta = []

# Projdeme všechna města
for mesto in mesta:

    # Zkontrolujeme počet obyvatel
    if mesto.obyvatel > 300000:

        # Přidáme objekt do nového listu
        velka_mesta.append(mesto)

# Vypíšeme pouze velká města
for mesto in velka_mesta:

    print(mesto.nazev)


# ------------------------------------------
# 9. SEŘAZENÍ OBJEKTŮ PODLE ATRIBUTU
# ------------------------------------------

# Seřadíme města podle počtu obyvatel
mesta.sort(key=lambda mesto: mesto.obyvatel)

# Vypíšeme seřazená města
for mesto in mesta:

    print(mesto.nazev, mesto.obyvatel)


# ------------------------------------------
# 10. PŘÍSTUP K ATRIBUTŮM
# ------------------------------------------

# Vytvoříme třídu Osoba
class Osoba:

    # Nastavíme atributy
    def __init__(self, jmeno, vek):

        self.jmeno = jmeno
        self.vek = vek


# Vytvoříme objekt
osoba = Osoba("Karel", 25)

# Přístup k atributu
print(osoba.jmeno)

# Změna atributu
osoba.vek = 26

# Výpis změněného atributu
print(osoba.vek)


# ------------------------------------------
# 11. VÍC OBJEKTŮ JEDNÉ TŘÍDY
# ------------------------------------------

# Vytvoříme třídu Kniha
class Kniha:

    # Inicializační metoda
    def __init__(self, nazev, autor, rok):

        self.nazev = nazev
        self.autor = autor
        self.rok = rok

    # Metoda pro výpis informací
    def vypis(self):

        print(f"{self.nazev} - {self.autor} ({self.rok})")


# Vytvoříme několik objektů
kniha1 = Kniha("Babička", "Bozena Nemcova", 1855)
kniha2 = Kniha("Romeo a Julie", "William Shakespeare", 1597)
kniha3 = Kniha("Kytice", "Karel Jaromir Erben", 1853)

# Vypíšeme jednotlivé knihy
kniha1.vypis()
kniha2.vypis()
kniha3.vypis()


# ------------------------------------------
# 12. DŮLEŽITÉ VĚCI K TESTU
# ------------------------------------------

# class = vytvoření třídy
# objekt = instance třídy
# __init__ = inicializační metoda
# self = odkaz na konkrétní objekt
# self.atribut = atribut objektu
# def = definice metody
# return = vrácení hodnoty z metody
# append() = přidání objektu do listu
# for = procházení objektů
# if = podmínka
# sort() = seřazení listu
# lambda = krátká anonymní funkce
#
# Při vytváření objektu se zavolá __init__.
# Každý objekt má své vlastní atributy.
# Metody mohou atributy číst i měnit.
# Metodu voláme přes objekt.
