import curses
from ui import UI
from engine import Engine

def main(stdscr):
    w = 57
    h = 34
    ui = UI(stdscr, h, w, 9)
    game = Engine(ui)
    game.run()

curses.wrapper(main)