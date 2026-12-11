# Page 71 : la belle-mère vous reconnaît (resto). En colère -> 69, sinon -> 70
def page71(gameState: dict) -> int:
    res: int = -2
    print("\nAu resto, votre belle-mère s'assoit à votre table : elle vous reconnaît !")
    if gameState["belle_mere_en_colere"]:
        res = 69
    else:
        res = 70
    return res
