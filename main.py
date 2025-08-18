import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
screen.fill((122, 124, 128))
pygame.display.set_caption("Dangerous Adventure")

isRunning = True

while isRunning:

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            isRunning = False
            pygame.quit()