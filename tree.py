"""Session 14: a tree made of smaller trees. UP adds a level, DOWN takes one away."""

import pygame

pygame.init()

WIDTH = 640
HEIGHT = 400
SKY = (214, 234, 244)
BARK = (110, 74, 44)
LEAF = (40, 112, 56)
LEAF_SIZE = 4
MIDDLE = 320
GROUND = 390
TRUNK_TOP = 300
SPREAD = 150
RISE = 90
MOST_DEPTH = 8


def draw_tree(screen, x, y, spread, rise, depth):
    """Draw a leaf if depth is 0, or two branches with a smaller tree on each."""
    if depth == 0:
        pygame.draw.circle(screen, LEAF, (x, y), LEAF_SIZE)
    else:
        left_x = x - spread
        right_x = x + spread
        top_y = y - rise

        pygame.draw.line(screen, BARK, (x, y), (left_x, top_y), depth + 1)
        pygame.draw.line(screen, BARK, (x, y), (right_x, top_y), depth + 1)

        draw_tree(screen, left_x, top_y, spread / 2, rise * 0.7, depth - 1)
        draw_tree(screen, right_x, top_y, spread / 2, rise * 0.7, depth - 1)


screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
depth = 1

running = 1
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = 0

        up = event.type == pygame.KEYDOWN and event.key == pygame.K_UP
        down = event.type == pygame.KEYDOWN and event.key == pygame.K_DOWN

        if up and depth < MOST_DEPTH:
            depth = depth + 1
            print(f"depth {depth}")
        if down and depth > 0:
            depth = depth - 1
            print(f"depth {depth}")

    screen.fill(SKY)
    pygame.draw.line(screen, BARK, (MIDDLE, GROUND), (MIDDLE, TRUNK_TOP), depth + 2)
    draw_tree(screen, MIDDLE, TRUNK_TOP, SPREAD, RISE, depth)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
