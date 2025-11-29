from map import Map
from actors import Player, Enemy

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.map = Map(self.ui.width, self.ui.height - self.ui.status_height)
        self.ui.set_map(self.map)

    def spawn_actors(self):
        x, y = self.map.spawn()
        self.player = Player(x, y)

        x, y = self.map.spawn()
        self.enemy = Enemy(x, y, "a")

        self.actors = [self.player, self.enemy]

    def collision(self, actor, x, y):
        if self.map.collision(x, y):
            return True
        
        for target in self.actors:
            if target != actor and target.x == x and target.y == y:
                return True
            
        return False
    
    def move_actor(self, actor, x, y):
        if not self.collision(actor, x, y):
            actor.x = x
            actor.y = y

    def run(self):
        self.spawn_actors()

        while True:
            self.ui.update(self.actors)
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.move_actor(
                self.player, new_x, new_y
            )
