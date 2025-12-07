import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Размеры экрана и настройки
WIDTH, HEIGHT = 600, 400
CELL_SIZE = 20
FPS = 10

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
GRAY = (192, 192, 192)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Змейка")

def draw_text(text, size, color, x, y):
    font = pygame.font.Font(None, size)
    surface = font.render(text, True, color)
    rect = surface.get_rect(center=(x, y))
    screen.blit(surface, rect)

screen.fill(BLACK)
draw_text("Game Over", 50, RED, WIDTH // 2, HEIGHT // 2)

def main():
    snake = [(100, 100), (90, 100), (80, 100)]
    direction = 'RIGHT'
    change_to = direction
    score = 0

    food = (
        random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE,
        random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
    )

    clock = pygame.time.Clock()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and direction != 'DOWN':
                    change_to = 'UP'
                elif event.key == pygame.K_s and direction != 'UP':
                    change_to = 'DOWN'
                elif event.key == pygame.K_a and direction != 'RIGHT':
                    change_to = 'LEFT'
                elif event.key == pygame.K_d and direction != 'LEFT':
                    change_to = 'RIGHT'

        direction = change_to

        x, y = snake[0]
        if direction == 'UP':
            y -= CELL_SIZE
        elif direction == 'DOWN':
            y += CELL_SIZE
        elif direction == 'LEFT':
            x -= CELL_SIZE
        elif direction == 'RIGHT':
            x += CELL_SIZE
        new_head = (x, y)

        if (
            x < 0 or x >= WIDTH or
            y < 0 or y >= HEIGHT or
            new_head in snake
        ):

            screen.fill(BLACK)
            draw_text("Game Over", 50, RED, WIDTH // 2, HEIGHT // 2)
            pygame.display.flip()
            return

        snake.insert(0, new_head)

        if new_head == food:
            score += 1
            food = (
                random.randint(0, (WIDTH - CELL_SIZE) // CELL_SIZE) * CELL_SIZE,
                random.randint(0, (HEIGHT - CELL_SIZE) // CELL_SIZE) * CELL_SIZE
            )
        else:
            snake.pop()

        screen.fill(BLACK)
        for segment in snake:
            pygame.draw.rect(screen, GREEN, pygame.Rect(segment[0], segment[1], CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, RED, pygame.Rect(food[0], food[1], CELL_SIZE, CELL_SIZE))

        draw_text(f"Score: {score}", 30, WHITE, WIDTH // 2, 20)

        pygame.display.flip()
        clock.tick(FPS)