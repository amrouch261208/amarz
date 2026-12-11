from OUTILS.combat import combat_tante
from OUTILS.etat import perdre_vie


# Page 52 : combat contre la tante. Victoire -> 53. Défaite : -2 vie puis 53 (mort -> 13)
def page52(gameState: dict) -> int:
    res: int = -2
    print("\nVotre tante, arrivée en voiture, vous attend au prochain arrêt : combat !")
    if combat_tante(gameState):
        print("Vous gagnez et vous vous enfuyez.")
        res = 53
    else:
        print("Vous perdez le combat, mais vous réussissez tout de même à fuir.")
        if perdre_vie(gameState, 2):
            res = 53
        else:
            res = 13
    return res
