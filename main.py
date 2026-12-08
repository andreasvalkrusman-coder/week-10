

import random

fileheroes = "heroes.txt"
filevillains = "villains.txt"
fileweapons = "weapons.txt"


def load_data (filename): 
    with open (filename, "r", encoding="utf-8") as file:
        data = file.readlines()
    return random.choice(data).strip()

randomhero = load_data(fileheroes)
randomvillain = load_data(filevillains)

heroweapon = load_data(fileweapons)
villainweapon = load_data(fileweapons)

herodamage = len(heroweapon)
villaindamage = len(villainweapon)

print (f"{randomhero} vs {randomvillain}")
print (f"{randomhero} has a {heroweapon} and {randomvillain} has a {villainweapon}")
print (f"{randomhero} hits {herodamage} damage and {randomvillain} hits {villaindamage} damage")


if herodamage > villaindamage:
    print("WINNER:", randomhero)
elif villaindamage > herodamage:
    print("WINNER:", randomvillain)
else:
    print("DRAW! Nobody wins!")
