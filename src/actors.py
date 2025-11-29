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
    def __init__(self, x, y, symbol):
        self.x = x
        self.y = y
        self.symbol = symbol
        self.name = "Worm"
        self.hp = 15
        self.damage = 5
        self.hearing_dist = 5