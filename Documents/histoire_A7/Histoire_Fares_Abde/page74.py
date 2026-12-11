from OUTILS.jeux import poser_enigme


# Page 74 : 3e épreuve. Succès -> 75, échec -> 13
def page74(gameState: dict) -> int:
    res: int = -2
    print("\n=== ESCAPE GAME : 3e épreuve ===")
    if poser_enigme("Qu'est-ce qui a des touches mais n'ouvre aucune porte ?",
                    ["un piano", "piano", "le piano", "un clavier", "clavier"], 3):
        res = 75
    else:
        print("Le plafond se met à descendre...")
        res = 13
    return res
