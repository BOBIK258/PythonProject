import pygame

# Инициализация Pygame
pygame.init()

# Настройки экрана
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("2D Платформер")

# Цвета
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
GREEN = (0, 255, 0)
BROWN = (139, 69, 19)

# Кадры в секунду
FPS = 60
clock = pygame.time.Clock()

# Игрок
player_width, player_height = 50, 50
player_x, player_y = 100, 500
player_speed = 5
player_jump = 15
player_color = BLUE
player_vel_y = 0
is_jumping = False

# Гравитация
gravity = 0.8

# Локации
locations = [
    {   # Локация 1
        "platforms": [
            pygame.Rect(0, 550, 800, 50),  # Земля
            pygame.Rect(200, 450, 150, 20),
            pygame.Rect(400, 350, 200, 20),
            pygame.Rect(650, 250, 100, 20),
        ],
        "flag": pygame.Rect(750, 200, 30, 100),
        "enemy": pygame.Rect(500, 510, 40, 40)
    },
    {   # Локация 2
        "platforms": [
            pygame.Rect(0, 550, 800, 50),  # Земля
            pygame.Rect(150, 400, 200, 20),
            pygame.Rect(450, 300, 150, 20),
            pygame.Rect(600, 200, 100, 20),
        ],
        "flag": pygame.Rect(750, 150, 30, 100),
        "enemy": pygame.Rect(300, 510, 40, 40)
    }
]

current_location = 0
platforms = locations[current_location]["platforms"]
flag = locations[current_location]["flag"]
enemy = locations[current_location]["enemy"]
enemy_speed = 2

# Основной игровой цикл
running = True
while running:
    screen.fill(WHITE)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Получение нажатий клавиш
    keys = pygame.key.get_pressed()

    # Движение влево и вправо
    if keys[pygame.K_a]:
        player_x -= player_speed
    if keys[pygame.K_d]:
        player_x += player_speed

    # Прыжок
    if keys[pygame.K_SPACE] and not is_jumping:
        player_vel_y = -player_jump
        is_jumping = True

    # Гравитация
    player_vel_y += gravity
    player_y += player_vel_y

    # Ограничение игрока в пределах экрана
    if player_x < 0:
        player_x = 0
    if player_x + player_width > WIDTH:
        player_x = WIDTH - player_width

    # Проверка столкновений с платформами
    player_rect = pygame.Rect(player_x, player_y, player_width, player_height)
    for platform in platforms:
        if player_rect.colliderect(platform) and player_vel_y > 0:
            player_y = platform.top - player_height
            player_vel_y = 0
            is_jumping = False

    # Проверка столкновений с врагом
    if player_rect.colliderect(enemy):
        print("Вы проиграли!")
        running = False

    # Проверка достижения флага
    if player_rect.colliderect(flag):
        current_location = (current_location + 1) % len(locations)
        platforms = locations[current_location]["platforms"]
        flag = locations[current_location]["flag"]
        enemy = locations[current_location]["enemy"]
        player_x, player_y = 100, 500
        player_vel_y = 0
        is_jumping = False

    # Движение врага
    enemy.x += enemy_speed
    if enemy.x <= 0 or enemy.x + enemy.width >= WIDTH:
        enemy_speed = -enemy_speed

    # Рисование игрока
    pygame.draw.rect(screen, player_color, player_rect)

    # Рисование платформ
    for platform in platforms:
        pygame.draw.rect(screen, GREEN, platform)

    # Рисование флага
    pygame.draw.rect(screen, BLACK, flag)

    # Рисование врага
    pygame.draw.rect(screen, BROWN, enemy)

    # Обновление экрана
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()



