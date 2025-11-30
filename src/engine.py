from map import Map, compass, SPACE, WALL
from actors import Player, Enemy, ENEMIES
import numpy as np
from items import WEAPONS, ARMOR, Weapon, Armor

PATH_LIMIT = 1000

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.map = Map(self.ui.width, self.ui.height - self.ui.status_height)
        self.ui.set_map(self.map)
        self.height = self.map.height
        self.width = self.map.width
        self.paths = np.full((self.height, self.width), PATH_LIMIT, dtype=int)
        self.alive = True
        self.enemy_spawn_rate = 0.1
        self.item_spawn_rate = 0.005
        self.actors = []
        self.items = []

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

    def move_enemies(self):
        in_grid = np.full((self.map.height, self.map.width), 1) 
        in_grid[self.player.y, self.player.x] = 0

        self.path_enemies(in_grid)
        for enemy in self.actors[1:]:
            nearby = compass(enemy.x, enemy.y)
            our_path = self.paths[enemy.y, enemy.x]

            if our_path > enemy.hearing_dist:
                continue

            for x, y in nearby:
                target = self.paths[y, x]
                if target == 0:
                    self.combat(enemy, self.player)
                elif target <= our_path and not self.actor_collision(enemy, x, y):
                    enemy.x = x
                    enemy.y = y
                    break

    def death(self, actor, target):
        self.ui.post_status(f"{actor.name} -> {target.name}: kill")
        if target == self.player:
            self.alive = False
        else:
            self.actors.remove(target)

    def combat(self, actor, target):
        target.hp = np.clip(target.hp - actor.damage, 0, 2**32, dtype=int)
        if target.hp > 0:
            self.ui.post_status(f"{actor.name} -> {target.name}: -{actor.damage}HP")
        else:
            self.death(actor, target)

    def actor_collision(self, actor, x, y):
        for target in self.actors:
            if target != actor and target.x == x and target.y == y:
                return target
        return None
    
    def item_collision(self, actor, x, y):
        for target in self.items:
            if target.x == x and target.y == y:
                return target
        return None
    
    def spawn_player(self):
        x, y = self.map.spawn()
        self.player = Player(x, y)
        self.actors = [self.player]

    def spawn_actors(self, enemy_count=1):
        x, y = self.map.spawn()
        probs = list(map(lambda d: d["prob"], ENEMIES))

        for i in range(0, enemy_count):
            enemy_kwargs = np.random.choice(ENEMIES, p=probs)
            x, y = self.map.spawn()
            enemy = Enemy(x, y, **enemy_kwargs)
            self.actors.append(enemy)

    def spawn_weapons(self, item_count=1):
        probs = list(map(lambda d: d["prob"], WEAPONS))

        for i in range(item_count):
            x, y = self.map.spawn()
            weapon_kwargs = np.random.choice(WEAPONS, p=probs)
            weapon = Weapon(x, y, **weapon_kwargs)
            self.items.append(weapon)

    def spawn_armor(self, item_count=1):
        probs = list(map(lambda d: d["prob"], ARMOR))

        for i in range(item_count):
            x, y = self.map.spawn()
            armor_kwargs = np.random.choice(ARMOR, p=probs)
            armor = Armor(x, y, **armor_kwargs)
            self.items.append(armor)

    def collision(self, actor, x, y):
        if self.map.collision(x, y):
            return True
        
        target_actor = self.actor_collision(actor, x, y)
        if target_actor:
            self.combat(actor, target_actor)
            return True
        
        target_item = self.item_collision(actor, x, y)
        if target_item:
            if isinstance(actor, Player):
                if isinstance(target_item, Weapon):
                    actor.weapon = target_item
                    actor.update_stats()
                elif isinstance(target_item, Armor):
                    actor.armor = target_item
                    actor.update_stats()
                self.ui.post_status(f"{actor.name}: +{target_item.name}")
                self.items.remove(target_item)
                return True
            
        return False
    
    def move_actor(self, actor, x, y):
        if not self.collision(actor, x, y):
            actor.x = x
            actor.y = y

    def run(self):
        self.spawn_player()
        self.spawn_actors(5)
        self.spawn_armor(2)
        self.spawn_weapons(4)
        self.move_enemies()

        while self.alive:
            self.ui.update(self.actors, self.items)
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.move_actor(
                self.player, new_x, new_y
            )
            self.move_enemies()
            if np.random.random() < self.enemy_spawn_rate:
                self.spawn_actors()
            if np.random.random() < self.item_spawn_rate:
                if np.random.random() < 0.5:
                    self.spawn_armor()
                else:
                    self.spawn_weapons()

        ch = self.ui.win.getch()
        while ch != ord("q"):
            self.ui.post_status("Died... hit q to quit")
            self.ui.update(self.actors, self.items)
            ch = self.ui.win.getch()