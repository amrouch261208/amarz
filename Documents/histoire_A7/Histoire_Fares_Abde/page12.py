from OUTILS.combat import combat_belle_mere
from OUTILS.saisie import attendre


# Page 12 : combat façon Pokémon contre la belle-mère. Victoire -> 41, défaite -> 24 (escape game)
def page12(gameState: dict) -> int:
    res: int = -2
    print("\nVous sortez par la porte et croisez votre belle-mère : un combat style Pokémon se lance !")
    print("« Go, Reproche passif-agressif ! »")
    if combat_belle_mere(gameState):
        print("\nVictoire ! Vous parvenez à sortir de la maison : la course-poursuite se lance !")
        attendre()
        res = 41
    else:
        print("\nVous perdez le combat. Vous restez bloqué dans la maison : un escape game se lance...")
        attendre()
        res = 24
    return res
