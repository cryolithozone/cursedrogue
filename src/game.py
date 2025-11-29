import curses
from ui import UI
from engine import Engine

def main(stdscr):
    w = 27
    h = 16
    ui = UI(stdscr, h, w, 5)
    game = Engine(ui)
    game.run()

curses.wrapper(main)