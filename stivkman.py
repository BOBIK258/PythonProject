import pygame

pygame.init()

WIDTH, HEIGHT = 800, 600
window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Моё первое окно в Pygame")

WHITE = (255, 255, 255)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    window.fill(WHITE)
    pygame.draw.circle(window, (255, 255, 0), (400, 150), 50)
    pygame.draw.line(window, (255, 255, 0), (400, 225), (350, 300), 20)
    pygame.draw.line(window, (255, 255, 0), (400, 225), (450, 300), 20)
    pygame.draw.line(window, (0, 0, 255), (400, 200), (400, 350), 20)
    pygame.draw.line(window, (0, 200, 0), (400, 350), (355, 425), 20)
    pygame.draw.line(window, (0, 200, 0), (400, 350), (445, 425), 20)

    pygame.display.flip()

pygame.quit()