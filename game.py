from config import *
from menu import MainMenu

class Game:
    def __init__(self):
        self.running = True
        self.scene = MainMenu(self)

    def change_scene(self, new_scene):
        self.scene = new_scene

    def run(self):
        while self.running:
            
            dt = clock.tick(60) / 1000

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

            self.scene.show()

            pygame.display.update()

        