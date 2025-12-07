import pygame
import random

# Инициализация Pygame
pygame.init()

# Параметры окна
width, height = 600, 800
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Анимированная гонка")

clock = pygame.time.Clock()
FPS = 60

# Загрузка кадров анимации машины
car_frames = [
    pygame.image.load(f"frame{i}.png") for i in range(1, 5)  # Кадры машины
]
car_frames = [pygame.transform.scale(frame, (80, 150)) for frame in car_frames]

# Загрузка препятствия
obstacle_image = pygame.image.load("obstacle.png")
obstacle_image = pygame.transform.scale(obstacle_image, (80, 80))

# Позиции и настройки
car_x, car_y = width // 2 - 40, height - 200  # Позиция машины
obstacles = []  # Список препятствий
obstacle_speed = 5
spawn_timer = 0

frame_index = 0
animation_speed = 5
score = 0

# Шрифты
font = pygame.font.Font(None, 36)

# Функция для генерации препятствия
def spawn_obstacle():
    x = random.randint(50, width - 100)
    y = -80
    return [x, y]

# Игровой цикл
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Управление машиной
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and car_x > 50:
        car_x -= 5
    if keys[pygame.K_RIGHT] and car_x < width - 130:
        car_x += 5

    # Обновление анимации машины
    frame_index += 1
    if frame_index >= len(car_frames) * animation_speed:
        frame_index = 0
    current_car_frame = car_frames[frame_index // animation_speed]

    # Спавн препятствий
    spawn_timer += 1
    if spawn_timer > 60:  # Каждую секунду
        obstacles.append(spawn_obstacle())
        spawn_timer = 0

    # Обновление препятствий
    for obstacle in obstacles:
        obstacle[1] += obstacle_speed
    obstacles = [obstacle for obstacle in obstacles if obstacle[1] < height]

    # Проверка на столкновение
    for obstacle in obstacles:
        if (
            car_x < obstacle[0] + 80
            and car_x + 80 > obstacle[0]
            and car_y < obstacle[1] + 80
            and car_y + 150 > obstacle[1]
        ):
            running = False

    # Увеличение счёта
    score += 1

    # Отрисовка
    window.fill((50, 50, 50))  # Тёмный фон
    for obstacle in obstacles:
        window.blit(obstacle_image, (obstacle[0], obstacle[1]))
    window.blit(current_car_frame, (car_x, car_y))

    # Отображение счёта
    score_text = font.render(f"Score: {score}", True, (255, 255, 255))
    window.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()

