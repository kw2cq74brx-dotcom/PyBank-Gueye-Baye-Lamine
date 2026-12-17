# Étape 5 — Historique et statistiques (intégrés au menu de l'étape 3)
CODE_PIN = "1234"
ESSAIS_MAX = 3
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

solde = 350

# Dépôt en positif, retrait en négatif. Le solde de 350 € tient déjà compte de
# ces opérations d'exemple. Autres listes à tester : [-10, -40] et []
historique = [200, -50, -100, 300, -20]

# Code PIN
essais = 0
code_ok = False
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

# Menu
if code_ok:
    print("Bienvenue")
    choix = ""
    while choix != "0":
        print("1. Solde   2. Dépôt   3. Retrait   4. Historique   5. Statistiques   0. Quitter")
        choix = input("Choix : ")

        if choix == "1":
            print(f"Solde : {solde:.2f} €")

        elif choix == "2" or choix == "3":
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
                    historique.append(montant)
            elif montant % 10 != 0:
                print("Erreur : le montant n'est pas un multiple de 10")
            elif montant > solde:
                print("Erreur : solde insuffisant")
            elif montant > PLAFOND_RETRAIT:
                print(f"Erreur : plafond de retrait dépassé ({PLAFOND_RETRAIT} € maximum)")
            else:
                solde = solde - montant
                historique.append(-montant)
            print(f"Solde : {solde:.2f} €")

        elif choix == "4" or choix == "5":
            if len(historique) == 0:
                print("Aucune opération")

            elif choix == "4":
                # 1. Affichage numéroté
                for i in range(len(historique)):
                    print(f"{i + 1}. {historique[i]:+} €")   # :+ affiche toujours le signe

            else:
                # 2, 3 et 4. Un seul parcours suffit pour toutes les statistiques
                total = 0                        # accumulateur
                plus_grand = historique[0]       # jamais 0 : on part d'une vraie valeur
                plus_petit = historique[0]
                nb_retraits = 0                  # compteur
                total_retraits = 0
                for op in historique:
                    total = total + op
                    if op > plus_grand:
                        plus_grand = op
                    if op < plus_petit:
                        plus_petit = op
                    if op < 0:
                        nb_retraits = nb_retraits + 1
                        total_retraits = total_retraits - op   # op est négatif

                print(f"Total : {total:+} €")
                if plus_grand > 0:
                    print(f"Plus gros dépôt : {plus_grand} €")
                else:
                    print("Plus gros dépôt : aucun")
                if nb_retraits > 0:              # évite la division par zéro
                    print(f"Plus gros retrait : {-plus_petit} €")
                    print(f"Nombre de retraits : {nb_retraits}")
                    print(f"Montant moyen retiré : {total_retraits / nb_retraits:.2f} €")
                else:
                    print("Plus gros retrait : aucun")

                # 5. Les 3 dernières opérations
                print("3 dernières opérations :")
                for op in historique[-3:]:
                    print(f"  {op:+} €")

        elif choix != "0":
            print("Choix invalide")
    print("Au revoir")
else:
    print("Carte bloquée")
