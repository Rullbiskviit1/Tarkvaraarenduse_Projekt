import pygame

pygame.init()

# Window and square configuration
WIDTH, HEIGHT = 800, 600
SQUARE_SIZE = 50
SPEED = 300  # pixels per second

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Liikuv ruut")
clock = pygame.time.Clock()

# Start the square in the center of the window
x = (WIDTH - SQUARE_SIZE) / 2
y = (HEIGHT - SQUARE_SIZE) / 2

running = True
while running:
    # Delta time in seconds keeps movement speed consistent across refresh rates
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= SPEED * dt
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x += SPEED * dt
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        y -= SPEED * dt
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        y += SPEED * dt

    # Keep the square inside the window bounds
    x = max(0, min(x, WIDTH - SQUARE_SIZE))
    y = max(0, min(y, HEIGHT - SQUARE_SIZE))

    # Draw frame
    screen.fill((30, 30, 36))
    pygame.draw.rect(screen, (80, 180, 255), (x, y, SQUARE_SIZE, SQUARE_SIZE))
    pygame.display.flip()

pygame.quit()