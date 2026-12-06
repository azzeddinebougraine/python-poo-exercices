while True:
    try:
        n = int(input("Saisir un entier : "))
        print("L'inverse de", n, "est", 1 / n)
        break
    except ZeroDivisionError:
        print("Erreur : 0 n'a pas d'inverse.")
    except ValueError as e:
        print("Erreur : saisie incorrecte ->", e)
