# PyBank — Distributeur de billets (version finale)
# Lancer avec : python pybank.py      Code PIN : 1234
CODE_PIN = "1234"
ESSAIS_MAX = 3
PLAFOND_RETRAIT = 500
PLAFOND_DEPOT = 2000

# Affichage : mettre COULEURS à False si le terminal affiche des signes comme "[92m"
COULEURS = True
LARGEUR = 44            # largeur intérieure des cadres
ROUGE = "\033[91m"      # codes ANSI : le terminal change de couleur quand il les lit
VERT = "\033[92m"
BLEU = "\033[96m"
GRAS = "\033[1m"
NORMAL = "\033[0m"


# --- Saisies ---

def verifier_pin(code_attendu):
    """Renvoie True si le bon code est tapé en 3 essais maximum, sinon False."""
    print()
    print("  Pour accéder à votre compte, entrez votre code PIN.")
    print(f"  Vous avez {ESSAIS_MAX} essais maximum.")
    print()
    essais = 0
    code_ok = False
    while essais < ESSAIS_MAX and not code_ok:
        saisie = input("  Code PIN : ")
        essais = essais + 1
        if saisie == code_attendu:
            code_ok = True
        else:
            restants = ESSAIS_MAX - essais
            if restants > 1:
                afficher_erreur(f"Code faux, {restants} essais restants")
            elif restants == 1:
                afficher_erreur("Code faux, 1 essai restant")
    return code_ok


def saisir_montant():
    """Redemande tant que la saisie n'est pas un nombre, puis renvoie un int."""
    saisie = input("  Montant : ")
    # isascii() complète isdigit(), qui accepte aussi "²" (int("²") planterait)
    while not (saisie.isdigit() and saisie.isascii()):
        afficher_erreur("Saisie invalide, tape un nombre entier")
        saisie = input("  Montant : ")
    return int(saisie)


# --- Opérations sur le compte ---

def deposer(solde, montant):
    """Renvoie le nouveau solde, ou le solde inchangé si le dépôt est refusé."""
    if montant <= 0:
        afficher_erreur("Erreur : montant invalide, il doit être positif")
    elif montant > PLAFOND_DEPOT:
        afficher_erreur(f"Erreur : plafond de dépôt dépassé ({PLAFOND_DEPOT} € maximum)")
    else:
        solde = solde + montant
    return solde


def retirer(solde, montant):
    """Renvoie le nouveau solde, ou le solde inchangé si le retrait est refusé."""
    if montant <= 0:
        afficher_erreur("Erreur : montant invalide, il doit être positif")
    elif montant % 10 != 0:
        afficher_erreur("Erreur : le montant n'est pas un multiple de 10")
    elif montant > solde:
        afficher_erreur("Erreur : solde insuffisant")
    elif montant > PLAFOND_RETRAIT:
        afficher_erreur(f"Erreur : plafond de retrait dépassé ({PLAFOND_RETRAIT} € maximum)")
    else:
        solde = solde - montant
    return solde


def rendre_billets(montant, coupures, stock):
    """Renvoie le nombre de billets par coupure, ou [] si c'est impossible.
    Ne modifie pas le stock."""
    reste = montant
    billets = []
    for i in range(len(coupures)):
        nombre = reste // coupures[i]
        if nombre > stock[i]:
            nombre = stock[i]
        billets.append(nombre)
        reste = reste - nombre * coupures[i]
    if reste != 0:
        return []
    return billets


def rendre_billets_minimum(montant, coupures, stock):
    """Bonus : teste toutes les combinaisons de 3 coupures et renvoie celle qui
    utilise le moins de billets, ou [] si aucune ne convient."""
    meilleure = []
    for a in range(stock[0] + 1):
        for b in range(stock[1] + 1):
            for c in range(stock[2] + 1):
                total = a * coupures[0] + b * coupures[1] + c * coupures[2]
                if total == montant:
                    if len(meilleure) == 0 or a + b + c < somme(meilleure):
                        meilleure = [a, b, c]
    return meilleure


