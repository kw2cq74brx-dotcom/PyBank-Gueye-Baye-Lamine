# Étape 2 — Dépôt et retrait
solde = 350
PLAFOND_RETRAIT = 500   # en majuscules : convention pour une constante
PLAFOND_DEPOT = 2000

operation = input("Dépôt (D) ou retrait (R) ? ").upper()
montant = int(input("Montant : "))

if operation == "D":
    if montant <= 0:
        print("Erreur : montant invalide, il doit être positif")
    elif montant > PLAFOND_DEPOT:
        print(f"Erreur : plafond de dépôt dépassé ({PLAFOND_DEPOT} € maximum)")
    else:
        solde = solde + montant
elif operation == "R":
    # On utilise elif : un seul message s'affiche, celui de la première erreur
    if montant <= 0:
        print("Erreur : montant invalide, il doit être positif")
    elif montant % 10 != 0:
        print("Erreur : le montant n'est pas un multiple de 10")
    elif montant > solde:
        print("Erreur : solde insuffisant")
    elif montant > PLAFOND_RETRAIT:
        print(f"Erreur : plafond de retrait dépassé ({PLAFOND_RETRAIT} € maximum)")
    else:
        solde = solde - montant
else:
    print("Opération inconnue")

print(f"Solde : {solde:.2f} €")
