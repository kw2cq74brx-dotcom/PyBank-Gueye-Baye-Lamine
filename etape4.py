# Étape 4 — Rendu des billets
coupures = [50, 20, 10]   # de la plus grande à la plus petite
stock = [2, 5, 20]        # stock[i] = nombre de billets de valeur coupures[i]

saisie = input("Montant à retirer : ")
while not (saisie.isdigit() and saisie.isascii()):
    print("Saisie invalide, tape un nombre entier")
    saisie = input("Montant à retirer : ")
montant = int(saisie)

# Étape 4A — Algorithme glouton, stock illimité
print("--- Stock illimité ---")
reste = montant
total = 0
for billet in coupures:
    nombre = reste // billet      # combien de billets entiers tiennent dans le reste
    reste = reste % billet        # ce qu'il reste à distribuer
    total = total + nombre * billet
    if nombre > 0:
        print(f"{nombre} x {billet} €")

# Vérification : on recalcule le total distribué et on le compare au montant
if total == montant:
    print(f"Vérification : {total} € distribués, c'est correct")
else:
    print(f"Retrait impossible : il manque {montant - total} €")

# Étape 4B — Avec le stock du DAB
print(f"--- Stock {stock} ---")
reste = montant
billets = []                      # nombre de billets à donner pour chaque coupure
for i in range(len(coupures)):
    nombre = reste // coupures[i]
    if nombre > stock[i]:         # « minimum » écrit avec un if
        nombre = stock[i]
    billets.append(nombre)
    reste = reste - nombre * coupures[i]   # pas % : on a pu donner moins de billets

# On ne touche au stock qu'une fois certain que le retrait est possible
if reste == 0:
    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]
        if billets[i] > 0:
            print(f"{billets[i]} x {coupures[i]} €")
else:
    print("Retrait impossible, stock inchangé")
print(f"Stock : {stock}")
