import csv
import time
from collections import deque
import heapq


# ============================================================
# 1. VLASTNÍ VÝJIMKA
# ============================================================

class MestoNeexistujeError(Exception):
    pass


# ============================================================
# 2. TŘÍDA MESTO
# ============================================================

class Mesto:
    def __init__(self, nazev):
        self.nazev = nazev

    def ziskej_nazev(self):
        return self.nazev

    def __str__(self):
        return self.nazev


# ============================================================
# 3. NAČTENÍ MĚST ZE SOUBORU CSV
# ============================================================

def nacti_mesta(soubor):
    mesta = []

    with open(soubor, "r", encoding="utf-8") as file:
        reader = csv.reader(file)

        # Přeskočíme hlavičku CSV
        next(reader, None)

        for radek in reader:
            nazev = radek[0].strip()

            # Vytvoříme objekt města
            mesto = Mesto(nazev)

            # Přidáme objekt do seznamu
            mesta.append(mesto)

    return mesta


# ============================================================
# 4. GENERÁTOR MĚST
# ============================================================

def generator_mest(mesta):
    for mesto in mesta:
        yield mesto


# ============================================================
# 5. DEKORÁTOR NA MĚŘENÍ ČASU
# ============================================================

def mer_cas(func):
    def wrapper(*args, **kwargs):
        zacatek = time.time()

        vysledek = func(*args, **kwargs)

        konec = time.time()

        print("Čas vykonávání:", konec - zacatek, "sekund")

        return vysledek

    return wrapper


# ============================================================
# 6. REPREZENTACE GRAFU
# ============================================================

graf = {
    "Praha": [("Brno", 200), ("Olomouc", 280)],
    "Brno": [("Praha", 200), ("Ostrava", 170), ("Olomouc", 80)],
    "Ostrava": [("Brno", 170), ("Olomouc", 100)],
    "Olomouc": [("Praha", 280), ("Brno", 80), ("Ostrava", 100)]
}


# ============================================================
# 7. KONTROLA EXISTENCE MĚSTA
# ============================================================

def kontrola_mesta(graf, mesto):
    if mesto not in graf:
        raise MestoNeexistujeError(
            f"Město {mesto} neexistuje v grafu!"
        )


# ============================================================
# 8. BFS – HLEDÁNÍ CESTY
# ============================================================

def bfs(graf, start, cil):
    kontrola_mesta(graf, start)
    kontrola_mesta(graf, cil)

    fronta = deque([start])

    # Slovník předků
    predchudci = {start: None}

    while fronta:
        aktualni = fronta.popleft()

        if aktualni == cil:
            break

        for soused, vzdalenost in graf[aktualni]:
            if soused not in predchudci:
                predchudci[soused] = aktualni
                fronta.append(soused)

    # Pokud cíl nebyl nalezen
    if cil not in predchudci:
        return None

    # Sestavení cesty zpětně
    cesta = []
    aktualni = cil

    while aktualni is not None:
        cesta.append(aktualni)
        aktualni = predchudci[aktualni]

    cesta.reverse()

    return cesta


# ============================================================
# 9. DIJKSTRA – NEJKRATŠÍ VZDÁLENOST
# ============================================================

@mer_cas
def dijkstra(graf, start, cil):
    kontrola_mesta(graf, start)
    kontrola_mesta(graf, cil)

    # Počáteční vzdálenosti
    vzdalenosti = {}

    for mesto in graf:
        vzdalenosti[mesto] = float("inf")

    vzdalenosti[start] = 0

    # Prioritní fronta
    fronta = [(0, start)]

    # Předchůdci pro sestavení cesty
    predchudci = {start: None}

    while fronta:
        vzdalenost, aktualni = heapq.heappop(fronta)

        # Přeskočíme zastaralou položku
        if vzdalenost > vzdalenosti[aktualni]:
            continue

        # Cíl jsme našli v nejkratší vzdálenosti
        if aktualni == cil:
            break

        for soused, vaha in graf[aktualni]:
            nova_vzdalenost = vzdalenost + vaha

            if nova_vzdalenost < vzdalenosti[soused]:
                vzdalenosti[soused] = nova_vzdalenost
                predchudci[soused] = aktualni

                heapq.heappush(
                    fronta,
                    (nova_vzdalenost, soused)
                )

    # Pokud cíl není dosažitelný
    if vzdalenosti[cil] == float("inf"):
        return None, None

    # Sestavení nejkratší cesty
    cesta = []
    aktualni = cil

    while aktualni is not None:
        cesta.append(aktualni)
        aktualni = predchudci[aktualni]

    cesta.reverse()

    return cesta, vzdalenosti[cil]


# ============================================================
# 10. HLAVNÍ PROGRAM
# ============================================================

try:
    # Načtení měst ze souboru
    mesta = nacti_mesta("mesta.csv")

    print("Načtená města:")

    # Použití generátoru
    for mesto in generator_mest(mesta):
        print(mesto.ziskej_nazev())

    # Vstup od uživatele
    start = input("Zadej počáteční město: ")
    cil = input("Zadej cílové město: ")

    # BFS
    cesta_bfs = bfs(graf, start, cil)

    print("\nBFS cesta:")

    if cesta_bfs is None:
        print("Cesta nebyla nalezena.")
    else:
        print(" -> ".join(cesta_bfs))

    # Dijkstra
    cesta, vzdalenost = dijkstra(graf, start, cil)

    print("\nDijkstra:")

    if cesta is None:
        print("Cesta nebyla nalezena.")
    else:
        print("Nejkratší cesta:", " -> ".join(cesta))
        print("Vzdálenost:", vzdalenost, "km")

except MestoNeexistujeError as e:
    print("Chyba:", e)

except FileNotFoundError:
    print("Soubor mesta.csv nebyl nalezen.")