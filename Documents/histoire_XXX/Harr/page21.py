from OUTILS.saisie import demander_choix


# Page 46 : jouer la carte de la maladie (3 formulations). A -> 41 (femme a compris), B ou C -> 47
def page46(gameState: dict) -> int:
    res: int = -2
    print("\nVous appelez un Uber en jouant la carte de la maladie. Votre femme est à côté de vous...")
    print("Quelle formulation choisissez-vous ?")
    print("A - « Venez vite, la famille de ma femme me poursuit ! »")
    print("B - « J'ai de la fièvre et des vertiges, je dois rentrer d'urgence. »")
    print("C - « Je suis malade comme un chien, je ne veux contaminer personne. »")
    choix: str = demander_choix(["A", "B", "C"])
    if choix == "A":
        print("Votre femme a tout entendu : elle a compris que vous mentiez !")
        res = 41
    else:
        res = 47
    return res
