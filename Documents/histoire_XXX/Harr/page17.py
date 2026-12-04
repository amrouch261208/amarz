from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_argent, afficher_etat


# Page 41 : course-poursuite, le bus (-10 €). A -> 53, B -> 52
def page41(gameState: dict) -> int:
    res: int = -2
    print("\n=== COURSE-POURSUITE ===")
    print("Vous êtes sorti de la maison et vous sautez dans un bus.")
    modifier_argent(gameState, -10)
    afficher_etat(gameState)
    print("Après 2 arrêts :")
    print("A - Sortir du bus")
    print("B - Vous arrêter plus tard")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 53
    else:
        res = 52
    return res
