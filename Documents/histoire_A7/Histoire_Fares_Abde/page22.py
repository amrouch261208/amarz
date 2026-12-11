from OUTILS.saisie import demander_choix


# Page 22 : la tante a compris. Dernier mensonge. A -> 24 (escape game), B -> 25
def page22(gameState: dict) -> int:
    res: int = -2
    print("\nVous essayez de l'esquiver, mais votre tante comprend votre idée.")
    print("Vous tentez de mentir une dernière fois :")
    print("A - « Je dois aller chercher des serviettes à la cave. »")
    print("B - « J'ai une urgence au travail, il faut que je sorte ! »")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 24
    else:
        res = 25
    return res
