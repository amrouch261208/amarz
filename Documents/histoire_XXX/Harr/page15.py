from OUTILS.jeux import poser_enigme
from OUTILS.etat import perdre_vie


# Page 24 : début de l'escape game, 1ère épreuve (énigme). Résolue -> 72. Ratée : -2 vie et on réessaie.
def page24(gameState: dict) -> int:
    res: int = -2
    print("\n=== ESCAPE GAME : 1ère épreuve ===")
    print("La porte de la cave se referme derrière vous. Un cadenas affiche une énigme.")
    if poser_enigme("Je suis grand quand je suis jeune et petit quand je suis vieux. Qui suis-je ?",
                    ["une bougie", "bougie", "la bougie"], 2):
        res = 72
    else:
        print("Le cadenas vous envoie une décharge.")
        if perdre_vie(gameState, 2):
            print("Vous reprenez vos esprits et retentez l'épreuve.")
            res = 24
        else:
            res = 13
    return res
