# Arbre généalogique en Python

Ce programme en console permet de construire un arbre généalogique en remontant les générations. On commence par une personne, puis on ajoute ses parents, ses grands-parents et ainsi de suite.

## Contexte

J’ai réalisé ce projet dans le cadre du TP GitHub de Culture numérique 3 à l’EPF. J’ai choisi l’arbre généalogique pour mettre en pratique les arbres binaires en Python et suivre les étapes du développement avec Git.

## Objectifs

- Représenter les liens de parenté à l’aide d’une classe Python.
- Parcourir l’arbre de façon récursive pour afficher les générations.
- Utiliser des branches Git pour développer la classe et le menu séparément, puis réunir les deux parties sur `main`.

## Fonctionnalités réalisées

Le premier prénom saisi devient la racine de l’arbre. Le menu indique ensuite la personne sélectionnée. Les options `1` et `2` changent selon les parents déjà renseignés.

| Touche | Action |
| --- | --- |
| `1` | Ajouter la mère ou la sélectionner si elle figure déjà dans l’arbre |
| `2` | Ajouter le père ou le sélectionner s’il figure déjà dans l’arbre |
| `3` | Afficher l’arbre complet depuis la racine |
| `4` | Revenir à la personne précédente |
| `5` | Revenir directement à la racine |
| `0` | Quitter le programme |

Le programme demande à nouveau le prénom si la saisie est vide. Les données restent en mémoire pendant la session et sont perdues à la fermeture du programme.

## Lancement

Python 3 suffit. Ouvrir un terminal dans le dossier qui contient les deux fichiers Python, puis exécuter la commande suivante.

```bash
python interface.py
```

**Problème connu dans la version `7cff016`** — Le lancement s’interrompt avec l’erreur `NameError: name 'main' is not defined`. Dans `interface.py`, il faut décaler tout le bloc `def main():` de quatre espaces vers la gauche pour placer cette fonction au même niveau que `afficher_menu()`.

## Exemple d’utilisation

Pour construire l’arbre d’Alex sur trois générations après cette correction, suivre ces étapes.

1. Saisir `Alex` au démarrage.
2. Choisir `1` et saisir `Marie`, puis choisir `2` et saisir `Jean`. Alex reste la personne sélectionnée.
3. Choisir de nouveau `1` pour sélectionner Marie.
4. Choisir `2` et saisir `Paul` pour ajouter le père de Marie.
5. Choisir `3` pour afficher l’arbre complet.

```text
Alex
    Marie
        Paul
    Jean
```

Chaque décalage de quatre espaces correspond à une génération. Paul apparaît sous Marie, un niveau plus loin. Jean est au même niveau que Marie, car tous deux sont les parents d’Alex.

## Technologies utilisées et organisation du projet

- **Python 3** — [arbre.py](arbre.py) définit la classe `arbre`. Chaque nœud contient un prénom dans `valeur`. La branche `gauche` correspond à la mère et la branche `droite` au père. La méthode `afficher()` parcourt ces branches récursivement.
- **Interface en console** — [interface.py](interface.py) gère les saisies et le menu. Une liste utilisée comme une pile mémorise le chemin parcouru pour revenir à la personne précédente.
- **Git et GitHub** — La branche `classe_arbre` regroupe le travail sur la classe et la branche `interface` celui sur le menu. L’[historique de la branche principale](https://github.com/Obanaisan20/arbre_genealogique/commits/main/) montre les étapes du développement et leur intégration dans `main`.
