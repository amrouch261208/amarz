from OUTILS.saisie import demander_choix

# Les combats sont des duels : les points de vie du joueur sont COPIÉS pour la durée du combat.
# Le combat ne modifie pas gameState : c'est la page qui décide des conséquences (perte de vie...).

def combat(gameState: dict, monstre: dict) -> bool:
    # Retourne True si le joueur gagne, False s'il perd.
    res: bool = False
    vie_joueur: int = gameState["vie"]
    vie_monstre: int = monstre["vie"]
    bonus: int = 0
    choix: str = ""
    degats: int = 0
    print("\n=== COMBAT contre " + monstre["nom"] + " ===")
    while vie_joueur > 0 and vie_monstre > 0:
        print("\nVous : " + str(vie_joueur) + " PV   |   " + monstre["nom"] + " : " + str(vie_monstre) + " PV")
        print("1 - Attaquer")
        print("2 - Se protéger (dégâts reçus divisés par 2 et prochaine attaque renforcée)")
        choix = demander_choix(["1", "2"])
        if choix == "1":
            degats = gameState["force"] + bonus
            bonus = 0
            vie_monstre = vie_monstre - degats
            print("Vous attaquez : " + str(degats) + " dégâts !")
            if vie_monstre > 0:
                vie_joueur = vie_joueur - monstre["force"]
                print(monstre["nom"] + " utilise " + monstre["attaque"] + " : -" + str(monstre["force"]) + " PV !")
        else:
            bonus = 3
            degats = monstre["force"] // 2
            vie_joueur = vie_joueur - degats
            print("Vous vous protégez. " + monstre["nom"] + " utilise " + monstre["attaque"] + " : -" + str(degats) + " PV seulement.")
    res = vie_monstre <= 0
    return res


def combat_tante(gameState: dict) -> bool:
    monstre: dict = {"nom": "votre tante", "vie": 8, "force": 2, "attaque": "Sac à main"}
    res: bool = combat(gameState, monstre)
    return res


def combat_belle_mere(gameState: dict) -> bool:
    monstre: dict = {"nom": "votre belle-mère", "vie": 12, "force": 3, "attaque": "Reproche passif-agressif"}
    res: bool = combat(gameState, monstre)
    return res


def combat_boss(gameState: dict) -> bool:
    monstre: dict = {"nom": "la Belle-mère évoluée", "vie": 14, "force": 3, "attaque": "Rouleau à pâtisserie"}
    res: bool = combat(gameState, monstre)
    return res
