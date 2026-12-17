# Réflexion — PyBank

Réponses aux questions « Réfléchis d'abord », étape par étape.

## Étape 1 — Fiche client

**1. De quelles informations une banque a-t-elle besoin ?**

| Information | Type | Pourquoi |
|---|---|---|
| nom, prénom | `str` | du texte |
| solde | `int` | des euros entiers (voir question 2) |
| code PIN | `str` | une suite de chiffres, pas une quantité (voir question 3) |
| carte bloquée | `bool` | seulement deux états possibles |

**2. Le solde : `int` ou `float` ?**
`0.1 + 0.2` affiche `0.30000000000000004`. Un `float` est donc une valeur approchée, et sur de l'argent les petites erreurs finissent par s'additionner. Comme le distributeur ne donne que des billets, je choisis `int`. S'il fallait gérer les centimes, je stockerais le solde en centimes, toujours avec un `int`.

**3. Le code PIN `"0420"` : `int` ou `str` ?**
`str`. `int("0420")` donne `420` : le zéro du début disparaît et le code n'a plus que 3 chiffres. De plus, on ne fait jamais de calcul avec un PIN.

**4. Que renvoie `input()` ?**
Toujours un `str`, même si on tape un nombre, car le clavier envoie des caractères.
- `"100" + 50` provoque une `TypeError` : Python ne sait pas additionner un texte et un nombre.
- `"100" * 3` donne `"100100100"` : le texte est répété trois fois, sans erreur. C'est plus dangereux, car on ne voit pas le problème.

**Test avec `12.5`** : le programme plante, car `int()` refuse un texte à virgule. Avec `float()`, cela fonctionnerait.

**Exemple W3Schools adapté** : `price = 59` puis `f"The price is {price:.2f} dollars"` (String Formatting) devient `f"Solde : {solde:.2f} €"`. J'y ajoute la conversion `int("3")` de la page Casting, appliquée à une vraie saisie.
