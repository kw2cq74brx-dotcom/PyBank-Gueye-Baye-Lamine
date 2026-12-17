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

## Étape 3 — Code PIN et menu

### Partie A — Le code PIN

**1. Quelles variables ?**
Un compteur `essais`, qui part de `0`, et un drapeau `code_ok`, qui part de `False`.

**2. Quand la boucle s'arrête-t-elle ?**
Quand le code est bon, ou quand les 3 essais sont utilisés. La boucle continue donc tant qu'aucune des deux situations n'est arrivée : `while essais < 3 and not code_ok:`

**3. Trace pour : faux, faux, bon**

| Tour | `saisie` | `essais` | `code_ok` | Message |
|---|---|---|---|---|
| départ | — | 0 | `False` | — |
| 1 | `"1111"` | 1 | `False` | 2 essais restants |
| 2 | `"2222"` | 2 | `False` | 1 essai restant |
| 3 | `"1234"` | 3 | `True` | Bienvenue |

Après le tour 3, `essais` vaut 3 alors que le code est bon. Il faut donc tester `code_ok`, et non `essais`, pour savoir si la carte est bloquée.

**4. Condition du `while` ou `break` ?**
La condition du `while` est plus lisible ici : les deux raisons de s'arrêter sont écrites sur une seule ligne. Avec `break`, il faudrait lire tout le corps de la boucle pour les trouver.

### Partie B — Le menu

**5. Quelle boucle si on ne connaît pas le nombre de tours ?**
Une boucle `while` : elle dépend d'une condition. La boucle `for` sert plutôt quand on parcourt une liste ou qu'on connaît le nombre de tours.

**6. Éviter le plantage avec `abc`**

```
LIRE saisie
TANT QUE saisie n'est pas un nombre
    afficher "Saisie invalide"
    LIRE saisie
montant = conversion de saisie en entier
```

On convertit seulement **après** la vérification.

**7. Où placer le PIN ?**
Avant le menu, et le menu va dans le `if code_ok:`. Si la carte est bloquée, le programme ne passe jamais par le menu.

**`isdigit()` refuse les nombres négatifs et à virgule : est-ce un problème ?**
Non, car ces montants sont de toute façon interdits : un montant doit être positif et entier.

**Exemple W3Schools adapté** : la boucle `i = 1 / while i < 6: / i += 1` (While Loops) devient le compteur d'essais, avec une deuxième condition. La page sur `isdigit()` montre aussi que `"²"` est accepté, alors que `int("²")` plante. J'ai donc ajouté `isascii()`, qui n'accepte que les caractères simples.

## Étape 4 — Rendu des billets

### Partie A — L'algorithme glouton

**1. 180 € à la main**
Je prends le plus possible de billets de 50 € : 3, soit 150 €. Il reste 30 €. Je prends le plus possible de billets de 20 € : 1. Il reste 10 €. Je prends 1 billet de 10 €. Il reste 0 €. Total : 5 billets.

**2. `180 // 50` et `180 % 50`**
- `180 // 50 = 3` : le nombre de billets de 50 € à donner.
- `180 % 50 = 30` : ce qu'il reste à distribuer ensuite.

**3. Pourquoi du plus grand au plus petit ?**
Un grand billet remplace plusieurs petits, donc on en donne moins. Dans l'autre sens, les billets de 10 € suffiraient à tout payer : 180 € donneraient 18 billets au lieu de 5.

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
| départ | — | 270 |
| 50 | 5 | 20 |
| 20 | 1 | 0 |
| 10 | 0 | 0 |

**5. Billets de 50, 30 et 20 € pour un retrait de 60 €**
Ma méthode prend 1 × 50 €, il reste 10 €, et aucun billet ne convient : elle ne trouve **pas** de solution. Pourtant 2 × 30 € fonctionne, et c'est la meilleure (3 × 20 € marche aussi, mais avec un billet de plus).

Conclusion : un algorithme glouton fait le meilleur choix à chaque instant et ne revient jamais en arrière. Il est rapide, mais il ne donne pas toujours la meilleure solution, ni même une solution. Avec 50, 20 et 10 € et un stock illimité, il fonctionne bien.

### Partie B — Le stock de billets

**6. Relier une coupure à son stock**
Par leur position : `stock[i]` est le nombre de billets de valeur `coupures[i]`. `for billet in coupures` donne seulement la valeur du billet, pas sa position. `for i in range(len(coupures))` donne l'index `i`, qui permet de lire les deux listes.

**7. Il faut 3 billets de 50 € mais il n'en reste que 2**
L'algorithme en donne 2 et continue avec les coupures plus petites :

```python
if nombre > stock[i]:
    nombre = stock[i]
```

