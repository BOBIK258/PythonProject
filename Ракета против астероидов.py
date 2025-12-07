import pygame
import random

pygame.init()

width, height = 800, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Ракета против астероидов')

clock = pygame.time.Clock()
FPS = 60

rocket = pygame.image.load('ракета.jpg')
asteroid = pygame.image.load('метиорит.png')

rocket = pygame.transform.scale(rocket, (70, 100))
asteroid = pygame.transform.scale(asteroid, (70, 70))

rocket_x = width // 2
rocket_y = height - 120
rocket_speed = 10

asteroids = []
asteroid_speed = 5
for _ in range(5):
    asteroids.append({'x': random.randint(0, width - 70), 'y': random.randint(-600, 0)})

score = 1
font = pygame.font.Font(None, 36)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and rocket_x > 0:
        rocket_x -= rocket_speed
    if keys[pygame.K_RIGHT] and rocket_x < width - 70:
        rocket_x += rocket_speed

    for asteroid_data in asteroids:
        asteroid_data['y'] += asteroid_speed
        if asteroid_data['y'] > height:
            asteroid_data['y'] = random.randint(-600, -70)
            asteroid_data['x'] = random.randint(0, width - 70)
            score += 1

    if (
        rocket_x < asteroid_data['x']
        and rocket_x + 70 > asteroid_data['x']
        and rocket_y < asteroid_data['y'] + 70
        and rocket_y + 100 > asteroid_data['y']
    ):
        running = False

    window.fill((0, 0, 0))
    window.blit(rocket, (rocket_x, rocket_y))
    for asteroid_data in asteroids:
        window.blit(asteroid, (asteroid_data['x'], asteroid_data['y']))

    score_text = font.render(f'Очки {score}',True, (255, 255, 255))
    window.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()