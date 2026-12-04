from OUTILS.saisie import demander_choix


# Page 7 : fuite vers les toilettes, on croise la tante. A -> 22, B -> 25
def page7(gameState: dict) -> int:
    res: int = -2
    print("\nVous essayez de vous échapper du repas en allant aux toilettes.")
    print("À la sortie, vous croisez votre tante et un dialogue commence.")
    print("A - Essayer de l'esquiver")
    print("B - Sortir avec elle")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 22
    else:
        res = 25
    return res
