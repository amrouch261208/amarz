# Page 13 : mort du joueur (plus de points de vie). Fin -> GAME OVER
def page13(gameState: dict) -> int:
    res: int = -2
    print("\nVous n'avez plus de points de vie. Vous vous effondrez...")
    print("T'ES MORT.")
    res = -1
    return res
