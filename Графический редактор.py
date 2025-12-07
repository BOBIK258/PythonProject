
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Графический редактор")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

colors = [BLACK, RED, GREEN, BLUE]
current_color = 0

drawing = False
last_pos = None
tool = "brush"
brush_size = 5
start_pos = None
end_pos = None

canvas = pygame.Surface((800, 550))
canvas.fill(WHITE)

font = pygame.font.SysFont("Arial", 20)


def draw_text(text, x, y, color=BLACK):
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))


running = True
while running:
    screen.fill(WHITE)
    screen.blit(canvas, (0, 50))
    pygame.draw.rect(screen, (200, 200, 200), (0, 0, 800, 50))

    draw_text("Инструменты: B-Кисть, R-Прямоугольник, C-Очистить", 10, 15)
    draw_text(f"Текущий инструмент: {tool}", 10, 30)
    draw_text("Смена цвета: Пробел | Размер кисти: Стрелки", 400, 15)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.pos[1] > 50:
                drawing = True
                start_pos = event.pos
                if tool == "brush":
                    pygame.draw.circle(canvas, colors[current_color], event.pos, brush_size // 2)

        elif event.type == pygame.MOUSEBUTTONUP:
            if drawing and tool != "brush":
                end_pos = event.pos
                if tool == "rect":
                    rect = pygame.Rect(start_pos, (end_pos[0] - start_pos[0], end_pos[1] - start_pos[1]))
                    pygame.draw.rect(canvas, colors[current_color], rect, 2)
            drawing = False
            start_pos = None
            end_pos = None

        elif event.type == pygame.MOUSEMOTION:
            if drawing and tool == "brush" and event.pos[1] > 50:
                pygame.draw.circle(canvas, colors[current_color], event.pos, brush_size // 2)

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_b:
                tool = "brush"
            elif event.key == pygame.K_r:
                tool = "rect"
            elif event.key == pygame.K_c:
                canvas.fill(WHITE)
            elif event.key == pygame.K_SPACE:
                current_color = (current_color + 1) % len(colors)
            elif event.key == pygame.K_UP:
                brush_size = min(brush_size + 1, 50)
            elif event.key == pygame.K_DOWN:
                brush_size = max(brush_size - 1, 1)

    if drawing and tool == "rect" and start_pos:
        temp_surface = canvas.copy()
        current_pos = pygame.mouse.get_pos()
        if current_pos[1] > 50:
            rect = pygame.Rect(start_pos, (current_pos[0] - start_pos[0], current_pos[1] - start_pos[1]))
            pygame.draw.rect(temp_surface, colors[current_color], rect, 2)
            screen.blit(temp_surface, (0, 50))

    pygame.display.flip()

pygame.quit()
