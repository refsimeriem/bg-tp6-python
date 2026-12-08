
C = [
    {"nom": "compte1", "solde": 1000.0},
    {"nom": "compte2", "solde": 500.0},
    {"nom": "compte3", "solde": 3000.0}
]


def deposer(c: dict, somme: float) -> dict:
  
    if somme > 0:
        c["solde"] += somme
    else:
        print("Erreur : le montant à déposer doit être positif.")
    # Retour du résultat JSON
    return {"compte": c["nom"], "solde": c["solde"]}


def retirer(c: dict, somme: float) -> dict:
   
    # Validation du montant et du solde (structure conditionnelle) - vu dans le cours
    if somme <= 0:
        print("Erreur : le montant à retirer doit être positif.")
    elif somme > c["solde"]:
        print("Erreur : solde insuffisant.")
    else:
        c["solde"] -= somme
    # Retour du résultat JSON
    return {"compte": c["nom"], "solde": c["solde"]}


def afficher(c: list) -> dict:
    total = 0.0
    for compte in c:
        total += compte["solde"]
    print(f"Solde total : {total}")
    # Retour du résultat JSON
    return {"total": total}


def filtre1000(c: list) -> list:
    
    resultats = []
    for compte in c:
        if compte["solde"] >= 1000:
            resultats.append({"compte": compte["nom"], "solde": compte["solde"]})
    return resultats

def trier_comptes(c: list) -> list:

    comptes_tries = sorted(c, key=lambda x: x["solde"], reverse=True)
    # Construction du résultat JSON
    resultats = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in comptes_tries
    ]
    return resultats


# Point d'entrée du programme
if __name__ == "__main__":
    # Test des fonctions
    print(" Dépôt ")
    print(deposer(C[0], 500.0))  # compte1 : 1500.0

    print("\n Retrait ")
    print(retirer(C[1], 200.0))  # compte2 : 300.0

    print("\n Affichage total ")
    print(afficher(C))

    print("\n Filtre solde >= 1000 ")
    print(filtre1000(C))

    print("\n Tri par solde décroissant ")
    print(trier_comptes(C))