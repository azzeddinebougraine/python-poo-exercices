class Reservation:
    def __init__(self, identifiant, services_inclus, prix_base):
        self.identifiant = identifiant
        self.services_inclus = services_inclus
        self.prix_base = prix_base

    def cout_total(self):
        return self.prix_base

    def __str__(self):
        services = ", ".join(self.services_inclus) or "aucun"
        return (f"Réservation n°{self.identifiant}\n"
                f"  Services inclus : {services}\n"
                f"  Prix de base : {self.prix_base} DH")


class ReservationStandard(Reservation):
    def __init__(self, identifiant, services_inclus, prix_base):
        super().__init__(identifiant, services_inclus, prix_base)
        self.services_supplementaires = []

    def addService(self, nom, cout):
        self.services_supplementaires.append((nom, cout))

    def cout_total(self):
        return self.prix_base + sum(cout for _, cout in self.services_supplementaires)

    def __str__(self):
        extras = ", ".join(f"{nom} ({cout} DH)"
                           for nom, cout in self.services_supplementaires) or "aucun"
        return (f"[Standard] {super().__str__()}\n"
                f"  Services supplémentaires : {extras}")


class ReservationVIP(Reservation):
    def __init__(self, identifiant, services_inclus, prix_base, services_vip, frais_vip):
        super().__init__(identifiant, services_inclus, prix_base)
        self.services_vip = services_vip
        self.frais_vip = frais_vip

    def cout_total(self):
        return self.prix_base + self.frais_vip

    def __str__(self):
        return (f"[VIP] {super().__str__()}\n"
                f"  Services VIP : {', '.join(self.services_vip)}\n"
                f"  Frais VIP : {self.frais_vip} DH")


if __name__ == "__main__":
    r1 = Reservation(1, ["Wi-Fi", "Petit-déjeuner"], 500)

    r2 = ReservationStandard(2, ["Wi-Fi"], 400)
    r2.addService("Parking", 50)
    r2.addService("Dîner", 150)

    r3 = ReservationVIP(3, ["Wi-Fi", "Petit-déjeuner"], 900,
                        ["Spa", "Lounge privé"], 600)

    for reservation in (r1, r2, r3):
        print(reservation)
        print(f"  Coût total : {reservation.cout_total()} DH\n")
