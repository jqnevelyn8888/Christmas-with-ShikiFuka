from config import *

class StoryMode:
    def __init__(self, txt):
        self.txt = txt
        self.lines = []

        self.script_idx = 0

        self.cooldown = 500
        self.can_click = False
        self.click_time = pygame.time.get_ticks()

        self.load_resources()
        self.process()

    def load_resources(self):
        self.dialogue_box = pygame.transform.scale_by(pygame.image.load(join('VN_sprites', 'dialogue_box.png')).convert_alpha(), 0.8)
        self.dialogue_box_rect = self.dialogue_box.get_frect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT-120))

        self.name_box = pygame.transform.scale_by(pygame.image.load(join('VN_sprites', 'name_box.png')).convert_alpha(), 0.3)
        self.name_box_rect = self.name_box.get_frect(center=(self.dialogue_box_rect.x+250, self.dialogue_box_rect.y+15))


    def process(self):
        with open(self.txt, "r", encoding="utf-8") as file:
            for line in file:
                if line:
                    name_pattern = re.compile(r"^\[(.*?),\s*(.*?),\s*(.*?),(.*?)\]\s*`(.*)`\s(.*)$")
                    match = name_pattern.match(line)
                    if match:
                        display_name, expression, type, dialogue, others = match.groups()
                        self.lines.append([display_name, expression, type, dialogue])
                        # print("name: ", display_name)
                        # print("expression: ", expression)
                        # print("type: ", type)
                        # print("dialogue: ", dialogue)
                    else:
                        print("COMMAND:", line.strip())
                    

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
        font = pygame.font.Font(MAIN_FONT, DIALOGUE_NAME_SIZE)
        display_name = font.render(name, True, WHITE)
        
        screen.blit(self.name_box, self.name_box_rect)
        screen.blit(display_name, (self.name_box_rect.x+30, self.name_box_rect.y+20))

    def show_dialogue(self, line):
        screen.blit(self.dialogue_box, self.dialogue_box_rect)

        font = pygame.font.Font(MAIN_FONT, DIALOGUE_TEXT_SIZE)
        dialogue = font.render(line, True, MAIN_FONT_COLOR, wraplength=int(self.dialogue_box_rect.right-200))
        screen.blit(dialogue, (self.dialogue_box_rect.x + 50, self.dialogue_box_rect.y + 60))

    def show_character(self, sprite, expression):
        character = pygame.transform.scale(pygame.image.load(join("VN_sprites", sprite, expression+".png")).convert_alpha(), (900,1200))
        character_rect = character.get_frect(center=(self.dialogue_box_rect.x, self.dialogue_box_rect.y+100))

        screen.blit(character, character_rect)

    def play(self):
        self.controls()

        line_info = self.lines[self.script_idx]
        name, expression, sprite, dialogue = line_info

        self.show_character(sprite, expression)
        self.show_dialogue(dialogue)
        self.show_name(name)
        
        



    