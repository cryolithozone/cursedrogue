import curses
import sys
import numpy as np
from ui import UI, Map
    
def main(stdscr):
    w = 27
    h = 17
    ui_map = Map()
    ui = UI(stdscr, ui_map, h, w, 5)

    p_x = 2
    p_y = 2

    while True:
        ui.update(p_y, p_x)
        new_y, new_x = ui.handle_input(p_y, p_x)
        p_y, p_x = ui_map.move_player(
            p_y, p_x, new_y, new_x
        )

curses.wrapper(main)