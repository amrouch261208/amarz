from OUTILS.etat import modifier_argent


# Page 58 : supermarché (un repas coûte 20 €). Assez d'argent -> 64, pas assez -> 59
def page58(gameState: dict) -> int:
    res: int = -2
    print("\nAu supermarché, un plat préparé coûte 20 €.")
    if gameState["argent"] >= 20:
        print("Vous avez assez d'argent !")
        modifier_argent(gameState, -20)
        res = 64
    else:
        print("Vous n'avez pas assez d'argent...")
        res = 59
    return res
