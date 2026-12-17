# Étape 3 — Code PIN et menu
CODE_PIN = "1234"
ESSAIS_MAX = 3
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

solde = 350

# Étape 3A — Code PIN
essais = 0          # compteur
code_ok = False     # drapeau

while essais < ESSAIS_MAX and not code_ok:
    saisie = input("Code PIN : ")
    essais = essais + 1
    if saisie == CODE_PIN:
        code_ok = True
    else:
        restants = ESSAIS_MAX - essais
        if restants > 1:
            print(f"Code faux, {restants} essais restants")
        elif restants == 1:
            print("Code faux, 1 essai restant")

# Étape 3B — Menu (placé dans le if : il ne s'affiche jamais si la carte est bloquée)
if code_ok:
    print("Bienvenue")
    choix = ""
    while choix != "0":
        print("1. Solde   2. Dépôt   3. Retrait   0. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2" or choix == "3":
            # On redemande tant que la saisie n'est pas un nombre entier.
            # isascii() complète isdigit(), qui accepte aussi "²" (int("²") planterait).
            saisie = input("Montant : ")
            while not (saisie.isdigit() and saisie.isascii()):
                print("Saisie invalide, tape un nombre entier")
                saisie = input("Montant : ")
            montant = int(saisie)

            if montant <= 0:
                print("Erreur : montant invalide, il doit être positif")
            elif choix == "2":
                if montant > PLAFOND_DEPOT:
                    print(f"Erreur : plafond de dépôt dépassé ({PLAFOND_DEPOT} € maximum)")
                else:
                    solde = solde + montant
            elif montant % 10 != 0:
                print("Erreur : le montant n'est pas un multiple de 10")
            elif montant > solde:
                print("Erreur : solde insuffisant")
            elif montant > PLAFOND_RETRAIT:
                print(f"Erreur : plafond de retrait dépassé ({PLAFOND_RETRAIT} € maximum)")
            else:
                solde = solde - montant
            print(f"Solde : {solde:.2f} €")

        elif choix != "0":
            print("Choix invalide")
    print("Au revoir")
else:
    print("Carte bloquée")
