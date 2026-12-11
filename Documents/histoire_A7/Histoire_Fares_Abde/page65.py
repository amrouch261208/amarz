from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_argent


# Page 65 : vous partez en ville. A (magasin de vêtements, -15 €) -> 67, B (Uber) -> 66
def page65(gameState: dict) -> int:
    res: int = -2
    print("\nVous partez en ville.")
    print("A - Aller dans un magasin de vêtements")
    print("B - Appeler un Uber")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        modifier_argent(gameState, -15)
        res = 67
    else:
        res = 66
    return res
