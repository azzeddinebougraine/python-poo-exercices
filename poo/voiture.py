class Voiture:
    def __init__(self, marque, modele):
        self.marque = marque
        self.modele = modele

    def description(self):
        return f"{self.marque} {self.modele}"


class VoitureElectrique(Voiture):
    def __init__(self, marque, modele, autonomie):
        super().__init__(marque, modele)
        self.autonomie = autonomie


ve = VoitureElectrique("Tesla", "Model 3", 500)
print(ve.description())
print(ve.autonomie)
