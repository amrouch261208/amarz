from OUTILS.saisie import demander_choix


# Page 67 : vous n'êtes plus reconnaissable. A (poste de police) -> 68, B (resto) -> 71
def page67(gameState: dict) -> int:
    res: int = -2
    print("\nAvec vos nouveaux vêtements, vous n'êtes plus reconnaissable par votre belle famille.")
    print("A - Aller au poste de police")
    print("B - Aller au resto")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        res = 68
    else:
        res = 71
    return res
