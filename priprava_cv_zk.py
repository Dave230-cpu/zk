def load_data(filename):
    with open(filename, "r", encoding="utf-8") as f:
        for radek in f:
            print(radek.strip())
load_data("mesta.txt")

class Mesto:
    def  __init__(self, nazev, obyvatel):
        self.nazev = nazev
        self.obyvatel = obyvatel