def distribuer_billets(billets, coupures, stock):
    """Affiche les billets donnés et les enlève du stock."""
    for i in range(len(coupures)):
        stock[i] = stock[i] - billets[i]
        if billets[i] > 0:
            print(f"    {billets[i]} x {coupures[i]} €")


def effectuer_retrait(solde, montant, coupures, stock):
    """Vérifie les règles puis le stock. Renvoie le solde, inchangé si refus."""
    nouveau_solde = retirer(solde, montant)
    if nouveau_solde == solde:        # refusé : retirer() a déjà affiché l'erreur
        return solde
    billets = rendre_billets(montant, coupures, stock)
    if len(billets) == 0:             # le glouton a pu rater une solution : on les teste toutes
        billets = rendre_billets_minimum(montant, coupures, stock)
    if len(billets) == 0:
        afficher_erreur("Retrait impossible : pas assez de billets dans le distributeur")
        return solde
    distribuer_billets(billets, coupures, stock)
    return nouveau_solde


def traiter_operation(choix, solde, historique, coupures, stock):
    """Fait un dépôt (2) ou un retrait (3), le note et renvoie le solde."""
    montant = saisir_montant()
    if choix == "2":
        nouveau_solde = deposer(solde, montant)
    else:
        nouveau_solde = effectuer_retrait(solde, montant, coupures, stock)
    if nouveau_solde != solde:        # opération acceptée
        historique.append(nouveau_solde - solde)   # + pour un dépôt, - pour un retrait
    afficher_solde(nouveau_solde)
    return nouveau_solde


# --- Calculs sur les listes (sans sum, max ni min) ---

def somme(liste):
    total = 0
    for valeur in liste:
        total = total + valeur
    return total


def maximum(liste):
    """La liste ne doit pas être vide."""
    plus_grand = liste[0]
    for valeur in liste:
        if valeur > plus_grand:
            plus_grand = valeur
    return plus_grand


def minimum(liste):
    """La liste ne doit pas être vide."""
    plus_petit = liste[0]
    for valeur in liste:
        if valeur < plus_petit:
            plus_petit = valeur
    return plus_petit


# --- Recherche séquentielle ---

def rechercher(liste, montant):
    """Renvoie toutes les positions (à partir de 1) des opérations de ce montant,
    dépôt ou retrait. Renvoie [] si le montant est absent."""
    positions = []
    for i in range(len(liste)):
        if liste[i] == montant or liste[i] == -montant:
            positions.append(i + 1)
    return positions       # pas de break : on veut toutes les positions


# --- Tri à bulles ---

def tri_bulles(liste):
    """Renvoie une copie triée du plus petit au plus grand."""
    tab = liste.copy()
    n = len(tab)
    for i in range(n - 1):
        echange = False                     # bonus : drapeau d'arrêt anticipé
        for j in range(n - 1 - i):          # les i derniers sont déjà à leur place
            if tab[j] > tab[j + 1]:
                tab[j], tab[j + 1] = tab[j + 1], tab[j]
                echange = True
        if not echange:                     # aucun échange : la liste est triée
            break
    return tab


# --- Affichages ---

def colorer(texte, couleur):
    """Renvoie le texte entouré des codes de couleur."""
    if COULEURS:
        return couleur + texte + NORMAL
    return texte


def afficher_erreur(message):
    print(colorer(f"  ✗ {message}", ROUGE))


def afficher_succes(message):
    print(colorer(f"  ✓ {message}", VERT))


def afficher_solde(solde):
    print(colorer(f"  Solde : {solde:.2f} €", GRAS))


def afficher_cadre(lignes):
    """Affiche une liste de textes dans un cadre."""
    print()
    print(colorer("╭" + "─" * LARGEUR + "╮", BLEU))
    for ligne in lignes:
        # ljust() complète avec des espaces pour aligner le bord droit
        print(colorer("│", BLEU) + ligne.ljust(LARGEUR) + colorer("│", BLEU))
    print(colorer("╰" + "─" * LARGEUR + "╯", BLEU))


def afficher_titre():
    afficher_cadre(["P Y B A N K".center(LARGEUR), "Distributeur de billets".center(LARGEUR)])


