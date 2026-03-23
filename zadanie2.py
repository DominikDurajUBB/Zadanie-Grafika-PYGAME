import pygame

pygame.init()


win = pygame.display.set_mode((600, 600))
pygame.display.set_caption("Zadanie 2 - Figury")


BIALY = (255, 255, 255)
CZARNY = (0, 0, 0)
ZOLTY = (255, 255, 0)
ZIELONY = (0, 255, 0)
NIEBIESKI = (0, 0, 255)
CZERWONY = (255, 0, 0)

run = True
while run:
    pygame.time.delay(30)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

    
    win.fill(BIALY)
    pygame.draw.circle(win, CZARNY, (150, 150), 80)
    pygame.draw.rect(win, ZOLTY, (120, 120, 60, 60))
    pygame.draw.rect(win, ZIELONY, (350, 80, 120, 100))
    pygame.draw.polygon(win, BIALY, [(350, 180), (410, 130), (470, 180)])
    pygame.draw.rect(win, NIEBIESKI, (100, 350, 100, 40))
    pygame.draw.polygon(win, NIEBIESKI, [(150, 320), (120, 350), (180, 350)])
    pygame.draw.polygon(win, NIEBIESKI, [(150, 430), (120, 390), (180, 390)])
    pygame.draw.line(win, CZERWONY, (350, 350), (500, 350), 5)
    pygame.draw.line(win, CZERWONY, (500, 350), (350, 450), 5)
    pygame.draw.line(win, CZERWONY, (350, 450), (500, 450), 5)
    pygame.display.update()
pygame.quit()