Le reste se calcule alors avec `reste - nombre * coupures[i]`. Le modulo serait faux, car il suppose qu'on a donné tous les billets demandés.

**8. Comment savoir que le retrait est impossible ?**
Si `reste` n'est pas égal à 0 à la fin. Dans ce cas, il ne faut **pas** toucher au stock, puisqu'aucun billet ne sort. Je note donc d'abord les billets dans une liste, et je mets le stock à jour seulement si `reste == 0`.

**Exemple W3Schools adapté** : `for i in range(len(thislist)): print(thislist[i])` (Loop Lists) parcourt une seule liste. Ici, le même index parcourt deux listes en parallèle.

## Étape 5 — Historique et statistiques

**1. Pourquoi stocker les retraits en négatif ?**
Le signe indique le type d'opération, donc une seule liste suffit. La variation du solde devient une simple addition de tous les nombres : `200 - 50 - 100 + 300 - 20 = +330`.

**2. Somme sans `sum()`**
Il faut une variable `total`, créée avant la boucle avec la valeur `0`, car ajouter 0 ne change rien au résultat. C'est l'accumulateur : à chaque tour, `total = total + op`.

**3. Maximum sans `max()`**
Avec `0`, la liste `[-10, -40]` donnerait un maximum de `0`, un nombre qui n'est même pas dans la liste. La valeur toujours correcte est le **premier élément**, `historique[0]` : il fait partie de la liste, et la boucle le remplace si elle trouve plus grand.

Si le maximum est négatif, il n'y a eu aucun dépôt : le programme affiche « aucun ».

**4. Compter les retraits et calculer la moyenne**
Un compteur augmente de 1 uniquement si `op < 0`. Un accumulateur additionne les montants retirés. La moyenne est le total retiré divisé par le nombre de retraits : `170 / 3 = 56.67`.

**5. Et si l'historique est vide ?**
Le programme affiche « Aucune opération ». Sans cette vérification, `historique[0]` planterait (`IndexError`). La division de la moyenne planterait aussi (`ZeroDivisionError`). Cette dernière erreur peut arriver même avec un historique rempli, s'il ne contient que des dépôts : je la teste donc à part.

**6. Les 3 dernières opérations**
Avec une tranche : `historique[-3:]`. S'il y a moins de 3 opérations, Python les renvoie toutes, sans erreur.

**Exemple W3Schools adapté** : `thislist.append("orange")` (Add List Items) devient `historique.append(-montant)`, et seulement si l'opération est acceptée.

## Étape 6 — Découper en fonctions

**1. Les blocs repérés**

| Bloc | Fonction | Paramètres | Renvoie |
|---|---|---|---|
| boucle du PIN | `verifier_pin` | le bon code | `True` ou `False` |
| saisie répétée | `saisir_montant` | aucun | un `int` |
| règles du dépôt | `deposer` | solde, montant | le nouveau solde |
| règles du retrait | `retirer` | solde, montant | le nouveau solde |
| calcul des billets | `rendre_billets` | montant, coupures, stock | une liste, vide si impossible |
| accumulateur | `somme` | une liste | un nombre |
| plus grand, plus petit | `maximum`, `minimum` | une liste non vide | un nombre |
| affichage du menu | `afficher_menu` | aucun | rien |

J'ai ajouté quelques fonctions pour que `main()` reste sous 30 lignes : `distribuer_billets`, `effectuer_retrait`, `traiter_operation`, `afficher_operations` et `afficher_statistiques`.

**2. `print` ou `return` ?**
`print` montre une valeur à l'écran, `return` la donne au programme, qui peut la réutiliser. Si `somme()` affichait le total sans le renvoyer, elle renverrait `None`, et `somme(retraits) / len(retraits)` planterait. Chaque calcul de moyenne afficherait aussi un nombre inutile à l'écran.

**3. Variable créée dans une fonction**

```python
def test():
    x = 10
test()
print(x)   # NameError: name 'x' is not defined
```

La **portée** de `x` est limitée à la fonction : la variable existe pendant l'appel, puis disparaît. Pour récupérer sa valeur, il faut un `return`.

**4. Pourquoi `retirer` renvoie-t-elle le nouveau solde ?**
Le `solde` de la fonction est une variable locale : la modifier ne change pas celui de `main()`. Avec `solde = retirer(solde, 50)`, on voit clairement où le solde change. La fonction se teste aussi toute seule : `retirer(100, 50)` doit donner `50`.

Les listes se comportent autrement : `stock[i] = ...` et `historique.append(...)` modifient la liste d'origine, même depuis une fonction. C'est pourquoi `rendre_billets` ne touche pas au stock, et qu'une fonction séparée s'en charge.

