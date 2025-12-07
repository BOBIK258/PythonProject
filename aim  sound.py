import pygame
import random

pygame.init()

width, height = 800, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Круги')

clock = pygame.time.Clock()
FPS = 60

WHITE = (255, 255, 255)
RED = (150, 0, 0)
BLACK = (0, 0, 0)
GREEN = (0, 150, 0)

click_sound = pygame.mixer.Sound('music/mixkit-arcade-game-jump-coin-216.wav')
miss_sound = pygame.mixer.Sound('music/mixkit-poker-card-flick-2002.wav')
over_sound = pygame.mixer.Sound('music/mixkit-arcade-retro-game-over-213.wav')

circle_radius = 30
circles = []
spawn_time = 0
circle_lifespan = 180

score = 0
font = pygame.font.Font(None, 36)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = event.pos
            for circle in circles:
                x, y, _ = circle
                if (mouse_x - x) ** 2 + (mouse_y - y) ** 2 <= circle_radius ** 2:
                    circles.remove(circle)
                    click_sound.play()
                    score += 1
                    break

            else:
                miss_sound.play()

    if len(circles) > 5:
        over_sound.play()

    spawn_time += 1
    if spawn_time > 30:
        x = random.randint(circle_radius, width - circle_radius)
        y = random.randint(circle_radius, height - circle_radius)
        circles.append([x, y, 0])
        spawn_time = 0


    for circle in circles:
        circle[2] += 1
    circles = [circle for circle in circles if circle[2] < circle_lifespan]

    window.fill(WHITE)
    for circle in circles:
        pygame.draw.circle(window, RED, (circle[0], circle[1]), circle_radius)
    score_text = font.render(f'Score: {score}', True, BLACK)
    window.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()