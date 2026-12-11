from OUTILS.saisie import demander_choix
from OUTILS.etat import perdre_vie


# Page 54 : gros cache-cache au parc, 4 cachettes. B ou D -> 55. A ou C : repéré (-2 vie), on réessaie.
def page54(gameState: dict) -> int:
    res: int = -2
    print("\nAu parc, la belle-famille vous cherche : c'est un gros cache-cache !")
    print("A - Sous la table de pique-nique")
    print("B - Dans un buisson")
    print("C - Derrière le toboggan")
    print("D - Dans le tunnel en béton")
    choix: str = demander_choix(["A", "B", "C", "D"])
    if choix == "B" or choix == "D":
        res = 55
    else:
        print("Mauvaise cachette : on vous repère et on vous attrape quelques secondes !")
        if perdre_vie(gameState, 2):
            print("Vous parvenez à vous dégager et à chercher une autre cachette.")
            res = 54
        else:
            res = 13
    return res
