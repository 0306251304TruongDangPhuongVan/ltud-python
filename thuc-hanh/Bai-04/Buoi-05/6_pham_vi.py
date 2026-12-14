luot = 0

def tang_luot():
    global luot
    luot += 1
    return luot

print(tang_luot())
print(tang_luot())
print(luot)