"""Session 14: a bullseye drawn by a function that calls itself. Write draw_bullseye."""

import pygame

pygame.init()

WIDTH = 640
HEIGHT = 400
PAPER = (244, 240, 230)
RED = (190, 40, 40)
WHITE = (255, 255, 255)
CENTRE_X = 320
CENTRE_Y = 200
BIGGEST = 180
STEP = 20


# this function goes here


screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(PAPER)
    draw_bullseye(screen, BIGGEST, RED, WHITE)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
