import pygame

# Algatame Pygame'i
pygame.init()

# Akna suurus (300x300)
laius, korgus = 300, 300
aken = pygame.display.set_mode((laius, korgus))

# Akna pealkiri
pygame.display.set_caption("Foor - Steven Jürimäe")

# Värvid (RGB)
MUST = (0, 0, 0)
HALL = (110, 110, 110)
PUNANE = (255, 0, 0)
KOLLANE = (255, 255, 0)
ROHELINE = (0, 255, 0)

# Töötsükkel
tootab = True
while tootab:
    for syndmus in pygame.event.get():
        if syndmus.type == pygame.QUIT:
            tootab = False

    # Taustavärv
    aken.fill(MUST)

    # Valgusfoori korpuse raam (x, y, laius, kõrgus)
    pygame.draw.rect(aken, HALL, (105, 18, 90, 264), 2)

    # Kolm tuld: (pind, värv, (keskpunkti_x, keskpunkti_y), raadius)
    pygame.draw.circle(aken, PUNANE, (150, 65), 34)
    pygame.draw.circle(aken, KOLLANE, (150, 150), 34)
    pygame.draw.circle(aken, ROHELINE, (150, 235), 34)

    # Uuendame ekraani
    pygame.display.flip()

pygame.quit()