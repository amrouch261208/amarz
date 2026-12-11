from OUTILS.saisie import demander_choix

#changement fares
# Page 1 : invitation de la femme au repas. A -> 2, B -> 3
def page1(gameState: dict) -> int:
    res: int = -2
    print("\nBonjour " + gameState["nom"] + " ! Votre femme vous invite à dîner chez ses parents ce soir.")
    print("A - Accepter l'invitation")
    print("B - Refuser")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 2
    else:
        res = 3
    return res
