from OUTILS.saisie import attendre


# Page 61 : on croise la belle-mère. En colère -> 62, sinon -> 63
def page61(gameState: dict) -> int:
    res: int = -2
    print("\nVous croisez votre belle-mère en pleine rue.")
    attendre()
    if gameState["belle_mere_en_colere"]:
        print("Elle est toujours furieuse !")
        res = 62
    else:
        print("Elle semble de bonne humeur.")
        res = 63
    return res
