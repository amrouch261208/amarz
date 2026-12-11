from OUTILS.etat import modifier_nourriture, avoir_nourriture


# Page 49 : attendre 3 heures à l'hôpital (-4 nourriture).
# Survie (paquet de nourriture, barre de nourriture ou de quoi se payer à manger) -> 51, sinon -> 50
def page49(gameState: dict) -> int:
    res: int = -2
    print("\nVous attendez 3 heures à l'hôpital...")
    modifier_nourriture(gameState, -4)
    if avoir_nourriture(gameState) or gameState["nourriture"] > 0 or gameState["argent"] >= 5:
        res = 51
    else:
        res = 50
    return res
