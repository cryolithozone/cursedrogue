from map import Map, compass, SPACE, WALL
from actors import Player, Enemy
import numpy as np

PATH_LIMIT = 1000

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.map = Map(self.ui.width, self.ui.height - self.ui.status_height)
        self.ui.set_map(self.map)

    # Gotta study this all
    def add_neighbors(self, neighbors, closed, near_y, near_x):
        points = compass(near_x, near_y)

        for x, y in points:
            if self.map.inbounds(x, y) and closed[y, x] == SPACE:
                closed[y, x] = WALL
                neighbors.append((x, y))

    def path_enemies(self, in_grid):
        height = self.map.height
        width = self.map.width

        self.paths = np.full((height, width), PATH_LIMIT)
        closed = np.copy(self.map.map)
        starting_tiles = []
        open_tiles = []

        counter = 0
        while counter < height * width:
            x = counter % width
            y = counter // width
            if in_grid[y, x] == 0:
                self.paths[y, x] = 0
                closed[y, x] = WALL
                starting_tiles.append((x, y))
            counter += 1

        for x, y in starting_tiles:
            self.add_neighbors(open_tiles, closed, y, x)

        counter = 1
        while counter < PATH_LIMIT and open_tiles:
            next_open = []
            for x,y in open_tiles:
                self.paths[y, x] = counter
                self.add_neighbors(next_open, closed, y, x)
            open_tiles = next_open
            counter += 1

        for x, y in open_tiles:
            self.paths[y, x] = counter

    def debug_paths(self):
        debug_map = np.empty((self.map.height, self.map.width), dtype=str)

        for y in range(0, self.map.height):
            row = np.array(self.map.map[y])
            for x in range(0, self.map.width):
                level = self.paths[y, x]
                if row[x] != WALL:
                    if level < 10:
                        row[x] = str(level)
                    else:
                        row[x] = '*'
            debug_map[y] = row
        return debug_map

    def move_enemies(self):
        in_grid = np.full((self.map.height, self.map.width), 1) 
        in_grid[self.player.y, self.player.x] = 0

        self.path_enemies(in_grid)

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
        self.move_enemies()

        while True:
            ui_map = self.map.map
            self.map.map = self.debug_paths()
            self.ui.update(self.actors)
            self.map.map = ui_map
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.move_actor(
                self.player, new_x, new_y
            )
            self.move_enemies()
