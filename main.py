import pygame

pygame.init()

screen = pygame.display.set_mode((800, 400))
bg = pygame.image.load('data/imgs/mountains-background-game-vector.jpg')
pygame.display.set_caption("Dangerous Adventure")

isRunning = True

while isRunning:

    screen.blit(bg, (0, 0))

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
            pygame.quit()