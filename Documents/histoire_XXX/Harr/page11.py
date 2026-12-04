from OUTILS.etat import perdre_vie
from OUTILS.saisie import attendre


# Page 11 : fenêtre cassée (-1 vie), la tante vous voit. -> 41 (course-poursuite), mort -> 13
def page11(gameState: dict) -> int:
    res: int = -2
    print("\nVous cassez la vitre et vous vous blessez.")
    if perdre_vie(gameState, 1):
        print("Votre tante vous voit dehors et décide de le dire à votre belle-mère.")
        print("Elle vous poursuit avec toute la famille : la course-poursuite se lance !")
        attendre()
        res = 41
    else:
        res = 13
    return res