def afficher_menu():
    afficher_cadre([
        "  1. Solde            5. Statistiques",
        "  2. Dépôt            6. Rechercher",
        "  3. Retrait          7. Historique trié",
        "  4. Historique       0. Quitter",
    ])


def afficher_montant(debut, montant):
    """Affiche une opération : dépôt en vert, retrait en rouge."""
    couleur = VERT
    if montant < 0:
        couleur = ROUGE
    print(debut + colorer(f"{montant:>+6} €", couleur))


def afficher_operations(liste):
    if len(liste) == 0:
        print("  Aucune opération")
    for i in range(len(liste)):
        afficher_montant(f"  {i + 1:>2}. ", liste[i])


def afficher_recherche(historique):
    montant = saisir_montant()
    positions = rechercher(historique, montant)
    if len(positions) == 0:
        print(f"  Aucune opération de {montant} €")
    for position in positions:
        afficher_montant(f"  Trouvé en position {position} : ", historique[position - 1])


def afficher_statistiques(historique):
    if len(historique) == 0:
        print("  Aucune opération")
        return

    print(f"  Total                : {somme(historique):+} €")
    if maximum(historique) > 0:
        print(f"  Plus gros dépôt      : {maximum(historique)} €")
    else:
        print("  Plus gros dépôt      : aucun")

    retraits = []
    for op in historique:
        if op < 0:
            retraits.append(op)
    if len(retraits) > 0:             # évite la division par zéro
        print(f"  Plus gros retrait    : {-minimum(retraits)} €")
        print(f"  Nombre de retraits   : {len(retraits)}")
        print(f"  Montant moyen retiré : {-somme(retraits) / len(retraits):.2f} €")
    else:
        print("  Plus gros retrait    : aucun")

    print("  3 dernières opérations :")
    for op in historique[-3:]:
        afficher_montant("    ", op)


# --- Tests de chaque fonction seule ---

def tester_fonctions():
    print(somme([1, 2, 3]), "attendu : 6")
    print(somme([]), "attendu : 0")
    print(maximum([-5, -2, -9]), "attendu : -2")
    print(minimum([-5, -2, -9]), "attendu : -9")
    print(retirer(100, 50), "attendu : 50")
    print(retirer(100, 200), "attendu : 100 et un message d'erreur")
    print(rendre_billets(180, [50, 20, 10], [2, 5, 20]), "attendu : [2, 4, 0]")
    print(rendre_billets(500, [50, 20, 10], [2, 5, 20]), "attendu : []")
    print(rendre_billets(60, [50, 30, 20], [9, 9, 9]), "attendu : [] (échec du glouton)")
    print(rendre_billets_minimum(60, [50, 30, 20], [9, 9, 9]), "attendu : [0, 2, 0]")
    print(rechercher([50, -20, -50], 50), "attendu : [1, 3]")
    print(rechercher([50, -20, -50], 30), "attendu : []")
    print(tri_bulles([5, 1, 4, 2]), "attendu : [1, 2, 4, 5]")


# --- Programme principal ---

def main():
    solde = 350
    historique = []
    coupures = [50, 20, 10]
    stock = [2, 5, 20]
    afficher_titre()
    if not verifier_pin(CODE_PIN):
        afficher_erreur("Carte bloquée")
        return
    afficher_succes("Bienvenue")
    choix = ""
    while choix != "0":
        afficher_menu()
        choix = input("  Choix : ")
        if choix == "1":
            afficher_solde(solde)
        elif choix == "2" or choix == "3":
            solde = traiter_operation(choix, solde, historique, coupures, stock)
        elif choix == "4":
            afficher_operations(historique)
        elif choix == "5":
            afficher_statistiques(historique)
        elif choix == "6":
            afficher_recherche(historique)
        elif choix == "7":
            afficher_operations(tri_bulles(historique))
        elif choix != "0":
            afficher_erreur("Choix invalide")
    afficher_succes("Au revoir")


# tester_fonctions()   # enlever le premier # pour lancer les tests avant le menu
main()
