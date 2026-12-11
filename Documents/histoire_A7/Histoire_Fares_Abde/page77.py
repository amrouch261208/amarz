from OUTILS.combat import combat_boss
from OUTILS.saisie import attendre


# Page 77 : combat final contre la belle-mère évoluée. Succès -> 78, échec -> 13
def page77(gameState: dict) -> int:
    res: int = -2
    print("\n=== COMBAT FINAL ===")
    print("La porte s'ouvre sur... votre belle-mère, version évoluée !")
    attendre()
    if combat_boss(gameState):
        res = 78
    else:
        res = 13
    return res
