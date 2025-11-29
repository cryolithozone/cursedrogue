import curses
import sys
import numpy as np
from ui import UI, MAP

def move_player(p_y, p_x, t_y, t_x):
    if MAP[t_y, t_x] != "#":
        return t_y, t_x
    else:
        return p_y, p_x
    
def main(stdscr):
    w = 27
    h = 17
    ui = UI(stdscr, h, w, 5)

    p_x = 2
    p_y = 2

    while True:
        ui.update(p_y, p_x)
        new_y, new_x = ui.handle_input(p_y, p_x)
        p_y, p_x = move_player(
            p_y, p_x, new_y, new_x
        )

curses.wrapper(main)