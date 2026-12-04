# Fonctions annexes pour lire ce que tape le joueur.

def demander_choix(options: list) -> str:
    # Redemande tant que la réponse n'est pas dans la liste "options".
    # Retourne la réponse en MAJUSCULES (ex : "A").
    res: str = ""
    choix: str = input("> ").strip().upper()
    while choix not in options:
        print("Choix invalide : tapez " + " ou ".join(options) + ".")
        choix = input("> ").strip().upper()
    res = choix
    return res


def attendre() -> None:
    # Fait une pause pour laisser le temps de lire.
    input("\n(Appuyez sur Entrée pour continuer)")
