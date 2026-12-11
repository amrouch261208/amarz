from OUTILS.saisie import attendre


# Page 44 : le père refuse. -> 46
def page44(gameState: dict) -> int:
    res: int = -2
    print("\nVotre père refuse de vous aider : il ne veut pas ternir la réputation de la famille")
    print("auprès de votre belle-famille.")
    attendre()
    res = 46
    return res
