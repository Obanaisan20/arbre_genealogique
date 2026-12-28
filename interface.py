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



    def main():
        print("Mon arbre généalogique")
        prenom = demander_prenom("Ton prénom : ")
        racine = arbre.arbre(prenom)
        personne = racine
        historique = []

        choix = ""
        while choix != "0":
            afficher_menu(personne)
            choix = input("Ton choix : ").strip()

            # Le premier choix ajoute le parent. Le suivant permet de le sélectionner.
            if choix == "1":
                if personne.gauche is None:
                    prenom = demander_prenom("Prénom de la mère : ")
                    personne.inserer(prenom, "mere")
                else:
                    historique.append(personne)
                    personne = personne.gauche

            elif choix == "2":
                if personne.droite is None:
                    prenom = demander_prenom("Prénom du père : ")
                    personne.inserer(prenom, "pere")
                else:
                    historique.append(personne)
                    personne = personne.droite

            elif choix == "3":
                print("\nArbre généalogique")
                racine.afficher()

            elif choix == "4":
                if historique:
                    personne = historique.pop()
                else:
                    print("Tu es déjà à la racine.")

            elif choix == "5":
                personne = racine
                historique.clear()

            elif choix == "0":
                print("Au revoir !")

            else:
                print("Choisis un numéro entre 0 et 5.")


if __name__ == "__main__":
    main()
