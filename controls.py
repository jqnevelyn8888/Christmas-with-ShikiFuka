from config import *

def wasd(dt):
    global player_direction
    keys = pygame.key.get_pressed()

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

    player_direction.x = int(keys[pygame.K_d]) - int(keys[pygame.K_a])
    player_direction.y = int(keys[pygame.K_s]) - int(keys[pygame.K_w])
    player_direction = player_direction.normalize() if player_direction else player_direction
    player.center += player_direction * player_speed * dt
    # print((player_direction * player_speed).magnitude())

    # if keys[pygame.K_w]:
    #     player.y -= player_speed * dt
    # if keys[pygame.K_a]:
    #     player.x -= player_speed * dt
    # if keys[pygame.K_s]:
    #     player.y += player_speed * dt
    # if keys[pygame.K_d]:
    #     player.x += player_speed * dt