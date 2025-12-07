import pygame
import sys

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption('Кнопка и текст')

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (180, 180, 180)
DARK_GRAY = (100, 100, 100)

font = pygame.font.Font(None, 36)

backgorund_color = WHITE

button = {
    'dont_press': pygame.Rect(300, 250, 200, 50),
}

buttons_text = {
    'dont_press': font.render('Не нажимай', True, BLACK),
}

running = True
screen.fill(backgorund_color)
while running:

    for name, rect in button.items():
        pygame.draw.rect(screen, GRAY, rect)
        screen.blit(buttons_text[name], (rect.x + 10, rect.y + 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if button['dont_press'].collidepoint(event.pos):
                text = font.render(f'Привет мир!', True, BLACK)
                screen.blit(text, (300, 50))

    for name, rect in button.items():
        if rect.collidepoint(pygame.mouse.get_pos()):
            pygame.draw.rect(screen, DARK_GRAY, rect)
        else:
            pygame.draw.rect(screen, GRAY, rect)
        screen.blit(buttons_text[name], (rect.x + 10, rect.y + 10))

    pygame.display.flip()