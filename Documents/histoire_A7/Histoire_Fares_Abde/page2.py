from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_argent


# Page 2 : arrivée en Uber (-15 €), annonce du chou-fleur. A -> 4, B -> 5
def page2(gameState: dict) -> int:
    res: int = -2
    print("\nVous arrivez chez vos beaux-parents en Uber.")
    modifier_argent(gameState, -15)
    print("Votre belle-mère annonce fièrement : « Ce soir, c'est chou-fleur ! »")
    print("A - Accepter le repas")
    print("B - Ne pas accepter")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 4
    else:
        res = 5
    return res
