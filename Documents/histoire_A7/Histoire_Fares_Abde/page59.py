# Page 59 : on croise la personne du parc. Si vous l'avez aidée -> 64, sinon -> 60
def page59(gameState: dict) -> int:
    res: int = -2
    print("\nA la sortie, vous croisez la personne qui était au parc.")
    if gameState["remerciement"]:
        print("Elle vous reconnaît, vous remercie encore et vous offre un repas !")
        res = 64
    else:
        print("Elle ne vous connaît pas et passe son chemin.")
        res = 60
    return res
