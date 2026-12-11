from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_argent


# Page 55 : vous les avez semés (+ un béton dans l'inventaire), on croise une personne.
# A (frapper) -> 56, B (aider : remerciement) -> 57, C (ne pas aider : +25 €) -> 57
def page55(gameState: dict) -> int:
    res: int = -2
    print("\nVous réussissez à les semer ! Dans votre fuite, vous ramassez un morceau de béton.")
    gameState["inventaire"].append("béton")
    print("Vous croisez une personne qui semble chercher quelque chose (ou quelqu'un).")
    print("A - La frapper")
    print("B - L'aider")
    print("C - Ne pas l'aider")
    choix: str = demander_choix(["A", "B", "C"])
    if choix == "A":
        res = 56
    elif choix == "B":
        gameState["remerciement"] = True
        print("Elle vous remercie chaleureusement.")
        res = 57
    else:
        print("Vous passez votre chemin et ramassez 25 € tombés de sa poche.")
        modifier_argent(gameState, 25)
        res = 57
    return res
