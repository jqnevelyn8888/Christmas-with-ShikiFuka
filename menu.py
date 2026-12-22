from config import *

from story import StoryMode

from enum import Enum, auto

class Menu(Enum):
    MAIN = auto()
    ESC = auto()
    SHOOTER = auto()
    VN = auto()

class Button:
    def __init__(self, image_path, pos, dest=None):
        self.enabled = pygame.image.load(image_path).convert_alpha()
        self.disabled = pygame.transform.grayscale(self.enabled)

        self.image = self.disabled.copy()
        self.rect = self.image.get_frect(center=pos)
        self.activated = False

        self.dest = dest

    def activate(self):
        self.image = self.enabled
        self.activated = True

    def deactivate(self):
        self.image = self.disabled
        self.activate = False
        


class MainMenu:
    def __init__(self, game):
        self.game = game

        self.load_resouces()
        self.start.activate()

        # testing ----
        # self.load.activate()
        # self.play.activate()
        # self.gallery.activate()
        # ----

        self.buttons = [self.start, self.load, self.play, self.gallery]
        
    def load_resouces(self):
        self.background_1 = pygame.image.load(join('main_menu_sprites', 'main_menu_bg.png')).convert_alpha()

        # btns
        self.start = Button(join('main_menu_sprites', 'start_btn.png'), (720,400), StoryMode("scene1.txt"))
        self.load = Button(join('main_menu_sprites', 'load_btn.png'), (1050,400))
        self.play = Button(join('main_menu_sprites', 'play_btn.png'), (720,600))
        self.gallery = Button(join('main_menu_sprites', 'gallery_btn.png'), (1050,600))

    def snow_falling(self):
        pass
        

    def display_buttons(self):
        for btn in self.buttons:
            screen.blit(btn.image, btn.rect)

            mouse_pressed = pygame.mouse.get_just_pressed()

            if mouse_pressed[0] and btn.rect.collidepoint(pygame.mouse.get_pos()) and btn.activated:
                self.game.change_scene(btn.dest)
                


    def show(self):
        
        screen.blit(self.background_1, (0,0))
        self.display_buttons()

class StoryMenu():
    def __init__(self, VN):
        self.log = []
        