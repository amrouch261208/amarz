from OUTILS.saisie import demander_choix


# Page 10 : fuir de la chambre. A (fenêtre) -> 11, B (porte) -> 12
def page10(gameState: dict) -> int:
    res: int = -2
    print("\nAprès cette partie, vous êtes toujours dans la chambre, mais vous voulez fuir.")
    print("A - Tenter de fuir par une fenêtre qui n'est pas ouverte")
    print("B - Vous échapper par la porte")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 11
    else:
        res = 12
    return res
