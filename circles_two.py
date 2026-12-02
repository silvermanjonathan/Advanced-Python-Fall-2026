"""Session 14: circles inside circles, two smaller circles inside every circle."""

import pygame

pygame.init()

WIDTH = 640
HEIGHT = 400
PAPER = (244, 240, 230)
INK = (14, 77, 82)
THICK = 3
CENTRE_X = 320
CENTRE_Y = 200
BIGGEST = 160
SMALLEST = 10


def draw_circles(screen, x, y, radius):
    """Draw a circle, then a circle half as big inside each of its two sides."""
    if radius >= SMALLEST:
        pygame.draw.circle(screen, INK, (x, y), radius, THICK)
        draw_circles(screen, x + radius / 2, y, radius / 2)
        draw_circles(screen, x - radius / 2, y, radius / 2)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

    screen.fill(PAPER)
    draw_circles(screen, CENTRE_X, CENTRE_Y, BIGGEST)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
