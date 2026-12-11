# Fonctions annexes qui modifient ou lisent l'état du jeu (gameState).
# Clés utilisées : nom, vie, force, argent, nourriture (0 à 10), inventaire (liste),
# belle_mere_en_colere (bool), remerciement (bool).

def perdre_vie(gameState: dict, points: int) -> bool:
    # Retire des points de vie. Retourne True si le joueur est encore en vie.
    res: bool = False
    gameState["vie"] = gameState["vie"] - points
    print("[-" + str(points) + " vie] Il vous reste " + str(gameState["vie"]) + " point(s) de vie.")
    res = gameState["vie"] > 0
    return res


def modifier_argent(gameState: dict, montant: int) -> None:
    # Ajoute (ou retire si négatif) de l'argent. L'argent ne descend jamais sous 0.
    gameState["argent"] = gameState["argent"] + montant
    if gameState["argent"] < 0:
        gameState["argent"] = 0
    if montant >= 0:
        print("[+" + str(montant) + " €] Argent : " + str(gameState["argent"]) + " €")
    else:
        print("[" + str(montant) + " €] Argent : " + str(gameState["argent"]) + " €")


def modifier_nourriture(gameState: dict, points: int) -> None:
    # Modifie la barre de nourriture, qui reste entre 0 et 10.
    gameState["nourriture"] = gameState["nourriture"] + points
    if gameState["nourriture"] < 0:
        gameState["nourriture"] = 0
    if gameState["nourriture"] > 10:
        gameState["nourriture"] = 10
    print("[Nourriture : " + str(gameState["nourriture"]) + "/10]")


def avoir_nourriture(gameState: dict) -> bool:
    # True si l'inventaire contient de quoi manger (chips ou biscuits).
    res: bool = False
    if "chips" in gameState["inventaire"] or "biscuits" in gameState["inventaire"]:
        res = True
    return res


def manger_en_cas(gameState: dict) -> None:
    # Mange un paquet de chips (en priorité) ou de biscuits de l'inventaire : +2 nourriture.
    if "chips" in gameState["inventaire"]:
        gameState["inventaire"].remove("chips")
        print("Vous mangez vos chips.")
        modifier_nourriture(gameState, 2)
    elif "biscuits" in gameState["inventaire"]:
        gameState["inventaire"].remove("biscuits")
        print("Vous mangez vos biscuits.")
        modifier_nourriture(gameState, 2)


def afficher_etat(gameState: dict) -> None:
    # Affiche un résumé de la situation du joueur.
    print("\n[ Vie : " + str(gameState["vie"]) + " | Argent : " + str(gameState["argent"])
          + " € | Nourriture : " + str(gameState["nourriture"]) + "/10 | Inventaire : "
          + str(gameState["inventaire"]) + " ]")
