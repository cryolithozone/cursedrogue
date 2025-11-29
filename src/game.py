import curses
import sys
import numpy as np
from ui import UI, Map
from player import Player
    
def main(stdscr):
    w = 27
    h = 17
    ui_map = Map()
    ui = UI(stdscr, ui_map, h, w, 5)

    player = Player(2, 2)

    while True:
        ui.update(player)
        new_y, new_x = ui.handle_input(player.y, player.x)
        ui_map.move_player(
            player, new_y, new_x
        )

curses.wrapper(main)