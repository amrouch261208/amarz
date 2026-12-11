from OUTILS.saisie import demander_choix
from OUTILS.etat import modifier_argent


# Page 47 : le chauffeur Uber a compris (-15 €), la femme envoie un message : 2 excuses. A ou B -> 48
def page47(gameState: dict) -> int:
    res: int = -2
    print("\nLe chauffeur Uber vous a compris : il arrive.")
    modifier_argent(gameState, -15)
    print("Votre femme vous envoie un message. Vous devez répondre avec une excuse :")
    print("A - Une gastro")
    print("B - Une crise d'allergies")
    choix: str = demander_choix(["A", "B"])
    if choix == "A":
        print("Vous écrivez : « Je crois que j'ai une gastro, je suis navré. »")
    else:
        print("Vous écrivez : « Crise d'allergies, je gonfle comme un ballon ! »")
    res = 48
    return res
