class CompteBancaire:
    def __init__(self, numeroCompte, nom, solde):
        self.numeroCompte = numeroCompte
        self.nom = nom
        self.solde = solde

    def Versement(self, montant):
        if montant > 0:
            self.solde += montant
        else:
            print("Montant invalide")

    def Retrait(self, montant):
        if 0 < montant <= self.solde:
            self.solde -= montant
        else:
            print("Retrait impossible : solde insuffisant ou montant invalide")

    def Commission(self):
        self.solde -= self.solde * 0.05

    def afficher(self):
        print(f"Numéro de compte : {self.numeroCompte}")
        print(f"Propriétaire     : {self.nom}")
        print(f"Solde            : {self.solde} DH")



c = CompteBancaire(12345, "Ahmed", 1000)
c.Versement(500)
c.Retrait(200)
c.Commission()
c.afficher()
