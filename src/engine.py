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

    def run(self):
        self.spawn_actors()

        while True:
            self.ui.update(self.actors)
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.map.move_player(
                self.player, new_y, new_x
            )
