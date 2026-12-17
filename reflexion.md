# Réflexion — PyBank

## Étape 1 — Fiche client

**1. Les informations du client**
- nom, prénom : `str`
- solde : `int`
- code PIN : `str`
- carte bloquée : `bool`

**2. Le solde : `int` ou `float` ?**
`int`. En Python, `0.1 + 0.2` donne `0.30000000000000004` : un `float` n'est pas exact, et avec de l'argent on ne veut pas d'erreur.

**3. Le PIN `"0420"` : `int` ou `str` ?**
`str`. Avec `int()`, il devient `420` : on perd le zéro et le code est faux.

**4. Que renvoie `input()` ?**
Toujours un `str`, même si on tape un nombre.
- `"100" + 50` : erreur, on ne peut pas additionner un texte et un nombre.
- `"100" * 3` : donne `"100100100"`, le texte est répété 3 fois.

## Étape 2 — Dépôt et retrait

**1. Pseudo-code du retrait**

```
SI montant <= 0 ALORS "montant invalide"
SINON SI montant n'est pas un multiple de 10 ALORS "pas un multiple de 10"
SINON SI montant > solde ALORS "solde insuffisant"
SINON SI montant > 500 ALORS "plafond dépassé"
SINON solde = solde - montant
```

Il y a 4 erreurs possibles. On vérifie d'abord le montant, puis le compte.
L'ordre compte : pour 405 € avec un solde de 350 €, on affiche « pas un multiple de 10 ». Si on testait le solde en premier, on afficherait « solde insuffisant ».

**2. Tester un multiple de 10**
`montant % 10 == 0` : le reste de la division par 10 est nul.

**3. `=` / `==` et `and` / `or`**
- `=` donne une valeur, `==` compare deux valeurs.
- `and` : les deux conditions sont vraies. `or` : au moins une est vraie.

Retrait valide : `montant > 0 and montant % 10 == 0 and montant <= solde and montant <= 500`

**4. Sans `not`**
`montant <= 0 or montant > 500`

## Étape 3 — Code PIN et menu

**1. Les variables**
Un compteur `essais` qui commence à `0`, et un drapeau `code_ok` qui commence à `False`.

**2. Quand la boucle s'arrête**
Quand le code est bon, ou après 3 essais : `while essais < 3 and not code_ok:`

**3. Trace : faux, faux, bon**

| `essais` | `saisie` | `code_ok` |
|---|---|---|
| 1 | `"1111"` | `False` |
| 2 | `"2222"` | `False` |
| 3 | `"1234"` | `True` |

**4. `while` ou `break` ?**
La condition du `while` : on voit tout de suite, sur une seule ligne, quand la boucle s'arrête.

**5. Quelle boucle pour le menu ?**
`while`, car on ne sait pas combien de fois l'utilisateur va choisir une option.

**6. Éviter le plantage avec `abc`**

```
LIRE saisie
TANT QUE saisie n'est pas un nombre
    afficher "Saisie invalide"
    LIRE saisie
convertir saisie en entier
```

**7. Où placer le PIN ?**
Avant le menu. Le menu s'affiche seulement si le code est bon.

**`isdigit()` refuse les négatifs et les virgules : un problème ?**
Non, ces montants sont interdits de toute façon.

## Étape 4 — Rendu des billets

**1. 180 € à la main**
Je prends 3 billets de 50 €, il reste 30 €. Je prends 1 billet de 20 €, il reste 10 €. Je prends 1 billet de 10 €. Total : 5 billets.

**2. `//` et `%`**
- `180 // 50 = 3` : le nombre de billets de 50 €.
- `180 % 50 = 30` : ce qu'il reste à donner.

**3. Pourquoi commencer par le plus grand ?**
Pour donner moins de billets. En commençant par 10 €, il en faudrait 18 au lieu de 5.

**4. Pseudo-code et trace pour 270 €**

```
reste = montant
POUR chaque billet, du plus grand au plus petit
    nombre = reste // billet
    reste = reste % billet
    SI nombre > 0 ALORS afficher nombre x billet
```

| `billet` | `nombre` | `reste` |
|---|---|---|
| 50 | 5 | 20 |
| 20 | 1 | 0 |
| 10 | 0 | 0 |

**5. Billets de 50, 30 et 20 € pour 60 €**
Ma méthode prend 50 €, puis il reste 10 € : elle est bloquée. Pourtant 2 x 30 € marche, et c'est la meilleure solution.
Conclusion : l'algorithme glouton est rapide, mais il ne trouve pas toujours la solution, car il ne revient jamais en arrière.

