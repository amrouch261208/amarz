from OUTILS.saisie import demander_choix
from OUTILS.etat import afficher_etat


# Page 8 : la salle à manger. A (fuir) -> 7, B (manger) -> 9
def page8(gameState: dict) -> int:
    res: int = -2
    print("\nVous êtes dans la salle à manger. Tout le monde vous fixe.")
    afficher_etat(gameState)
    print("A - Tenter de fuir")
    print("B - Décider de manger")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 7
    else:
        res = 9
    return res
