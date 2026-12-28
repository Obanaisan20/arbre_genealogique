import arbre


def demander_prenom(message):
    prenom = input(message).strip()
    while prenom == "":
        prenom = input("Entre un prénom : ").strip()
    return prenom


