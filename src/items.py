WEAPONS = [
    {
        "name": "Laser Gun",
        "invname": "LazGun",
        "symbol": "+",
        "dmg": 10,
    },
    {
        "name": "Blaster Gun",
        "invname": "BlazGun",
        "symbol": "¬",
        "dmg": 25,
    },
    {
        "name": "Rifle",
        "invname": "Rifle",
        "symbol": "⊢",
        "dmg": 50,
    }
]

ARMOR = [
    {
        "name": "Light Armor",
        "invname": "LArmor", 
        "symbol": "^",
        "hp": 10,
    },
    {
        "name": "Battle Armor",
        "invname": "BArmor", 
        "symbol": "Ʌ",
        "hp": 25
    },
    {
        "name": "Tank Armor",
        "invname": "TArmor",
        "symbol": "A",
        "hp": 50
    }
]

class Weapon:
    def __init__(self, stats):
        self.name = stats["name"]
        self.invname = stats["invname"]
        self.symbol = stats["symbol"]
        self.dmg = stats["dmg"]

class Armor:
    def __init__(self, stats):
        self.name = stats["name"]
        self.invname = stats["invname"]
        self.symbol = stats["symbol"]
        self.hp = stats["hp"]