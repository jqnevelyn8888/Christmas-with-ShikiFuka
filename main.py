from config import *
# from controls import wasd
from collect_hats import collect_hats
from shooter import shooter
from story import StoryMode

game_start = False

collect_hats_start = False
shooter_start = False
story_start = False

all_sprites = pygame.sprite.Group()

player = Player(all_sprites)

VN = StoryMode("test.txt")


while running:
    dt = clock.tick(60) / 1000 
    
    # event loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # ----- draw the game -----
    screen.fill("pink")

    # button
    if not game_start: 
        screen.blit(collect_hats_button, collect_hats_button_rect)

    # start the game
    if pygame.mouse.get_pressed()[0] and collect_hats_button_rect.collidepoint(pygame.mouse.get_pos()):
        game_start = True

    # G A M E
    if game_start:
        # all_sprites.update(dt)

        
        VN.play()
        
        # if not player.shooting_mode: 
        #     shooter(player, dt)
            
        # collect_hats(screen, player)
        # all_sprites.draw(screen)

    # display the drawings
    pygame.display.update()

pygame.quit()