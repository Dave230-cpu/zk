
# ==========================================
# VLASTNÍ VÝJIMKY V PYTHONU
# ==========================================

# ------------------------------------------
# 1. TEORIE
# ------------------------------------------

# Výjimka (exception) je chyba, která nastane při běhu programu.
#
# Python má vestavěné výjimky:
#
# ValueError         - nesprávná hodnota
# TypeError          - nesprávný datový typ
# ZeroDivisionError  - dělení nulou
# IndexError         - neplatný index listu
# KeyError           - neexistující klíč slovníku
# FileNotFoundError  - soubor nebyl nalezen
#
# Vlastní výjimku si můžeme vytvořit sami.
#
# Vlastní výjimka se vytváří pomocí:
#
# class MojeChyba(Exception):
#     pass
#
# raise = vyvolá výjimku
# try = pokusí se vykonat kód
# except = zachytí výjimku
# else = provede se, pokud výjimka nenastala
# finally = provede se vždy
# as e = uloží chybovou zprávu do proměnné e
# pass = prázdný příkaz


# ------------------------------------------
# 2. VYVOLÁNÍ VÝJIMKY POMOCÍ RAISE
# ------------------------------------------

# Vytvoříme funkci pro kontrolu věku
def kontrola_veku(vek):

    # Pokud je věk záporný
    if vek < 0:

        # Vyvoláme výjimku ValueError
        raise ValueError("Věk nemůže být záporný!")

    # Pokud je věk správný, vrátíme hodnotu
    return vek


# Zavoláme funkci
print(kontrola_veku(20))

# Při hodnotě -5 by funkce vyvolala chybu:
# print(kontrola_veku(-5))


# ------------------------------------------
# 3. TRY A EXCEPT
# ------------------------------------------

# Pokusíme se provést dělení
try:

    # Provedeme dělení
    vysledek = 10 / 0

    # Vypíšeme výsledek
    print(vysledek)

# Zachytíme chybu při dělení nulou
except ZeroDivisionError:

    # Vypíšeme chybovou zprávu
    print("Nelze dělit nulou!")


# ------------------------------------------
# 4. EXCEPT AS E
# ------------------------------------------

# Pokusíme se převést text na číslo
try:

    # Text nelze převést na celé číslo
    cislo = int("abc")

# Zachytíme chybu a uložíme ji do proměnné e
except ValueError as e:

    # Vypíšeme konkrétní chybovou zprávu
    print("Nastala chyba:", e)


# ------------------------------------------
# 5. TRY, EXCEPT, ELSE, FINALLY
# ------------------------------------------

# Pokusíme se provést výpočet
try:

    # Provedeme dělení
    vysledek = 10 / 2

# Zachytíme případnou chybu
except ZeroDivisionError:

    print("Nelze dělit nulou!")

# Provede se, pokud chyba nenastala
else:

    print("Výsledek:", vysledek)

# Provede se vždy
finally:

    print("Výpočet byl ukončen.")


# ------------------------------------------
# 6. VYTVOŘENÍ VLASTNÍ VÝJIMKY
# ------------------------------------------

# Vytvoříme vlastní typ chyby
class InvalidAgeError(Exception):

    # Zatím nepotřebujeme žádný další obsah
    pass


# Vytvoříme funkci pro kontrolu věku
def kontrola_veku(vek):

    # Kontrolujeme, zda je věk záporný
    if vek < 0:

        # Vyvoláme vlastní výjimku
        raise InvalidAgeError("Věk nemůže být záporný!")

    # Pokud je věk v pořádku, vrátíme ho
    return vek


# Pokusíme se zkontrolovat věk
try:

    # Zavoláme funkci s chybným věkem
    vek = kontrola_veku(-10)

    # Vypíšeme věk
    print(vek)

# Zachytíme vlastní výjimku
except InvalidAgeError as e:

    # Vypíšeme chybu
    print("Chyba:", e)


# ------------------------------------------
# 7. VLASTNÍ VÝJIMKA S KONTROLOU ČÍSLA
# ------------------------------------------

# Vytvoříme vlastní výjimku
class InvalidNumberError(Exception):
    pass


# Funkce kontrolující číslo
def kontrola_cisla(cislo):

    # Číslo musí být kladné
    if cislo <= 0:

        # Vyvoláme vlastní výjimku
        raise InvalidNumberError("Číslo musí být kladné!")

    # Vrátíme správné číslo
    return cislo


