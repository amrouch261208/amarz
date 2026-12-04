from OUTILS.saisie import demander_choix


# Page 25 : fuite avec la tante, la course-poursuite se lance, il faut appeler du renfort.
# A (Uber) -> 46, B (un proche) -> 43
def page25(gameState: dict) -> int:
    res: int = -2
    print("\nVous prenez votre courage à deux mains, vous sortez avec votre tante et vous vous enfuyez.")
    print("La course-poursuite se lance ! Il faut réussir votre message : vous passez un appel.")
    print("A - Appeler un Uber")
    print("B - Appeler un proche")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 46
    else:
        res = 43
    return res
