import curses
import sys
import numpy as np
from ui import UI, Map
from player import Player

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.player = Player(2, 2)
        self.map = Map()
        self.ui.set_map(self.map)

    def run(self):
        while True:
            self.ui.update(self.player)
            new_y, new_x = self.ui.handle_input(self.player.y, self.player.x)
            self.map.move_player(
                self.player, new_y, new_x
            )
    
def main(stdscr):
    w = 27
    h = 17
    ui_map = Map()
    ui = UI(stdscr, h, w, 5)
    game = Engine(ui)
    game.run()

curses.wrapper(main)