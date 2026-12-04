from OUTILS.saisie import demander_choix


# Prépare la partie : nom, difficulté, puis création du dictionnaire gameState.
def menu() -> dict:
    print("=" * 56)
    print("   DÎNER CHEZ LA BELLE-FAMILLE")
    print("   (un repas, une course-poursuite, un escape game)")
    print("=" * 56)
    nom: str = input("Quel est votre nom ? ").strip()
    while nom == "":
        print("Un nom est obligatoire.")
        nom = input("Quel est votre nom ? ").strip()

    print("\nRègles : surveillez votre vie, votre argent et votre barre de nourriture.")
    print("À chaque choix, tapez la lettre (A, B...) puis Entrée.")
    print("\nDifficulté : 1 - Facile   2 - Normal   3 - Difficile")
    niveau: str = demander_choix(["1", "2", "3"])

    vie: int = 12
    argent: int = 50
    if niveau == "1":
        vie = 15
        argent = 60
    elif niveau == "3":
        vie = 8
        argent = 40

    gameState: dict = {
        "nom": nom,
        "vie": vie,
        "force": 4,
        "argent": argent,
        "nourriture": 6,
        "inventaire": ["téléphone"],
        "belle_mere_en_colere": False,
        "remerciement": False,
    }
    return gameState
