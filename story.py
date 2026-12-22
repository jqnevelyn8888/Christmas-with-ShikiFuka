from config import *
import re

class StoryMode:
    def __init__(self, txt):
        self.sprite_cache = {}

        self.txt = txt
        self.lines = []

        self.script_idx = 0

        self.cooldown = 500
        self.can_click = False
        self.click_time = pygame.time.get_ticks()

        self.load_resources()
        self.process()
        self.preload_sprites()

    def load_resources(self):
        self.name_font = pygame.font.Font(MAIN_FONT, DIALOGUE_NAME_SIZE)
        self.text_font = pygame.font.Font(MAIN_FONT, DIALOGUE_TEXT_SIZE)


        self.dialogue_box = pygame.transform.scale_by(pygame.image.load(join('VN_sprites', 'dialogue_box.png')).convert_alpha(), 0.8)
        self.dialogue_box_rect = self.dialogue_box.get_frect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT-120))

        self.name_box = pygame.transform.scale_by(pygame.image.load(join('VN_sprites', 'name_box.png')).convert_alpha(), 0.3)
        self.name_box_rect = self.name_box.get_frect(center=(self.dialogue_box_rect.x+250, self.dialogue_box_rect.y+15))


    def process(self):
        with open(self.txt, "r", encoding="utf-8") as file:
            for line in file:
                if line:
                    pattern = re.compile(r"^\[(.*?),\s*(.*?),\s*(.*?),\s*(.*?)\]\s*`(.*)`\s*(.*)$")
                    match = pattern.match(line)
                    if match:
                        display_name, expression, type, position, dialogue, others = match.groups()
                        others = "NONE" if not others else self.process_others(others)
                        self.lines.append([display_name, expression, type, position, dialogue, others])

                    else:
                        print("COMMAND:", line.strip())

    def get_sprite(self, sprite, expression):
        key = (sprite, expression)
        if key not in self.sprite_cache:
            self.sprite_cache[key] = pygame.transform.smoothscale(pygame.image.load(join("VN_sprites", sprite, expression+".png")).convert_alpha(), (900,1200))
        return self.sprite_cache[key]

    def preload_sprites(self):
        for display_name, expression, type, position, dialogue, others in self.lines:
            self.get_sprite(type, expression)
            if others!="NONE":
                for char in others:
                    _, exp, spr, _ = char.split(",")
                    self.get_sprite(spr,exp)
        

    def process_others(self, other_characters):
        if other_characters=="NONE":
            return
        character_details = other_characters.split(";")

        for i, char in enumerate(character_details):
            character_details[i] = char.replace(" ", "").replace("[", "").replace("]", "")
        return character_details

    def show_others(self, character_details):
        if character_details == "NONE":
            return
        for char in character_details:
            display_name, expression, sprite, position = char.split(",") 
            self.show_character(sprite, expression, position)

    def process_position(self, position):
        if position == "RIGHT":
            return self.dialogue_box_rect.x, SCREEN_HEIGHT-50
        elif position == "LEFT":
            return self.dialogue_box_rect.x + 1000, SCREEN_HEIGHT-50
        else:
            return SCREEN_WIDTH/2-50, SCREEN_HEIGHT-50

    def delay(self):
            if not self.can_click:
                self.current_time = pygame.time.get_ticks()
                if self.current_time - self.click_time >= self.cooldown:
                    self.can_click = True

    def controls(self):
        if self.can_click and pygame.mouse.get_just_pressed()[0]:
            self.script_idx += 1
            self.can_click = False
            self.click_time = pygame.time.get_ticks()
        self.delay()

    def show_name(self, name):
        display_name = self.name_font.render(name, True, WHITE)
        
        screen.blit(self.name_box, self.name_box_rect)
        screen.blit(display_name, (self.name_box_rect.x+30, self.name_box_rect.y+20))

    def show_dialogue(self, line):
        screen.blit(self.dialogue_box, self.dialogue_box_rect)

        dialogue = self.text_font.render(line, True, MAIN_FONT_COLOR, wraplength=int(self.dialogue_box_rect.right-200))
        screen.blit(dialogue, (self.dialogue_box_rect.x + 50, self.dialogue_box_rect.y + 60))

    def show_character(self, sprite, expression, position):
        x, y = self.process_position(position)
        character = self.get_sprite(sprite, expression)
        screen.blit(character, character.get_frect(center=(x, y)))

    def show(self):
        
        
        screen.fill('pink')
        self.controls()

        if self.script_idx == len(self.lines):
            return True

        line_info = self.lines[self.script_idx]
        name, expression, sprite, position, dialogue, other_characters = line_info

        self.show_others(other_characters)
        self.show_character(sprite, expression, position)
        self.show_dialogue(dialogue)
        self.show_name(name)

        
        
        



    