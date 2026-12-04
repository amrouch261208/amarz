from OUTILS.saisie import demander_choix


# Page 48 : le message est passé. A (manger dehors) -> 41 (cramé par la belle-famille), B (hôpital) -> 49
def page48(gameState: dict) -> int:
    res: int = -2
    print("\nVotre message est passé !")
    print("A - Aller directement manger dehors")
    print("B - Aller à l'hôpital (pour rester inaperçu)")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        print("Vous vous faites cramer par la belle-famille au restaurant : la course-poursuite reprend !")
        res = 41
    else:
        res = 49
    return res
