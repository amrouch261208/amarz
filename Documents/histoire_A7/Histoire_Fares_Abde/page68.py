# Page 68 : la belle-mère vous reconnaît (poste de police). En colère -> 69, sinon -> 70
def page68(gameState: dict) -> int:
    res: int = -2
    print("\nAu poste de police, votre belle-mère vous reconnaît malgré votre déguisement !")
    if gameState["belle_mere_en_colere"]:
        res = 69
    else:
        res = 70
    return res
