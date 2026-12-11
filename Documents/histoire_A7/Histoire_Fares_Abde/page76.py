from OUTILS.jeux import poser_enigme


# Page 76 : dernière épreuve. Succès -> 77, échec -> 13
def page76(gameState: dict) -> int:
    res: int = -2
    print("\n=== ESCAPE GAME : dernière épreuve ===")
    if poser_enigme("Qu'est-ce qui monte et qui descend sans jamais bouger ?",
                    ["un escalier", "escalier", "l'escalier"], 3):
        res = 77
    else:
        print("Le sol s'ouvre sous vos pieds...")
        res = 13
    return res