**Exemple W3Schools adapté** : `fahrenheit_to_celsius(fahrenheit)` (Functions) calcule et renvoie sans rien afficher. J'ai suivi ce modèle pour `somme`, `maximum` et `minimum`. La page Scope montre aussi `global` ; je ne l'utilise pas, car les paramètres et `return` sont plus clairs.

## Étape 7 — Recherche, tri et démo

### Partie A — Recherche séquentielle

**1. Combien de comparaisons pour n éléments ?**
Au pire `n` : le montant est en dernière position ou absent. Au mieux `1` : il est en première position.

**2. Faut-il continuer après avoir trouvé ?**
Non, si on veut seulement savoir si le montant existe. Deux façons de s'arrêter :
- `break` dans un `for` : court et facile à lire ;
- un drapeau `trouve` dans un `while i < len(liste) and not trouve` : la condition d'arrêt est visible tout de suite, mais il faut gérer `i` soi-même.

**3. Afficher toutes les positions**
On ne s'arrête pas : on parcourt toute la liste et on ajoute chaque position trouvée dans une liste `positions`. C'est le choix de mon programme. Il fait donc toujours le tour complet des `n` éléments. Si `positions` est vide à la fin, le montant est absent.

La saisie est toujours positive : le programme cherche donc le montant en dépôt (`50`) et en retrait (`-50`).

### Partie B — Tri à bulles

**4. Tri à la main de 5, 1, 4, 2**

| Passage | Échanges | Résultat |
|---|---|---|
| 1 | 5↔1, 5↔4, 5↔2 | 1, 4, 2, 5 |
| 2 | 4↔2 | 1, 2, 4, 5 |
| 3 | aucun | 1, 2, 4, 5 |

**5. Échanger deux variables**
`a, b = b, a`. Sans cette écriture, il faut une variable temporaire : `temp = a`, `a = b`, `b = temp`. Écrire seulement `a = b` puis `b = a` ferait perdre la valeur de `a`.

**6. Où est le plus grand après un passage ?**
À la fin de la liste : il gagne toutes ses comparaisons et avance à chaque échange. Il faut au maximum `n - 1` passages : quand `n - 1` éléments sont bien placés, le dernier l'est aussi.

**7. Pourquoi s'arrêter une case plus tôt ?**
Parce que la dernière case contient déjà le bon élément. Après `i` passages, les `i` dernières cases sont triées, d'où `range(n - 1 - i)`.

**8. Pourquoi trier une copie ?**
L'historique est dans l'ordre des opérations. Le trier directement ferait perdre cet ordre, et « les 3 dernières opérations » n'aurait plus de sens. Attention : `tab = liste` ne crée pas de copie, les deux noms désignent la même liste. Il faut `liste.copy()`.

**Bonus : arrêt anticipé**
Un drapeau `echange` repasse à `False` au début de chaque passage. S'il est toujours à `False` à la fin, la liste est triée et on s'arrête. Sur une liste déjà triée, on fait 1 passage au lieu de `n - 1` : on en économise `n - 2`, soit 2 pour une liste de 4 éléments.

**Exemple W3Schools adapté** : `mylist = thislist.copy()` (Copy Lists) protège l'historique d'origine avant le tri, et les boucles imbriquées (For Loops) servent à comparer les voisins.

## Rendu du projet sur Git

**1. Pourquoi un commit par étape ?**
On peut revenir à une version qui marchait si une étape casse le programme. L'historique montre au formateur la progression du projet et ce que chaque étape a changé.

**2. Qu'est-ce qu'un bon message de commit ?**
Un message qui dit ce qui a été fait, sans avoir à ouvrir les fichiers. `modif` n'apprend rien. `Étape 4 : rendu des billets avec stock` donne l'étape et le contenu.

**3. Pourquoi ne pas mettre `__pycache__/` dans le dépôt ?**
Python crée ce dossier automatiquement et peut le recréer à tout moment. Il dépend de la version de Python et encombre l'historique. Le fichier `.gitignore` l'exclut.

## Bonus — Rendu avec le minimum de billets

La question 5 de l'étape 4 montre que le glouton peut échouer. `rendre_billets_minimum` utilise trois boucles imbriquées pour tester toutes les combinaisons possibles avec le stock, et garde celle qui a le moins de billets. Pour 60 € en billets de 50, 30 et 20 €, elle trouve bien 2 × 30 €.

Elle sert aussi avec les billets normaux. S'il reste 1 billet de 50 €, 3 de 20 € et aucun de 10 €, un retrait de 60 € échoue avec le glouton (50 €, puis il manque 10 €), alors que 3 × 20 € est possible. Dans `pybank.py`, le programme essaie donc le glouton, qui est rapide, puis toutes les combinaisons si le glouton échoue.
