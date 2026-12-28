class arbre:
    def __init__(self, personne,gauche=None, droite=None):
        self.valeur = personne
        self.gauche = gauche
        self.droite = droite

    def inserer(self, valeur):
        if valeur < self.valeur:
            if self.gauche is None:
                self.gauche = arbre(valeur)
            else:
                self.gauche.inserer(valeur)
        else:
            if self.droite is None:
                self.droite = arbre(valeur)
            else:
                self.droite.inserer(valeur)

    def afficher(self):
        if self.gauche:
            self.gauche.afficher()
        print(self.valeur)
        if self.droite:
            self.droite.afficher()