from OUTILS.saisie import attendre


# Page 45 : l'ami refuse pour la même raison. -> 46
def page45(gameState: dict) -> int:
    res: int = -2
    print("\nVotre ami refuse aussi, pour la même raison que votre père :")
    print("il ne veut pas se fâcher avec votre belle-famille.")
    attendre()
    res = 46
    return res
