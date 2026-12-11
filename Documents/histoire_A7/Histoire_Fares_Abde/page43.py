from OUTILS.saisie import demander_choix


# Page 43 : appeler un proche. A (père) -> 44, B (ami) -> 45
def page43(gameState: dict) -> int:
    res: int = -2
    print("\nVous appelez un proche pour qu'il vienne vous chercher.")
    print("A - Votre père")
    print("B - Un ami")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 44
    else:
        res = 45
    return res
