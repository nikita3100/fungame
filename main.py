import pygame
clock = pygame.time.Clock()

pygame.init()

screen = pygame.display.set_mode((800, 400))
bg = pygame.image.load('data/imgs/mountains-background-game-vector.jpg')
player = pygame.image.load('data/models/right/5.png')
pygame.display.set_caption("Dangerous Adventure")


# walking animation

walk_right = [
    pygame.image.load('data/models/right/5.png'),
    pygame.image.load('data/models/right/6.png'),
    pygame.image.load('data/models/right/7.png'),
    pygame.image.load('data/models/right/8.png')
]

walk_left = [
    pygame.image.load('data/models/left/1.png'),
    pygame.image.load('data/models/left/2.png'),
    pygame.image.load('data/models/left/3.png'),
    pygame.image.load('data/models/left/4.png'),
]

player_anim_count = 0
player_speed = 5
player_x = 0
bg_x = 0
player_y = 290
player_jump_count = 5
isRight = True
isJump = False



bg_sound = pygame.mixer.Sound('data/sounds/BG.mp3')
bg_sound.set_volume(0.2)
bg_sound.play()
isRunning = True

while isRunning:

    screen.blit(bg, (bg_x, 0))
    screen.blit(bg, (bg_x + 800, 0))

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        screen.blit(walk_left[player_anim_count], (player_x, player_y))
        isRight = False
    elif keys[pygame.K_RIGHT]:
        screen.blit(walk_right[player_anim_count], (player_x, player_y))
        isRight = True
    else:
        if isRight:
            screen.blit(walk_right[0], (player_x, player_y))
        else:
            screen.blit(walk_left[0], (player_x, player_y))
    # rh the button the player pressed
    if keys[pygame.K_LEFT] and player_x > 50:
        player_x -= player_speed
    elif keys[pygame.K_RIGHT] and player_x < 700:
        player_x += player_speed

    # jump
    if not isJump:
        if keys[pygame.K_SPACE]:
            isJump = True
    else:
        if player_jump_count >= -5:
            if player_jump_count > 0:
                player_y -= (player_jump_count ** 2) / 2
            else:
                player_y += (player_jump_count ** 2) / 2
            player_jump_count -= 1
        else:
            isJump = False
            player_jump_count = 5

    if player_anim_count == 3:
        player_anim_count = 0
    else:
        player_anim_count += 1


    bg_x -= 2

    if bg_x == -800:
        bg_x = 0

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
            pygame.quit()

    # number of frames per second
    clock.tick(20)