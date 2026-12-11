from OUTILS.saisie import demander_choix
from OUTILS.etat import afficher_etat


# Page 57 : en ville, aller au supermarché ? A -> 58, B -> 61
def page57(gameState: dict) -> int:
    res: int = -2
    print("\nVous êtes maintenant en ville. Aller au supermarché ?")
    afficher_etat(gameState)
    print("A - Oui")
    print("B - Non")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 58
    else:
        res = 61
    return res
