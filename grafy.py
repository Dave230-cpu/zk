# ============================================================
# REPREZENTACE GRAFU
# ============================================================
#
# Graf se skládá z:
# - vrcholů (nodes) – například města A, B, C
# - hran (edges) – spojení mezi vrcholy
#
# Graf můžeme reprezentovat pomocí slovníku:
# klíč = vrchol
# hodnota = seznam sousedních vrcholů
#
# Tento způsob se nazývá seznam sousednosti (adjacency list).
#
# Nevážený graf:
#   A -> B, C
#
# Vážený graf:
#   A -> B (váha 5), C (váha 2)
#
# Neorientovaný graf:
#   Pokud A vede do B, B vede také do A.
#
# Orientovaný graf:
#   Hrana může vést pouze jedním směrem.


# ============================================================
# 1) NEVÁŽENÝ NEORIENTOVANÝ GRAF
# ============================================================

graf = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}

# Význam:
# A je spojeno s B a C
# B je spojeno s A a D
# C je spojeno s A a D
# D je spojeno s B a C

# Výpis celého grafu
print(graf)

# Výpis sousedů vrcholu A
print(graf["A"])  # ['B', 'C']

# Procházení sousedů vrcholu A
for soused in graf["A"]:
    print(soused)


# ============================================================
# 2) PŘIDÁNÍ VRCHOLU
# ============================================================

# Přidáme nový vrchol E, který zatím nemá žádné sousedy.
graf["E"] = []

print(graf)


# ============================================================
# 3) PŘIDÁNÍ HRANY
# ============================================================

# V neorientovaném grafu musíme spojení přidat oběma směry.

graf["A"].append("E")
graf["E"].append("A")

# Nyní je A spojeno s E a E s A.
print(graf["A"])  # ['B', 'C', 'E']
print(graf["E"])  # ['A']


# ============================================================
# 4) ORIENTOVANÝ GRAF
# ============================================================

orientovany_graf = {
    "A": ["B"],
    "B": ["C"],
    "C": []
}

# A vede do B
# B vede do C
# C nikam nevede
#
# Nevracíme hrany zpět automaticky.

print(orientovany_graf["A"])  # ['B']


# ============================================================
# 5) VÁŽENÝ GRAF
# ============================================================

# U váženého grafu má každá hrana svou váhu.
# Váha může znamenat například vzdálenost, cenu nebo čas.
#
# Používáme dvojici:
# soused: váha

vazeny_graf = {
    "A": [("B", 5), ("C", 2)],
    "B": [("A", 5), ("D", 4)],
    "C": [("A", 2), ("D", 7)],
    "D": [("B", 4), ("C", 7)]
}

# A je spojeno s B, váha je 5
# A je spojeno s C, váha je 2

print(vazeny_graf["A"])

# Procházení sousedů a jejich vah
for soused, vaha in vazeny_graf["A"]:
    print(soused, vaha)

# Výstup:
# B 5
# C 2


# ============================================================
# 6) FUNKCE PRO PŘIDÁNÍ VRCHOLU
# ============================================================

def pridej_vrchol(graf, vrchol):
    # Pokud vrchol ještě není v grafu, přidáme ho.
    if vrchol not in graf:
        graf[vrchol] = []


pridej_vrchol(graf, "F")

print(graf)


# ============================================================
# 7) FUNKCE PRO PŘIDÁNÍ HRANY DO NEORIENTOVANÉHO GRAFU
# ============================================================

def pridej_hranu(graf, vrchol1, vrchol2):
    # Zajistíme, že oba vrcholy existují.
    if vrchol1 not in graf:
        graf[vrchol1] = []

    if vrchol2 not in graf:
        graf[vrchol2] = []

    # Hranu přidáme v obou směrech.
    graf[vrchol1].append(vrchol2)
    graf[vrchol2].append(vrchol1)


pridej_hranu(graf, "F", "B")

print(graf["F"])  # ['B']
print(graf["B"])  # obsahuje také 'F'


# ============================================================
# 8) ZJIŠTĚNÍ, ZDA EXISTUJE HRANA
# ============================================================

def existuje_hrana(graf, vrchol1, vrchol2):
    # Ověříme, jestli je vrchol2 mezi sousedy vrcholu1.
    if vrchol1 in graf:
        return vrchol2 in graf[vrchol1]

    return False


print(existuje_hrana(graf, "A", "B"))  # True
print(existuje_hrana(graf, "A", "D"))  # False


# ============================================================
# 9) VÝPIS VŠECH VRCHOLŮ A JEJICH SOUSEDŮ
# ============================================================

for vrchol in graf:
    print(vrchol, "->", graf[vrchol])


# ============================================================
# CO SI ZAPAMATOVAT K TESTU
# ============================================================
#
# 1. Graf reprezentujeme například slovníkem.
#
# 2. Klíč je vrchol.
#    Hodnota je seznam jeho sousedů.
#
# 3. Neorientovaný graf:
#    Hranu přidáváme oběma směry.
#
# 4. Orientovaný graf:
#    Hranu přidáváme pouze jedním směrem.
#
# 5. Vážený graf:
#    Soused je uložen společně s vahou:
#    ("B", 5)
#
# 6. Sousedé vrcholu:
#    graf["A"]
#
# 7. Přidání souseda:
#    graf["A"].append("B")
#
# 8. Kontrola existence vrcholu:
#    "A" in graf
#
# 9. Kontrola existence hrany:
#    "B" in graf["A"]
#
# Reprezentace grafu je základ pro BFS a Dijkstrův algoritmus.