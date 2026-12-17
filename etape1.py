# Étape 1 — Fiche client

# 1. Déclare les variables du client
nom = "Durand"
prenom = "Alice"
solde = 350          # int : le DAB ne manipule que des euros entiers, et un float
                     # fait des erreurs d'arrondi (0.1 + 0.2 = 0.30000000000000004)
code_pin = "0420"    # str : int("0420") donnerait 420, on perdrait le zéro du début
est_bloque = False   # bool : la carte est bloquée ou non

# 2. Affiche la fiche
print(f"Client : {prenom} {nom}")
print(f"Solde : {solde:.2f} €")
print(f"Carte bloquée : {est_bloque}")

print(f"nom : {type(nom)}")
print(f"prenom : {type(prenom)}")
print(f"solde : {type(solde)}")
print(f"code_pin : {type(code_pin)}")
print(f"est_bloque : {type(est_bloque)}")

# 3. Demande un montant et affiche le nouveau solde
montant = input("Montant à ajouter : ")
montant = int(montant)      # input() renvoie toujours une chaîne : il faut convertir
solde = solde + montant
print(f"Nouveau solde : {solde:.2f} €")

# Tests :
#   50   -> le solde passe à 400.00 €
#   12.5 -> ValueError : int() refuse un texte à virgule (float() l'accepterait)
#   abc  -> ValueError : normal pour l'instant, corrigé à l'étape 3
