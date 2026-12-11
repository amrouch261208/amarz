from OUTILS.jeux import jouer_pendu
from OUTILS.etat import perdre_vie


# Page 9 : repas empoisonné, pendu avec la belle-mère. Réussite : indemne. Échec : -3 vie. -> 10
def page9(gameState: dict) -> int:
    res: int = -2
    print("\nVous goûtez le repas... mais il est empoisonné !")
    print("Vous vous réveillez dans une chambre. Votre belle-mère vous propose une partie de pendu.")
    if jouer_pendu("marmite", 6):
        print("Vous gagnez ! Vous ressortez indemne de la partie, mais vous restez dans la chambre.")
        res = 10
    else:
        print("Vous perdez... et vous restez dans la chambre.")
        if perdre_vie(gameState, 3):
            res = 10
        else:
            res = 13
    return res
