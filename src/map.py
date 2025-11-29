import numpy as np
import random

WALL = "#"
SPACE = " "

def compass(x, y, offset=1):
    return [
        [x, y - offset], # north
        [x, y + offset], # south
        [x + offset, y], # east
        [x - offset, y], # west
    ]

class Map:
    def __init__(self, w, h):
        self.width = w
        self.height = h
        grid = self.make_grid()
        dead_ends = self.hunt_and_kill(grid)
        grid = self.sample_rooms(grid, dead_ends, 4, int(len(dead_ends) * 0.6))
        self.hunt_and_kill(grid)
        self.render_map(grid)

    def spawn(self):
        while True:
            y = np.random.randint(0, self.height)
            x = np.random.randint(0, self.width)
            if self.map[y, x] == SPACE:
                return x, y

    def sample_rooms(self, grid, dead_ends, size, count):
        grid = self.make_grid()
        for x, y in random.sample(dead_ends, count):
            if x < self.width - size and y < self.height - size:
                self.make_room(grid, x, y, size)
        return grid
    
    def make_grid(self):
        return np.full((self.height, self.width), WALL, dtype=str)
    
    def make_room(self, grid, x, y, size):
        for row in range(y, y+size):
            for col in range(x, x+size):
                grid[row, col] = SPACE

    def find_coord(self, grid):
        for y in range(1, self.height, 2):
            for x in range(1, self.width, 2):
                if grid[y, x] != WALL: continue

                found = self.neighbors(grid, x, y)
                for found_x, found_y in found:
                    if grid[found_y, found_x] == SPACE:
                        return [(x, y), (found_x, found_y)]
        return None
    
    def inbounds(self, x, y):
        return x >= 0 and x < self.width and y >= 0 and y < self.height
    
    def neighbors(self, grid, x, y):
        points = compass(x, y, 2)
        result = []
        for x, y in points:
            if self.inbounds(x, y):
                result.append((x, y))
        return result
    
    def neighbor_walls(self, grid, x, y):
        neighbors = self.neighbors(grid, x, y)
        result = []
        for x, y in neighbors:
            if grid[y, x] == WALL:
                result.append((x, y))
        return result
    
    def hunt_and_kill(self, grid):
        on_x = 1
        on_y = 1
        dead_ends = []

        while True:
            n_walls = self.neighbor_walls(grid, on_x, on_y)
            if len(n_walls) == 0:
                dead_ends.append((on_x, on_y))
                # I think this procedure finds cells to carve?
                to_carve = self.find_coord(grid)
                if to_carve == None:
                    break
                on_x, on_y = to_carve[0]
                found_x, found_y = to_carve[1]
                grid[on_y, on_x] = SPACE
                row = (on_y + found_y) // 2
                col = (on_x + found_x) // 2
                grid[row, col] = SPACE
            else:
                random_x, random_y = random.choice(n_walls)
                grid[random_y, random_x] = SPACE
                row = (random_y + on_y) // 2
                col = (random_x + on_x) // 2
                grid[row, col] = SPACE
                on_x, on_y = random_x, random_y

        return dead_ends
    
    def render_map(self, grid):
        self.map = np.full((self.height, self.width), WALL, dtype=str)
        for y, col in enumerate(grid):
            for x, char in enumerate(col):
                self.map[y, x] = char

    def move_player(self, player, t_y, t_x):
        if self.map[t_y, t_x] != "#":
            player.y = t_y
            player.x = t_x

    def draw(self, win):
        for y, row in enumerate(self.map):
            win.addstr(y, 0, "".join(row))
