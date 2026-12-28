class arbre:

    def __init__(self, personne, gauche=None, droite=None):
        self.valeur = personne
        self.gauche = gauche
        self.droite = droite

    def inserer(self, valeur, parent):

        if parent == "mere":
            if self.gauche is None:
                self.gauche = arbre(valeur)
            else:
                print("La mère existe déjà")

        elif parent == "pere":
            if self.droite is None:
                self.droite = arbre(valeur)
            else:
                print("Le père existe déjà")

        else:
            print("Parent incorrect")

    def afficher(self, niveau=0):

        print("    " * niveau + self.valeur)

        if self.gauche:
            self.gauche.afficher(niveau + 1)

        if self.droite:
            self.droite.afficher(niveau + 1)