# Pokusíme se provést kontrolu
try:

    # Zadáme číslo
    cislo = kontrola_cisla(5)

    # Vypíšeme číslo
    print("Číslo:", cislo)

except InvalidNumberError as e:

    # Zachytíme vlastní chybu
    print("Chyba:", e)


# ------------------------------------------
# 8. VLASTNÍ VÝJIMKA VE TŘÍDĚ
# ------------------------------------------

# Vytvoříme vlastní výjimku
class InvalidCityError(Exception):
    pass


# Vytvoříme třídu Mesto
class Mesto:

    # Inicializační metoda
    def __init__(self, nazev, obyvatel):

        # Kontrola prázdného názvu
        if nazev == "":
            raise InvalidCityError("Název města nesmí být prázdný!")

        # Kontrola záporného počtu obyvatel
        if obyvatel < 0:
            raise InvalidCityError("Počet obyvatel nesmí být záporný!")

        # Uložíme atributy
        self.nazev = nazev
        self.obyvatel = obyvatel

    # Metoda pro výpis informací
    def vypis(self):

        print(f"{self.nazev}: {self.obyvatel} obyvatel")


# Pokusíme se vytvořit město
try:

    # Vytvoříme objekt města
    mesto = Mesto("Brno", 400000)

    # Vypíšeme informace
    mesto.vypis()

# Zachytíme vlastní výjimku
except InvalidCityError as e:

    # Vypíšeme chybovou zprávu
    print("Chyba:", e)


# ------------------------------------------
# 9. ZACHYCENÍ VÍCE VÝJIMEK
# ------------------------------------------

# Pokusíme se provést operaci
try:

    # Získáme číslo z textu
    cislo = int("abc")

    # Vydělíme číslo
    vysledek = 10 / cislo

# Zachytíme chybu převodu
except ValueError:

    print("Zadaný text není číslo!")

# Zachytíme chybu dělení nulou
except ZeroDivisionError:

    print("Nelze dělit nulou!")

# Zachytíme ostatní běžné chyby
except Exception as e:

    print("Nastala jiná chyba:", e)


# ------------------------------------------
# 10. VLASTNÍ VÝJIMKA PŘI ZMĚNĚ ATRIBUTU
# ------------------------------------------

# Vytvoříme vlastní výjimku
class InvalidAgeError(Exception):
    pass


# Vytvoříme třídu Osoba
class Osoba:

    # Inicializační metoda
    def __init__(self, jmeno, vek):

        # Kontrola věku
        if vek < 0:
            raise InvalidAgeError("Věk nesmí být záporný!")

        # Uložíme atributy
        self.jmeno = jmeno
        self.vek = vek

    # Metoda pro změnu věku
    def zmen_vek(self, novy_vek):

        # Kontrola nového věku
        if novy_vek < 0:
            raise InvalidAgeError("Nový věk nesmí být záporný!")

        # Změníme atribut
        self.vek = novy_vek

    # Metoda pro výpis
    def vypis(self):

        print(f"{self.jmeno} má {self.vek} let.")


# Pokusíme se vytvořit osobu a změnit její věk
try:

    # Vytvoříme objekt
    osoba = Osoba("Petr", 20)

    # Vypíšeme osobu
    osoba.vypis()

    # Změníme věk
    osoba.zmen_vek(25)

    # Znovu vypíšeme osobu
    osoba.vypis()

# Zachytíme vlastní výjimku
except InvalidAgeError as e:

    print("Chyba:", e)


# ------------------------------------------
# 11. DŮLEŽITÉ VĚCI K TESTU
# ------------------------------------------

# class MojeChyba(Exception):
#     pass
#
# Takto vytvoříme vlastní výjimku.
#
# raise MojeChyba("Chybová zpráva")
#
# Takto výjimku vyvoláme.
#
# try:
#     # Kód, ve kterém může nastat chyba
# except MojeChyba as e:
#     # Zachycení chyby
#
# Takto výjimku zachytíme.
#
# raise = vyvolání chyby
# try = pokus o provedení kódu
# except = zachycení chyby
# else = provede se bez chyby
# finally = provede se vždy
# Exception = základ vlastní výjimky
# pass = prázdný příkaz
