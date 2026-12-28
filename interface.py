import arbre


def demander_prenom(message):
    prenom = input(message).strip()
    while prenom == "":
        prenom = input("Entre un prénom : ").strip()
    return prenom



def afficher_menu(personne):
    print("\nPersonne sélectionnée :", personne.valeur)

    if personne.gauche is None:
        print("1 - Ajouter sa mère")
    else:
        print("1 - Sélectionner sa mère :", personne.gauche.valeur)

    if personne.droite is None:
        print("2 - Ajouter son père")
    else:
        print("2 - Sélectionner son père :", personne.droite.valeur)

    print("3 - Afficher tout l'arbre")
    print("4 - Revenir à la personne précédente")
    print("5 - Revenir à la racine")
    print("0 - Quitter")