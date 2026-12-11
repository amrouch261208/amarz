from OUTILS.jeux import jouer_pendu
from OUTILS.etat import perdre_vie


# Page 75 : 4e épreuve (pendu). Succès -> 76. Échec : -2 vie et on réessaie (mort -> 13)
def page75(gameState: dict) -> int:
    res: int = -2
    print("\n=== ESCAPE GAME : 4e épreuve ===")
    print("Un mot est gravé à moitié sur la porte : trouvez-le pour l'ouvrir.")
    if jouer_pendu("pantoufle", 6):
        res = 76
    else:
        print("La porte vous envoie une décharge.")
        if perdre_vie(gameState, 2):
            res = 75
        else:
            res = 13
    return res
