WEAPONS = [
    {
        "name": "Laser Gun",
        "invname": "LazGun",
        "symbol": "+",
        "damage": 10,
        "prob": 0.75
    },
    {
        "name": "Blaster Gun",
        "invname": "BlazGun",
        "symbol": "¬",
        "damage": 25,
        "prob": 0.2
    },
    {
        "name": "Rifle",
        "invname": "Rifle",
        "symbol": "⊢",
        "damage": 50,
        "prob": 0.05
    }
]

ARMOR = [
    {
        "name": "Light Armor",
        "invname": "LArmor", 
        "symbol": "^",
        "hp": 10,
        "prob": 0.7
    },
    {
        "name": "Battle Armor",
        "invname": "BArmor", 
        "symbol": "Ʌ",
        "hp": 25,
        "prob": 0.25
    },
    {
        "name": "Tank Armor",
        "invname": "TArmor",
        "symbol": "A",
        "hp": 50,
        "prob": 0.05
    }
]

class Weapon:
    def __init__(self, x, y, name, invname, symbol, damage, prob):
        self.x = x
        self.y = y
        self.name = name
        self.invname = invname
        self.symbol = symbol
        self.damage = damage
        self.prob = prob

class Armor:
    def __init__(self, x, y, name, invname, symbol, hp, prob):
        self.x = x
        self.y = y
        self.name = name
        self.invname = invname
        self.symbol = symbol
        self.hp = hp
        self.prob = prob