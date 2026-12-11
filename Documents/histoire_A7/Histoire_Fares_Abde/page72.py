from OUTILS.jeux import poser_enigme


# Page 72 : 2e épreuve (énigme). Résolue -> 74, non résolue -> 13
def page72(gameState: dict) -> int:
    res: int = -2
    print("\n=== ESCAPE GAME : 2e épreuve ===")
    if poser_enigme("Je parle sans bouche et j'entends sans oreilles. Qui suis-je ?",
                    ["l'écho", "écho", "un écho", "echo", "l'echo"], 3):
        res = 74
    else:
        print("La salle se remplit de gaz...")
        res = 13
    return res