**6. Relier une coupure à son stock**
Par l'index : `stock[i]` correspond à `coupures[i]`. `for billet in coupures` ne donne pas cet index, `range(len(coupures))` oui.

**7. Il faut 3 billets mais il n'en reste que 2**
On donne les 2, et on complète avec des billets plus petits :

```python
if nombre > stock[i]:
    nombre = stock[i]
```

**8. Retrait impossible**
À la fin, si `reste` n'est pas à 0, le retrait est impossible. On ne touche pas au stock, car aucun billet ne sort.

## Étape 5 — Historique et statistiques

**1. Pourquoi des retraits en négatif ?**
Il suffit de tout additionner pour avoir la variation du solde.

**2. Somme sans `sum()`**
Une variable `total` qui commence à `0`. On lui ajoute chaque opération.

**3. Maximum sans `max()`**
On commence avec le premier élément de la liste. Avec `0`, la liste `[-10, -40]` donnerait 0, un nombre qui n'est pas dans la liste.

**4. Compter les retraits et faire la moyenne**
On compte les opérations inférieures à 0. Moyenne = total retiré / nombre de retraits.

**5. Historique vide**
On affiche « Aucune opération ». Sinon `historique[0]` planterait, et la moyenne ferait une division par zéro.

**6. Les 3 dernières opérations**
`historique[-3:]`

## Étape 6 — Fonctions

**1. Les fonctions repérées**

| Fonction | Paramètres | Renvoie |
|---|---|---|
| `verifier_pin` | le bon code | `True` ou `False` |
| `saisir_montant` | aucun | un `int` |
| `deposer`, `retirer` | solde, montant | le nouveau solde |
| `rendre_billets` | montant, coupures, stock | une liste de nombres |
| `somme`, `maximum`, `minimum` | une liste | un nombre |
| `afficher_menu` | aucun | rien |

**2. `print` ou `return` ?**
`print` affiche, `return` donne le résultat au programme. Si `somme()` faisait seulement un `print`, on ne pourrait pas utiliser le total pour calculer la moyenne.

**3. La portée**
Une variable créée dans une fonction n'existe que dans cette fonction. L'afficher en dehors donne une erreur `NameError`.

**4. Pourquoi `retirer` renvoie le solde ?**
La fonction ne peut pas changer directement le solde de `main()`. Avec `solde = retirer(solde, 50)`, on voit clairement que le solde change.

## Étape 7 — Recherche et tri

**1. Nombre de comparaisons**
Au mieux 1 (trouvé tout de suite), au pire `n` (à la fin ou absent).

**2. Continuer après avoir trouvé ?**
Non, si on cherche une seule opération. `break` est plus court. Le drapeau `trouve` montre la condition d'arrêt dans le `while`.

**3. Afficher toutes les positions**
On parcourt toute la liste et on garde chaque position trouvée. C'est ce que fait mon programme.

**4. Tri à la main de 5, 1, 4, 2**

| Passage | Échanges | Résultat |
|---|---|---|
| 1 | 5↔1, 5↔4, 5↔2 | 1, 4, 2, 5 |
| 2 | 4↔2 | 1, 2, 4, 5 |
| 3 | aucun | 1, 2, 4, 5 |

**5. Échanger deux variables**
`a, b = b, a`

**6. Après un passage complet**
Le plus grand est à la fin. Il faut au maximum `n - 1` passages.

**7. Pourquoi s'arrêter une case plus tôt ?**
La dernière case est déjà bien placée, inutile de la revérifier.

**8. Pourquoi trier une copie ?**
Pour garder l'historique dans l'ordre des opérations.

**Bonus : arrêt anticipé**
Si un passage ne fait aucun échange, la liste est triée et on arrête. Sur une liste déjà triée, on fait 1 passage au lieu de `n - 1`, donc on en économise `n - 2`.

## Rendu sur Git

**1. Pourquoi un commit par étape ?**
Pour montrer la progression, et pour revenir en arrière si quelque chose casse.

**2. Un bon message de commit**
Il dit ce qui a été fait. `modif` n'explique rien, `Étape 4 : rendu des billets avec stock` est clair.

**3. Pourquoi exclure `__pycache__/` ?**
Python le recrée tout seul : il est inutile dans le dépôt.

## Bonus — Le vrai minimum de billets

`rendre_billets_minimum` teste toutes les combinaisons avec trois boucles imbriquées et garde celle qui a le moins de billets. Pour 60 € en billets de 50, 30 et 20 €, elle trouve bien 2 x 30 €.
