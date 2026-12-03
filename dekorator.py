import time  # Knihovna pro práci s časem


# Dekorátor, který měří dobu běhu funkce
def timer(func):

    # Wrapper obaluje původní funkci
    def wrapper():

        # Zaznamenáme čas před spuštěním funkce
        start = time.time()

        # Spustíme původní funkci
        func()

        # Zaznamenáme čas po dokončení funkce
        end = time.time()

        # Vypočítáme a vypíšeme dobu běhu funkce
        print(f"Čas běhu: {end - start} sekund")

    # Vrátíme obalenou funkci
    return wrapper


# Použijeme dekorátor na funkci test
@timer
def test():

    # Simulujeme práci, která trvá 2 sekundy
    time.sleep(2)

    # Vypíšeme zprávu po dokončení práce
    print("Hotovo!")


# Zavoláme funkci, která bude změřena dekorátorem
test()