import pygame
import random
import re
import os
from os.path import join



class Player(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
    
        self.states = [[senti_stand_L, senti_walk_L ,senti_run_L], [senti_stand_R, senti_walk_R, senti_run_R]]

        self.image = senti_stand_L.convert_alpha()
        self.rect = self.image.get_frect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))
        self.hitbox = self.rect.inflate(-260,-140)

        # shooting
        self.shooting_mode = False
        self.shoot_time = 0
        self.can_shoot = False
        self.start_time = pygame.time.get_ticks()
        self.cooldown = 100

        # pace: 0 - stand, 1 - walk, 2 - run
        self.pace = 0
        self.facing = False
        self.direction = pygame.math.Vector2()

        # speed
        self.walk_speed = 300
        self.run_speed = 500
        self.speed = self.walk_speed

    def bullet_timer(self):
        if not self.can_shoot:
            current_time = pygame.time.get_ticks()
            if current_time - self.shoot_time >= self.cooldown:
                self.can_shoot = True

    def set_shooting_mode(self, state=True):
        if state:
            self.shooting_mode = True
            self.can_shoot = True
        else:
            self.shooting_mode = False
            self.can_shoot = False
        return state
        
    def update(self, dt):
        keys = pygame.key.get_pressed()
        player = self.hitbox

        # border
        if player.top <= 0:
            player.top = 0
        if player.bottom >= SCREEN_HEIGHT:
            player.bottom = SCREEN_HEIGHT
        if player.left <= 0:
            player.left = 0
        if player.right >= SCREEN_WIDTH:
            player.right = SCREEN_WIDTH

        # w a s d
        if pygame.key.get_pressed()[pygame.K_w] or pygame.key.get_pressed()[pygame.K_a] or pygame.key.get_pressed()[pygame.K_s] or pygame.key.get_pressed()[pygame.K_d]:
            if pygame.mouse.get_pressed()[2]:
                self.speed = self.run_speed
                self.pace = 2
            else:
                self.speed = self.walk_speed
                self.pace = 1
        else: 
            self.pace = 0
        

        if pygame.key.get_just_pressed()[pygame.K_a]:
            self.facing = 0
        elif pygame.key.get_just_pressed()[pygame.K_d]:
            self.facing = 1
        

        self.image = self.states[int(self.facing)][int(self.pace)]
        
        self.direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
        self.direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])    
        self.direction = self.direction.normalize() if self.direction else self.direction

        self.hitbox.center = self.rect.center
        self.rect.center += self.direction * self.speed * dt

        if (self.shooting_mode):
            if pygame.mouse.get_just_pressed()[0] and self.can_shoot:
                JingWeiBullet(self, *self.groups())
                
                self.can_shoot = False
                self.shoot_time = pygame.time.get_ticks()
        
            self.bullet_timer()
            

senti_stand_L = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_stand_L.png')), 0.50)
senti_walk_L = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_walk_L.png')), 0.50)
senti_run_L = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_run_L.png')), 0.50)

senti_stand_R = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_stand_R.png')), 0.50)
senti_walk_R = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_walk_R.png')), 0.50)
senti_run_R = pygame.transform.smoothscale_by(pygame.image.load(join('sprites', 'senti_run_R.png')), 0.50)

class JingWeiBullet(pygame.sprite.Sprite):
    def __init__(self, player, groups):
        super().__init__(groups)
        self.image = jingwei_bullet.convert_alpha()
        self.rect = self.image.get_frect(center=player.rect.center)
        self.hitbox = self.rect.copy()
        
        self.direction = pygame.Vector2(1, 0) if player.facing else pygame.Vector2(-1, 0)
        self.speed = 800

    def update(self, dt, target=None):
        self.rect.center += self.direction * self.speed * dt
        # if self.hitbox.colliderect(target.hitbox):
        #     self.kill()

jingwei_bullet = pygame.transform.scale(pygame.image.load(join('sprites', 'jingwei.png')), (80,80))


class SantaHats(pygame.sprite.Sprite):
    def __init__(self, groups):
        super().__init__(groups)
        self.image = pygame.transform.scale(santa_hat.convert_alpha(), (100,100))
        self.rect = self.image.get_frect(center=(random.randint(0, SCREEN_WIDTH), random.randint(0, SCREEN_HEIGHT)))
        self.hitbox = self.rect.inflate((-20,-20))

    def update(self, player):
        # screen.fill('red', self.hitbox)
        player_hitbox = player.hitbox
        if player_hitbox.colliderect(self.hitbox):
            self.kill()

santa_hat = pygame.image.load(join('sprites', 'santa_hat.png'))

# set up
os.environ["SDL_RENDER_SCALE_QUALITY"] = "linear"

pygame.init()

# unchanging vars
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
SCREEN_CAPTION = "Christmas With Senti & Fu Hua"

# VN
DIALOGUE_NAME_SIZE = 35
DIALOGUE_TEXT_SIZE = 25

MAIN_FONT = join('resources', 'HelloLori.ttf')

# cursor
cursor_img = pygame.transform.scale(pygame.image.load(join("main_sprites", "cursor.png")), (32,32))
hotspot = (0,0)
custom_cursor = pygame.cursors.Cursor(hotspot, cursor_img)
pygame.mouse.set_cursor(custom_cursor)

# colors
MAIN_FONT_COLOR = (95, 61, 61)
WHITE = (255, 255, 255)
# screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE | pygame.SCALED)
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.RESIZABLE | pygame.SCALED)

clock = pygame.time.Clock()
running = True

# plain surface
surf = pygame.Surface((100,200))
surf.fill('white')


# button
collect_hats_button = pygame.image.load(join('sprites', 'collect_hats_button.png')).convert_alpha()
collect_hats_button_rect = collect_hats_button.get_frect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))

jingwei = pygame.image.load(join('sprites', 'jingwei.png')).convert_alpha()
jingwei_rect = jingwei.get_frect(bottomleft=(20, SCREEN_HEIGHT-20))

# initial
x = 100
y = 200
yatta_appeared = False

# general
pygame.display.set_caption(SCREEN_CAPTION)