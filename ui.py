import curses
import sys
import numpy as np

class Map:
    def __init__(self):
        self.map = np.array([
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

    def move_player(self, p_y, p_x, t_y, t_x):
        if self.map[t_y, t_x] != "#":
            return t_y, t_x
        else:
            return p_y, p_x

    def draw(self, win):
        for y, row in enumerate(self.map):
            win.addstr(y, 0, "".join(row))

class UI:
    def __init__(self, stdscr, ui_map, h, w, status_h):
        curses.curs_set(0)
        stdscr.clear()
        self.begin_x = 0
        self.begin_y = 0
        self.height = h
        self.width = w
        self.win = curses.newwin(
            self.height, self.width, self.begin_y, self.begin_x
        )
        self.map = ui_map
        self.status_height = status_h
        self.status = self.win.subwin(
            self.status_height, 
            self.width, 
            self.height - self.status_height, 
            self.begin_x
        )
        self.win.keypad(True)

    def update(self, p_y, p_x):
        self.win.clear()
        self.status.box()
        self.map.draw(self.win)
        self.draw_status()
        self.draw_player(p_y, p_x)
        self.win.refresh()

    def draw_status(self):
        self.status.addstr(1, 1, "Stats")

    def draw_player(self, p_y, p_x):
        self.win.addstr(p_y, p_x, "∀", curses.A_BOLD)

    def handle_input(self, y, x):
        ch = self.win.getch()

        if ch == ord('q'):
            sys.exit(0)
        elif ch == curses.KEY_UP or ch == ord('w'):
            y = (y - 1) % self.height
        elif ch == curses.KEY_DOWN or ch == ord('s'):
            y = (y + 1) % self.height
        elif ch == curses.KEY_RIGHT or ch == ord('d'):
            x = (x + 1) % self.width
        elif ch == curses.KEY_LEFT or ch == ord('a'):
            x = (x - 1) % self.width

        return y, x