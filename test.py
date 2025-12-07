import random
import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Игра на двоих')

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
GRAY = (180, 180, 180)

clock = pygame.time.Clock()
FPS = 60


PLATFORM_WIDTH, PLATFORM_HEIGHT = 100, 10
BALL_RADIUS = 10

player1 = pygame.Rect(WIDTH // 2 - PLATFORM_WIDTH // 2, 50, PLATFORM_WIDTH, PLATFORM_HEIGHT)
player2 = pygame.Rect(WIDTH // 2, HEIGHT - 60, PLATFORM_WIDTH, PLATFORM_HEIGHT  )

ball_x, ball_y = WIDTH // 2, HEIGHT // 2
ball_speed_x, ball_speed_y = random.choice([3, -3]), random.choice([3, -3])

score1 = 0
score2 =0

font = pygame.font.Font(None, 36)

reset_button = pygame.Rect(100, 450, 200, 50)
pygame.draw.rect(screen, GRAY, reset_button)
button_text = font.render("Сбросить очки и начать заново", True, GRAY)
screen.blit(button_text, (reset_button.x + 10, reset_button.y + 10))

running = True
while running:
    screen.fill(BLACK)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            sys.exit()

        if event.type == pygame.MOUSEBUTTONDOWN:
            if reset_button.collidepoint(event.pos):
                score1 = 0
                score2 = 0
                ball_x, ball_y = WIDTH // 2, HEIGHT // 2
                ball_speed_x, ball_speed_y = random.choice([3, -3]), random.choice([3, -3])
                player1.x = WIDTH // 2 - PLATFORM_WIDTH // 2
                player2.x = WIDTH // 2 - PLATFORM_WIDTH // 2

    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] and player1.left > 0:
        player1.x -= 5
    if keys[pygame.K_d] and player2.right < WIDTH:
        player1.x += 5

    if keys[pygame.K_LEFT] and player2.left > 0:
        player2.x -= 5
    if keys[pygame.K_RIGHT] and player1.right < WIDTH:
        player2.x += 5

    ball_x += ball_speed_x
    ball_y += ball_speed_y

    if player1.collidepoint(ball_x, ball_y - BALL_RADIUS):
        ball_speed_y = -ball_speed_y
    if player2.collidepoint(ball_x, ball_y + BALL_RADIUS):
        ball_speed_y = -ball_speed_y

    if ball_x - BALL_RADIUS <= 0 or ball_x + BALL_RADIUS >= WIDTH:
        ball_speed_x = -ball_speed_x

    if ball_y - BALL_RADIUS <= 0:
        score2 +=1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_speed_x, ball_speed_y =  random.choice([3, -3]), random.choice([3, -3])
    if ball_y + BALL_RADIUS <= 0:
        score1 +=1
        ball_x, ball_y = WIDTH // 2, HEIGHT // 2
        ball_speed_x, ball_speed_y =  random.choice([3, -3]), random.choice([3, -3])

    pygame.draw.rect(screen, RED, player1)
    pygame.draw.rect(screen, BLUE, player2)

    pygame.draw.circle(screen, WHITE, (ball_x, ball_y), BALL_RADIUS)

    score_text = font.render(f'Игрок 1: {score1} Игрок 2: {score2}', True, WHITE)
    screen.blit( score_text, (WIDTH // 2 - score_text.get_width() // 2, HEIGHT // 2 - 20))
    pygame.display.flip()
    clock.tick(FPS)