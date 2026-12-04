from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_nourriture


# Page 4 : on vous donne des chips. A (manger, +2 nourriture) -> 8, B (garder les chips) -> 5
def page4(gameState: dict) -> int:
    res: int = -2
    print("\nPour patienter, votre beau-père vous tend un paquet de chips.")
    print("A - Manger les chips (+2 nourriture)")
    print("B - Ne pas les manger")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        modifier_nourriture(gameState, 2)
        res = 8
    else:
        gameState["inventaire"].append("chips")
        print("Vous rangez les chips dans votre poche.")
        res = 8
    return res
