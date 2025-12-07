import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Автоматическое движение")
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)

rect_x = 50
rect_y = 300
rect_width = 60
rect_height = 40
speed_x = 5

clock = pygame.time.Clock()
FPS = 30

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    rect_x += speed_x
    if rect_x + rect_width > 800 or rect_x < 0:
        speed_x = -speed_x

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and rect_x > 0:
        rect_x -= speed_x
    if keys[pygame.K_RIGHT] and rect_x + rect_width < 800:
        rect_x += speed_x
    if keys[pygame.K_UP] and rect_y > 0:
        rect_y -= speed_x
    if keys[pygame.K_DOWN] and rect_y + rect_height < 600:
        rect_y += speed_x

    screen.fill(WHITE)
    pygame.draw.rect(screen, BLUE, (rect_x, rect_y, rect_width, rect_height))
    pygame.display.flip()

    clock.tick(FPS)