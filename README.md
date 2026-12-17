# PyBank — Distributeur de billets en Python

- **Nom** : GUEYE
- **Prénom** : Baye Lamine
- **Classe** : BTS SIO 2e année (Services informatiques aux organisations)

PyBank simule un distributeur de billets dans la console. Il n'utilise que les bases de Python : variables, conditions, boucles, listes et fonctions.

## Lancer le programme

Il faut Python 3.10 ou plus, sans rien d'autre à installer.

```
python pybank.py
```

Sur Mac ou Linux, la commande peut être `python3 pybank.py`. Le code PIN est **1234**. Le solde de départ est de 350 €, et le distributeur contient 2 billets de 50 €, 5 de 20 € et 20 de 10 €.

## Fonctionnalités

- Code PIN avec 3 essais maximum, puis carte bloquée
- Solde, dépôt (2 000 € maximum) et retrait (multiple de 10, 500 € maximum)
- Retrait avec le moins de billets possible, selon le stock
- Historique et statistiques : total, plus gros dépôt, plus gros retrait, moyenne, 3 dernières opérations
- Recherche d'un montant dans l'historique et historique trié
- Affichage en couleurs avec cadres (mettre `COULEURS = False` en haut de `pybank.py` si le terminal ne gère pas les couleurs)
- Saisies protégées : le programme ne plante pas si on tape du texte

Les fonctions `sum()`, `max()`, `min()`, `sort()` et `sorted()` ne sont pas utilisées : leurs algorithmes sont écrits à la main.

## Bonus faits

1. **Tri à bulles optimisé** : il s'arrête dès qu'un passage ne fait aucun échange (`tri_bulles`).
2. **Rendu avec le vrai minimum de billets** : toutes les combinaisons sont testées avec des boucles imbriquées (`rendre_billets_minimum`). L'exemple avec des billets de 50, 30 et 20 € se trouve dans `tester_fonctions()`.

## Fichiers

| Fichier | Contenu |
|---|---|
| `etape1.py` | Fiche client |
| `etape2.py` | Dépôt et retrait |
| `etape3.py` | Code PIN et menu |
| `etape4.py` | Rendu des billets |
| `etape5.py` | Historique et statistiques |
| `etape6.py` | Découpage en fonctions |
| `etape7.py` | Recherche et tri |
| `pybank.py` | Version finale complète |
| `reflexion.md` | Réponses aux questions « Réfléchis d'abord » |

## Tester les fonctions

À la fin de `etape6.py`, `etape7.py` et `pybank.py`, enlever le premier `#` devant `tester_fonctions()`. Chaque résultat s'affiche à côté du résultat attendu.
