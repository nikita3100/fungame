import pygame
clock = pygame.time.Clock()

pygame.init()

screen = pygame.display.set_mode((800, 400))
bg = pygame.image.load('data/imgs/mountains-background-game-vector.jpg').convert_alpha()
player = pygame.image.load('data/models/right/5.png').convert_alpha()
pygame.display.set_caption("Dangerous Adventure")
ghost = pygame.image.load('data/models/ghost/ghost.png').convert_alpha()


# walking animation

walk_right = [
    pygame.image.load('data/models/right/5.png').convert_alpha(),
    pygame.image.load('data/models/right/6.png').convert_alpha(),
    pygame.image.load('data/models/right/7.png').convert_alpha(),
    pygame.image.load('data/models/right/8.png').convert_alpha(),
]

walk_left = [
    pygame.image.load('data/models/left/1.png').convert_alpha(),
    pygame.image.load('data/models/left/2.png').convert_alpha(),
    pygame.image.load('data/models/left/3.png').convert_alpha(),
    pygame.image.load('data/models/left/4.png').convert_alpha(),
]

player_anim_count = 0
player_speed = 5
player_x = 0
bg_x = 0
player_y = 290
player_jump_count = 7
isRight = True
isJump = False

# ghost timer
ghost_timer = pygame.USEREVENT + 1
pygame.time.set_timer(ghost_timer, 2500)

ghost_list_in_game = []


bg_sound = pygame.mixer.Sound('data/sounds/BG.mp3')
bg_sound.set_volume(0.2)
bg_sound.play()
isRunning = True
gameplay = True


label = pygame.font.Font('data/fonts/Paper Cuts 2.ttf', 25)
lose_label = label.render('Game Over!', False, (252, 3, 3))
restart_label = label.render('Restarting?', False, (0, 255, 21))
restart_label_rect = restart_label.get_rect(topleft=(280, 240))

bullet = pygame.image.load('data/models/other/bullet.png').convert_alpha()
bullets = []

score = 0

while isRunning:

    score_label = label.render('Score: ' + str(score), False, (234, 0, 242))

    screen.blit(bg, (bg_x, 0))
    # screen.blit(bg, (bg_x + 800, 0))

    if gameplay:

        screen.blit(score_label,(600, 0))

        # hitbox
        player_rect = walk_left[0].get_rect(topleft=(player_x, player_y))

        if ghost_list_in_game:
            for (i, el) in enumerate(ghost_list_in_game):
                screen.blit(ghost, el)
                el.x -= 3

                if el.x  < -20:
                    ghost_list_in_game.pop(i)

                if player_rect.colliderect(el):
                    gameplay = False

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
            if player_jump_count >= -7:
                if player_jump_count > 0:
                    player_y -= (player_jump_count ** 2) / 2
                else:
                    player_y += (player_jump_count ** 2) / 2
                player_jump_count -= 1
            else:
                isJump = False
                player_jump_count = 7

        if player_anim_count == 3:
            player_anim_count = 0
        else:
            player_anim_count += 1

        # bg_x -= 2
        #
        # if bg_x == -800:
        #     bg_x = 0

        if bullets:
            for (i, el) in enumerate(bullets):
                screen.blit(bullet, (el.x, el.y))
                el.x += 15

                if el.x > 850:
                    bullets.pop(i)

                if ghost_list_in_game:
                    for (index, g) in enumerate(ghost_list_in_game):
                        if el.colliderect(g):
                            ghost_list_in_game.pop(index)
                            bullets.pop(i)
                            score += 1

    else:
        bg_sound.stop()
        screen.fill((0, 0, 0))
        screen.blit(lose_label, (280, 180))
        screen.blit(restart_label, (280, 240))


        mouse = pygame.mouse.get_pos()
        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gameplay = True
            player_x = 0
            ghost_list_in_game.clear()
            bg_sound.play()
            bullets.clear()
            score = 0

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
            pygame.quit()
        # if the timer goes off
        if event.type == ghost_timer:
            ghost_list_in_game.append(ghost.get_rect(topleft=(850, 300)))
        if gameplay and event.type == pygame.KEYUP and event.key == pygame.K_f:
            bullets.append(bullet.get_rect(topleft=(player_x + 30, player_y + 10)))

    # number of frames per second
    clock.tick(30)