class Batiment:
    def __init__(self, adresse):
        self.adresse = adresse

    def get_adresse(self):
        return self.adresse

    def set_adresse(self, adresse):
        self.adresse = adresse

    def __str__(self):
        return f"Bâtiment : {self.adresse}"


class Maison(Batiment):
    def __init__(self, adresse, nb_pieces):
        super().__init__(adresse)
        self.nb_pieces = nb_pieces

    def get_nb_pieces(self):
        return self.nb_pieces

    def set_nb_pieces(self, nb_pieces):
        self.nb_pieces = nb_pieces

    def __str__(self):
        return f"Maison : {self.adresse}, {self.nb_pieces} pièces"


class Immeuble(Batiment):
    def __init__(self, adresse, nb_appart):
        super().__init__(adresse)
        self.nb_appart = nb_appart

    def get_nb_appart(self):
        return self.nb_appart

    def set_nb_appart(self, nb_appart):
        self.nb_appart = nb_appart

    def __str__(self):
        return f"Immeuble : {self.adresse}, {self.nb_appart} appartements"



b = Batiment("Rue Hassan II")
m = Maison("Avenue Mohammed V", 6)
i = Immeuble("Boulevard Zerktouni", 12)

print(b)
print(m)
print(i)

m.set_nb_pieces(8)
print(m.get_nb_pieces())

i.set_nb_appart(15)
print(i)
