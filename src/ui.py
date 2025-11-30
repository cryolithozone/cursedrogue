import curses
import sys
import numpy as np
from collections import deque

from map import WALL

class UI:
    def __init__(self, stdscr, h, w, status_h):
        curses.curs_set(0)
        stdscr.clear()
        self.begin_x = 0
        self.begin_y = 0
        self.height = h
        self.width = w
        self.win = curses.newwin(
            self.height, self.width, self.begin_y, self.begin_x
        )
        self.map = None
        self.status_height = status_h
        self.status = self.win.subwin(
            self.status_height, 
            self.width, 
            self.height - self.status_height, 
            self.begin_x
        )
        self.win.keypad(True)
        self.message_queue = deque()

    def set_map(self, ui_map):
        self.map = ui_map

    def update(self, actors, items):
        assert self.map, "No map!"
        self.win.clear()
        self.status.box()
        self.map.draw(self.win)
        self.draw_status(actors[0])
        for item in items:
            self.draw_item(item)
        for actor in actors:
            self.draw_actor(actor)
        self.win.refresh()

    def post_status(self, msg):
        if len(self.message_queue) == self.status_height - 2:
            self.message_queue.pop()
        self.message_queue.appendleft(msg)

    def draw_status(self, player):
        self.status.addstr(1, 1, f"{player.name}")
        self.status.addstr(2, 1, f"{player.hp}/{player.maxhp} HP")
        self.status.addstr(3, 1, f"{player.damage} DMG")
        self.status.addstr(4, 1, "Inv:")
        self.status.addstr(5, 1, f"{player.weapon.symbol if player.weapon else " "}")
        self.status.addstr(5, 2, f"{player.armor.symbol if player.armor else " "}")
        for y, message in enumerate(self.message_queue):
            self.status.addstr(y + 1, self.width // 2, message)

    def draw_actor(self, actor):
        assert self.map.map[actor.y, actor.x] != WALL, f"Attempted to draw actor inside a wall (at {actor.x},{actor.y})"
        self.win.addstr(actor.y, actor.x, actor.symbol, curses.A_BOLD)

    def draw_item(self, item):
        assert self.map.map[item.y, item.x] != WALL, f"Attempted to draw item inside a wall (at {item.x},{item.y})"
        self.win.addstr(item.y, item.x, item.symbol, curses.A_BOLD)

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