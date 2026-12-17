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

## Étape 2 — Dépôt et retrait

**1. Pseudo-code du retrait**

```
SI montant <= 0 ALORS afficher "montant invalide"
SINON SI montant n'est pas un multiple de 10 ALORS afficher "pas un multiple de 10"
SINON SI montant > solde ALORS afficher "solde insuffisant"
SINON SI montant > 500 ALORS afficher "plafond dépassé"
SINON solde = solde - montant
```

Il y a 4 cas d'erreur. Je vérifie d'abord que le montant a un sens (positif, multiple de 10), puis je le compare au compte (solde, plafond).

L'ordre change le message. Avec un solde de 350 € et un retrait de 405 €, deux règles sont violées :
- multiple de 10 testé en premier : « pas un multiple de 10 » ;
- solde testé en premier : « solde insuffisant ».

**2. Tester un multiple de 10 avec un seul opérateur**
Avec le modulo : `montant % 10 == 0`. Le reste de la division par 10 doit être nul.

**3. `=` ou `==` ? `and` ou `or` ?**
- `=` donne une valeur à une variable ; `==` compare deux valeurs et renvoie `True` ou `False`.
- `and` est vrai si **les deux** conditions sont vraies ; `or` est vrai si **au moins une** l'est.

Retrait valide en une ligne :

```python
montant > 0 and montant % 10 == 0 and montant <= solde and montant <= 500
```

**4. `not (montant > 0 and montant <= 500)` sans `not`**
`montant <= 0 or montant > 500`. Chaque comparaison est inversée et le `and` devient un `or`.

**Exemple W3Schools adapté** : `if number > 0: print("The number is positive")` (If…Else) ne teste qu'un cas. Je l'ai complété avec une chaîne de `elif`, pour avoir un seul message précis par erreur.
