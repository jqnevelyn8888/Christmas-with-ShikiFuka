from config import *

yatta = pygame.image.load(join('sprites', 'YATTA.png')).convert_alpha()
yatta_rect = yatta.get_frect(center=(SCREEN_WIDTH/2, SCREEN_HEIGHT/2))

hats = pygame.sprite.Group()

for i in range(20):
    SantaHats(hats)

def collect_hats(screen, player): # player class

    hats.update(player)
    hats.draw(screen)

    if len(hats)==0:
        screen.blit(yatta, yatta_rect)
