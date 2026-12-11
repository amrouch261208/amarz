from OUTILS.etat import avoir_nourriture, manger_en_cas


# Page 63 : vous mourez de faim. Chips ou biscuits dans l'inventaire -> 64, sinon -> 62
def page63(gameState: dict) -> int:
    res: int = -2
    print("\nVous mourez de faim...")
    if avoir_nourriture(gameState):
        manger_en_cas(gameState)
        res = 64
    else:
        print("Vous n'avez rien à manger.")
        res = 62
    return res
