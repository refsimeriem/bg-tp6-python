
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYNE", "SMITH", 13, 3)
]


def B(moyenne: float) -> bool:
   
    return moyenne >= 10


def A(students: list) -> list:
    resultats = []
    for etudiant in students:
        mat = etudiant[0]
        note1 = etudiant[3]
        note2 = etudiant[4]
        # Calcul de la moyenne
        moyenne = (note1 + note2) / 2
        # Appel de la fonction B
        admis = B(moyenne)
        # Construction du dictionnaire JSON
        resultat = {
            "mat": mat,
            "result": "ADMIS" if admis else "AJOURNE"
        }
        resultats.append(resultat)
    return resultats


def C() -> None:
    # Appel de la fonction A pour obtenir les résultats
    resultats = A(students)
    # Boucle pour afficher chaque résultat - vu dans le cours
    for res in resultats:
        print(f"{res['mat']}: {res['result']}")


if __name__ == "__main__":
    # Appel de la fonction C pour afficher les résultats
    C()