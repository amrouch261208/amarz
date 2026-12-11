from OUTILS.jeux import poser_enigme
from OUTILS.etat import perdre_vie


# Page 6 : énigme (3 essais) pour se faire pardonner. Réussite : biscuits. Échec : claque (-1 vie). -> 8
def page6(gameState: dict) -> int:
    res: int = -2
    print("\nVous essayez de vous racheter auprès de votre femme.")
    print("Elle vous propose une énigme : 3 essais maximum pour vous faire pardonner.")
    if poser_enigme("Plus on m'enlève de choses, plus je deviens grand. Qui suis-je ?",
                    ["un trou", "trou", "le trou"], 3):
        print("Votre femme sourit et vous glisse un paquet de biscuits.")
        gameState["inventaire"].append("biscuits")
        res = 8
    else:
        print("Votre femme vous colle une claque.")
        if perdre_vie(gameState, 1):
            res = 8
        else:
            res = 13
    return res
