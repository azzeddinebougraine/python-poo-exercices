from getpass import getpass


class Contact:

    def __init__(self, nom, prenom, email, telephone, date_naissance, mot_passe):
        self.__nom = nom
        self.__prenom = prenom
        self.__email = email
        self.__telephone = telephone
        self.__date_naissance = date_naissance
        self.__mot_passe = mot_passe


    def get_nom(self):
        return self.__nom

    def get_prenom(self):
        return self.__prenom

    def get_email(self):
        return self.__email

    def get_telephone(self):
        return self.__telephone

    def get_date_naissance(self):
        return self.__date_naissance

    def get_mot_passe(self):
        return self.__mot_passe


    def set_nom(self, nom):
        self.__nom = nom

    def set_prenom(self, prenom):
        self.__prenom = prenom

    def set_email(self, email):
        self.__email = email

    def set_telephone(self, telephone):
        self.__telephone = telephone

    def set_date_naissance(self, date_naissance):
        self.__date_naissance = date_naissance

    def set_mot_passe(self, mot_passe):
        self.__mot_passe = mot_passe


    def afficherContact(self):
        print("Nom            :", self.__nom)
        print("Prénom         :", self.__prenom)
        print("Email          :", self.__email)
        print("Téléphone      :", self.__telephone)
        print("Date naissance :", self.__date_naissance)
        print("-" * 30)



def ListeContacts(N):
    liste = []
    for i in range(N):
        print(f"--- Contact {i + 1} ---")
        nom = input("Nom : ")
        prenom = input("Prénom : ")
        email = input("Email : ")
        telephone = input("Téléphone : ")
        date_naissance = input("Date de naissance (jj/mm/aaaa) : ")
        mot_passe = getpass("Mot de passe : ")
        liste.append(Contact(nom, prenom, email, telephone, date_naissance, mot_passe))
    return liste



def authentifier(liste, email, mot_passe):
    for c in liste:
        if c.get_email() == email and c.get_mot_passe() == mot_passe:
            return c
    return None


if __name__ == "__main__":
    n = int(input("Nombre de contacts : "))
    contacts = ListeContacts(n)

    print("\n=== Liste des contacts ===")
    for c in contacts:
        c.afficherContact()

    print("\n=== Authentification ===")
    email = input("Email : ")
    mdp = getpass("Mot de passe : ")
    resultat = authentifier(contacts, email, mdp)
    if resultat is not None:
        print("Authentification réussie !")
        resultat.afficherContact()
    else:
        print("Email ou mot de passe incorrect.")
