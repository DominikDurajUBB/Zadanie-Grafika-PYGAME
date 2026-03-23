import pygame
import math

pygame.init()

# okno
win = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Wielokąt i przekształcenia")

# kolory
ZOLTY = (255, 255, 0)
CZARNY = (0, 0, 0)

# funkcja do tworzenia wielokąta
def polygon_points(cx, cy, r, n, angle_offset=0):
    points = []
    for i in range(n):
        angle = 2 * math.pi * i / n + angle_offset
        x = cx + r * math.cos(angle)
        y = cy + r * math.sin(angle)
        points.append((x, y))
    return points

# parametry wielokąta
n = 6              # liczba boków (zmień jeśli masz inny wariant!)
cx, cy = 300, 300
radius = 150
angle = 0
scale = 1

run = True
while run:
    pygame.time.delay(30)

    # zdarzenia
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            # obrót
            if event.key == pygame.K_1:
                angle += 0.2
            if event.key == pygame.K_2:
                angle -= 0.2

            # skalowanie
            if event.key == pygame.K_3:
                scale += 0.1
            if event.key == pygame.K_4:
                scale = max(0.1, scale - 0.1)

            # przesunięcia
            if event.key == pygame.K_5:
                cx -= 20
            if event.key == pygame.K_6:
                cx += 20
            if event.key == pygame.K_7:
                cy -= 20
            if event.key == pygame.K_8:
                cy += 20

            # reset
            if event.key == pygame.K_9:
                cx, cy = 300, 300
                scale = 1
                angle = 0

    # czyszczenie ekranu
    win.fill(CZARNY)

    # rysowanie wielokąta
    points = polygon_points(cx, cy, radius * scale, n, angle)
    pygame.draw.polygon(win, ZOLTY, points)

    pygame.display.update()

pygame.quit()