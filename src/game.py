import curses
from ui import UI
from player import Player
from map import Map

class Engine:
    def __init__(self, ui):
        self.ui = ui
        self.player = Player(2, 2)
        self.map = Map(self.ui.width, self.ui.height - self.ui.status_height)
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
    h = 16
    ui = UI(stdscr, h, w, 5)
    game = Engine(ui)
    game.run()

curses.wrapper(main)