from map import Map
from actors import Player, Enemy

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.map = Map(self.ui.width, self.ui.height - self.ui.status_height)
        self.ui.set_map(self.map)

    def death(self, target):
        self.actors.remove(target)
        self.ui.post_status(f"Killed {target.name}")

    def combat(self, actor, target):
        target.hp -= actor.damage
        if target.hp > 0:
            self.ui.post_status(f"Hit {target.name} for {actor.damage}")
        else:
            self.death(target)

    def actor_collision(self, actor, x, y):
        for target in self.actors:
            if target != actor and target.x == x and target.y == y:
                return target
        return None

    def spawn_actors(self, enemy_count):
        x, y = self.map.spawn()
        self.player = Player(x, y)
        self.actors = [self.player]

        for i in range(0, enemy_count):
            x, y = self.map.spawn()
            enemy = Enemy(x, y, "a")
            self.actors.append(enemy)

    def collision(self, actor, x, y):
        if self.map.collision(x, y):
            return True
        
        target = self.actor_collision(actor, x, y)
        if target:
            self.combat(actor, target)
            return True
            
        return False
    
    def move_actor(self, actor, x, y):
        if not self.collision(actor, x, y):
            actor.x = x
            actor.y = y

    def run(self):
        self.spawn_actors(5)

        while True:
            self.ui.update(self.actors)
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.move_actor(
                self.player, new_x, new_y
            )
