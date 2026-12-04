from OUTILS.saisie import demander_choix


# Page 5 : la belle-mère se vexe. A (excuse) -> 8 (elle se calme), B (vérité) -> 7 (elle reste en colère)
def page5(gameState: dict) -> int:
    res: int = -2
    gameState["belle_mere_en_colere"] = True
    print("\nVotre belle-mère se vexe : « Ma cuisine ne vous plaît pas ?! »")
    print("A - Trouver une excuse en évoquant sa mère (« Ça me rappelle la cuisine de votre maman... »)")
    print("B - Dire la vérité")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        gameState["belle_mere_en_colere"] = False
        print("Elle sourit, touchée. La tension retombe.")
        res = 8
    else:
        print("Silence glacial. Vous sentez que vous venez de faire une erreur.")
        res = 7
    return res
