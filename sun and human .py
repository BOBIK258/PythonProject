import pygame

pygame.init()

width, height = 800, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption('Человечек')

clock = pygame.time.Clock()
FPS = 60

run_frames = [
    pygame.image.load(f'Human Piksel/human{i}.png') for i in range(1, 5)
]
static_frame = pygame.image.load('Human Piksel/human0.png')

run_frames = [pygame.transform.scale(frame, (100, 100)) for frame in run_frames]
static_frame = pygame.transform.scale(static_frame, (100, 100))

sun_frames = [
    pygame.image.load(f'Sun Piksel/sun{i}.png') for i in range(1, 4)
]

sun_frames = [pygame.transform.scale(frame, (100, 100)) for frame in sun_frames]

x, y = 350, 450
frame_index = 0
speed = 5
animation_speed = 5
facing_right = True

sun_x, sun_y = 650, 50
sun_frame_index = 0
sun_animation_speed = 10

running = True
moving = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False


    keys = pygame.key.get_pressed()
    moving = False
    if keys[pygame.K_a] and x > 0:
        x -= speed
        moving = True
        facing_right = False
    if keys[pygame.K_d] and x < width - 100:
        x += speed
        moving = True
        facing_right = True

    if moving:
        frame_index += 1
        if frame_index >= len(run_frames) * animation_speed:
            frame_index = 0
        current_frame = run_frames[frame_index // animation_speed]
    else:
        current_frame = static_frame

    if not facing_right:
        current_frame = pygame.transform.flip(current_frame, True, False)

    sun_frame_index += 1
    if sun_frame_index >= len(sun_frames) * sun_animation_speed:
        sun_frame_index = 0
    current_sun_frame = sun_frames[sun_frame_index // sun_animation_speed]

    window.fill((135, 205, 250))
    window.blit(current_frame, (x, y))
    window.blit(current_sun_frame, (sun_x, sun_y))
    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()