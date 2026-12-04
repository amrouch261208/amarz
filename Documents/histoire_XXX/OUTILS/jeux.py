# Fonctions annexes : énigmes et pendu. Elles retournent True (réussi) ou False (raté).

def poser_enigme(question: str, reponses: list, essais: int) -> bool:
    # Pose une énigme. "reponses" = liste des réponses acceptées (en minuscules).
    res: bool = False
    restant: int = essais
    saisie: str = ""
    print(question)
    while restant > 0 and res == False:
        saisie = input("Votre réponse (" + str(restant) + " essai(s) restant(s)) > ").strip().lower()
        if saisie in reponses:
            res = True
            print("Bonne réponse !")
        else:
            restant = restant - 1
            print("Ce n'est pas ça...")
    return res


def masquer_mot(mot: str, lettres: list) -> str:
    # Retourne le mot où les lettres non trouvées sont remplacées par "_".
    res: str = ""
    for lettre in mot:
        if lettre in lettres:
            res = res + lettre
        else:
            res = res + "_"
    return res


def jouer_pendu(mot: str, erreurs_max: int) -> bool:
    # Jeu du pendu. Retourne True si le mot est trouvé avant "erreurs_max" erreurs.
    res: bool = False
    lettres: list = []
    erreurs: int = 0
    affichage: str = masquer_mot(mot, lettres)
    lettre: str = ""
    while erreurs < erreurs_max and affichage != mot:
        print("\nMot : " + " ".join(affichage) + "    (erreurs : " + str(erreurs) + "/" + str(erreurs_max) + ")")
        lettre = input("Une lettre > ").strip().lower()
        if len(lettre) != 1 or not lettre.isalpha():
            print("Tapez une seule lettre.")
        elif lettre in lettres:
            print("Vous avez déjà essayé cette lettre.")
        else:
            lettres.append(lettre)
            if lettre in mot:
                print("Bien vu !")
                affichage = masquer_mot(mot, lettres)
            else:
                erreurs = erreurs + 1
                print("Raté !")
    res = affichage == mot
    return res
