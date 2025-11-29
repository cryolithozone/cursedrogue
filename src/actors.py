ENEMIES = [
    {
        "name": "Worm",
        "symbol": "~",
        "hp": 10,
        "damage": 1,
        "hearing_dist": 3,
        "prob": 0.6
    },
    {
        "name": "Slime",
        "symbol": "Ö", 
        "hp": 20,
        "damage": 5,
        "hearing_dist": 6,
        "prob": 0.25
    },
    {
        "name": "Skeleton",
        "symbol": "T",
        "hp": 40,
        "damage": 10,
        "hearing_dist": 10,
        "prob": 0.1
    },
    {
        "name": "Gargoyle",
        "symbol": "Ý",
        "hp": 200,
        "damage": 30,
        "hearing_dist": 30,
        "prob": 0.05
    }
]

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.symbol = "∀"
        self.name = "Nýionn"
        self.hp = 100
        self.maxhp = 100
        self.damage = 10

class Enemy:
    def __init__(self, x, y, symbol, name, hp, damage, hearing_dist, prob):
        self.x = x
        self.y = y
        self.symbol = symbol
        self.name = name
        self.hp = hp
        self.damage = damage
        self.hearing_dist = hearing_dist
        self.prob = prob