import curses
import sys
import numpy as np

MAP = np.array([
    list("####################"),
    list("#     ##############"),
    list("##      ############"),
    list("######        ######"),
    list("############# ######"),
    list("############# ######"),
    list("############# ######"),
    list("########      ######"),
    list("########      ######"),
    list("####################"),
], dtype=str)

def draw_map(win):
    for y, row in enumerate(MAP):
        win.addstr(y, 0, "".join(row))

def draw_status(status):
    status.addstr(1, 1, "PLAYER STATS")

def draw_player(win, p_y, p_x):
    win.addstr(p_y, p_x, "∀", curses.A_BOLD)

def update(win, status, p_y, p_x):
    win.clear()
    status.box()
    draw_map(win)
    draw_status(status)
    draw_player(win, p_y, p_x)
    win.refresh()

def create_ui(stdscr, w, h, status_h):
    curses.curs_set(0)
    stdscr.clear()
    begin_x = 0
    begin_y = 0
    win = curses.newwin(h, w, begin_y, begin_x)
    status = win.subwin(status_h, w, h - status_h, begin_x)
    win.keypad(True)
    return win, status

def move_player(p_y, p_x, t_y, t_x):
    if MAP[t_y, t_x] != "#":
        return t_y, t_x
    else:
        return p_y, p_x
    
def handle_input(win, y, x, w, h):
    ch = win.getch()

    if ch == ord('q'):
        sys.exit(0)
    elif ch == curses.KEY_UP or ch == ord('w'):
        y = (y - 1) % h
    elif ch == curses.KEY_DOWN or ch == ord('s'):
        y = (y + 1) % h
    elif ch == curses.KEY_RIGHT or ch == ord('d'):
        x = (x + 1) % w
    elif ch == curses.KEY_LEFT or ch == ord('a'):
        x = (x - 1) % w

    return y, x

def main(stdscr):
    w = 27
    h = 17
    win, status = create_ui(stdscr, w, h, 5)
    p_x = 3
    p_y = 3

    while True:
        update(win, status, p_y, p_x)
        new_y, new_x = handle_input(
            win, p_y, p_x, w, h
        )
        p_y, p_x = move_player(
            p_y, p_x, new_y, new_x
        )

curses.wrapper(main)