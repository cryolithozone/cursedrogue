class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.symbol = "∀"

class Enemy:
    def __init__(self, x, y, symbol):
        self.x = x
        self.y = y
        self.symbol = symbol