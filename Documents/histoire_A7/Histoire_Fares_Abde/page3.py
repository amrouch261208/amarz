from OUTILS.saisie import demander_choix
from OUTILS.etat import perdre_vie


# Page 3 : la femme assène trois crochets (-3 vie), même proposition que la page 2.
# A -> 4, B -> 6, mort -> 13
def page3(gameState: dict) -> int:
    res: int = -2
    print("\nVotre refus passe très mal : votre femme vous assène trois crochets du droit !")
    if perdre_vie(gameState, 3) == False:
        res = 13
    else:
        print("Vous vous retrouvez malgré tout à table. Votre belle-mère annonce : « Chou-fleur ! »")
        print("A - Accepter le repas")
        print("B - Ne pas accepter")
        choix: str = demander_choix(["A", "B"])
        if choix == "A":
            res = 4
        else:
            res = 6
    return res
