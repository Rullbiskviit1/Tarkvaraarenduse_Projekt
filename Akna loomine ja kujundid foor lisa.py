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
SININE = (0, 114, 206)
VALGE = (255, 255, 255)

# Töötsükkel
tootab = True
while tootab:
    for syndmus in pygame.event.get():
        if syndmus.type == pygame.QUIT:
            tootab = False

    # Taustavärv
    aken.fill(MUST)

    # 1. Valgusfoori korpuse raam
    pygame.draw.rect(aken, HALL, (112, 12, 76, 178), 2)

    # Kolm tuld
    pygame.draw.circle(aken, PUNANE, (150, 42), 21)
    pygame.draw.circle(aken, KOLLANE, (150, 101), 21)
    pygame.draw.circle(aken, ROHELINE, (150, 160), 21)

    # 2. Post valgusfoori all (laius 16 px, ulatub aluseni)
    pygame.draw.rect(aken, HALL, (142, 190, 16, 46), 2)

    # 3. Postialuse sees sini-must-valge täidis (kaldservad 45 kraadi all)
    # Trapetsi kuju: y = 236 (ülemine serv) kuni y = 284 (alumine serv), kõrgus = 48 px
    # Iga 16 px kõrguse riba kohta nihkub külg 45 kraadi nurga all 16 px võrra väljapoole:
    # - Sinine riba:  y 236..252 -> x 126..174
    # - Must riba:    y 252..268 -> x 110..190
    # - Valge riba:   y 268..284 -> x  94..206
    pygame.draw.polygon(aken, SININE, [(126, 236), (174, 236), (190, 252), (110, 252)])
    pygame.draw.polygon(aken, MUST, [(110, 252), (190, 252), (206, 268), (94, 268)])
    pygame.draw.polygon(aken, VALGE, [(94, 268), (206, 268), (222, 284), (78, 284)])

    # Postialuse välispiir (/ _ \) 45-kraadiste nurkadega
    pygame.draw.polygon(aken, HALL, [(126, 236), (174, 236), (222, 284), (78, 284)], 2)

    # Uuendame ekraani
    pygame.display.flip()

pygame.quit()