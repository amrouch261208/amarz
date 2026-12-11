from OUTILS.saisie import demander_choix
from OUTILS.etat import afficher_etat


# Page 53 : dehors, deux destinations. A (ville) -> 65, B (parc) -> 54
def page53(gameState: dict) -> int:
    res: int = -2
    print("\nVous êtes dehors. Où allez-vous ?")
    afficher_etat(gameState)
    print("A - La ville")
    print("B - Le parc")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 65
    else:
        res = 54
    return res
