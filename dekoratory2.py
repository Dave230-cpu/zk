
# ==========================================
# DEKORÁTORY V PYTHONU
# ==========================================

# ------------------------------------------
# 1. TEORIE
# ------------------------------------------

# Dekorátor je funkce, která upravuje nebo rozšiřuje
# chování jiné funkce, aniž bychom museli měnit její kód.
#
# Dekorátor přijímá funkci jako argument.
#
# Uvnitř dekorátoru se často vytvoří funkce wrapper,
# která obaluje původní funkci.
#
# wrapper:
#   - provede kód před původní funkcí
#   - zavolá původní funkci
#   - provede kód po původní funkci
#
# return wrapper vrací obalenou funkci.
#
# @dekorator je zkrácený zápis použití dekorátoru.
#
# Například:
#
# @timer
# def test():
#     print("Ahoj")
#
# Je ekvivalentní zápisu:
#
# def test():
#     print("Ahoj")
#
# test = timer(test)


# ------------------------------------------
# 2. JEDNODUCHÝ DEKORÁTOR
# ------------------------------------------

# Vytvoříme dekorátor
def muj_dekorator(func):

    # Wrapper obaluje původní funkci
    def wrapper():

        # Vypíšeme zprávu před funkcí
        print("Před spuštěním funkce")

        # Zavoláme původní funkci
        func()

        # Vypíšeme zprávu po funkci
        print("Po spuštění funkce")

    # Vrátíme obalenou funkci
    return wrapper


# Použijeme dekorátor na funkci
@muj_dekorator
def pozdrav():

    # Původní funkce
    print("Ahoj!")


# Zavoláme dekorovanou funkci
pozdrav()


# ------------------------------------------
# 3. DEKORÁTOR BEZ ZÁPISU @
# ------------------------------------------

# Vytvoříme dekorátor
def dekorator(func):

    # Vytvoříme wrapper
    def wrapper():

        # Zavoláme původní funkci
        func()

    # Vrátíme wrapper
    return wrapper


# Vytvoříme běžnou funkci
def test():

    print("Testovací funkce")


# Ručně aplikujeme dekorátor
test = dekorator(test)

# Zavoláme upravenou funkci
test()


# ------------------------------------------
# 4. DEKORÁTOR S MĚŘENÍM ČASU
# ------------------------------------------

# Importujeme knihovnu pro měření času
import time


# Vytvoříme dekorátor timer
def timer(func):

    # Wrapper obaluje původní funkci
    def wrapper():

        # Zaznamenáme čas před spuštěním
        start = time.time()

        # Spustíme původní funkci
        func()

        # Zaznamenáme čas po dokončení
        end = time.time()

        # Vypočítáme dobu běhu funkce
        print(f"Čas běhu: {end - start} sekund")

    # Vrátíme obalenou funkci
    return wrapper


# Použijeme dekorátor
@timer
def test():

    # Simulujeme práci trvající 2 sekundy
    time.sleep(2)

    # Vypíšeme zprávu
    print("Hotovo!")


# Zavoláme funkci
test()


# ------------------------------------------
# 5. DEKORÁTOR S ARGUMENTY FUNKCE
# ------------------------------------------

# Dekorátor, který funguje i pro funkce s parametry
def dekorator(func):

    # *args přijímá libovolný počet pozičních argumentů
    # **kwargs přijímá libovolný počet pojmenovaných argumentů
    def wrapper(*args, **kwargs):

        # Vypíšeme zprávu před funkcí
        print("Spouštím funkci")

        # Zavoláme funkci a uložíme její výsledek
        vysledek = func(*args, **kwargs)

        # Vypíšeme zprávu po funkci
        print("Funkce dokončena")

        # Vrátíme výsledek původní funkce
        return vysledek

    # Vrátíme wrapper
    return wrapper


# Použijeme dekorátor
@dekorator
def soucet(a, b):

    # Vrátíme součet
    return a + b


# Zavoláme funkci s argumenty
vysledek = soucet(5, 10)

# Vypíšeme výsledek
print(vysledek)


# ------------------------------------------
# 6. DEKORÁTOR PRO VÝPIS ARGUMENTŮ
# ------------------------------------------

# Vytvoříme dekorátor
def vypis_argumenty(func):

    # Wrapper přijímá argumenty
    def wrapper(*args, **kwargs):

        # Vypíšeme argumenty funkce
        print("Argumenty:", args)

        # Zavoláme původní funkci
        vysledek = func(*args, **kwargs)

        # Vrátíme výsledek
        return vysledek

    # Vrátíme wrapper
    return wrapper


# Použijeme dekorátor
@vypis_argumenty
def nasobeni(a, b):

    # Vrátíme součin
    return a * b


# Zavoláme funkci
print(nasobeni(4, 5))


# ------------------------------------------
# 7. DEKORÁTOR PRO KONTROLU FUNKCE
# ------------------------------------------

# Vytvoříme dekorátor
def kontrola(func):

    # Wrapper
    def wrapper(*args, **kwargs):

        # Vypíšeme kontrolní zprávu
        print("Kontrola před spuštěním")

        # Zavoláme funkci
        vysledek = func(*args, **kwargs)

        # Vypíšeme zprávu po funkci
        print("Kontrola dokončena")

        # Vrátíme výsledek
        return vysledek

    # Vrátíme wrapper
    return wrapper


# Použijeme dekorátor
@kontrola
def deleni(a, b):

    # Provedeme dělení
    return a / b


# Zavoláme funkci
print(deleni(10, 2))


# ------------------------------------------
# 8. VÍCE DEKORÁTORŮ NA JEDNÉ FUNKCI
# ------------------------------------------

# První dekorátor
def prvni(func):

    def wrapper():

        print("První dekorátor")
        func()

    return wrapper


# Druhý dekorátor
def druhy(func):

    def wrapper():

        print("Druhý dekorátor")
        func()

    return wrapper


# Použijeme dva dekorátory
@prvni
@druhy
def pozdrav():

    print("Ahoj!")


# Zavoláme funkci
pozdrav()


# ------------------------------------------
# 9. DŮLEŽITÉ VĚCI K TESTU
# ------------------------------------------

# Dekorátor přijímá funkci jako argument.
#
# func = původní funkce
#
# wrapper = obalená funkce
#
# func() = zavolání původní funkce
#
# return wrapper = vrácení obalené funkce
#
# @timer = použití dekorátoru
#
# *args = libovolný počet pozičních argumentů
#
# **kwargs = libovolný počet pojmenovaných argumentů
#
# return vysledek = vrácení výsledku původní funkce
#
# time.time() = získání aktuálního času
#
# end - start = doba běhu funkce
#
# time.sleep(2) = pozastavení programu na 2 sekundy
#
# Dekorátor rozšiřuje funkci bez úpravy jejího původního kódu.
