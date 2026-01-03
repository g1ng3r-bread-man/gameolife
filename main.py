import pygame
from constants import *

def main():
    pygame.init()
    running = True
    pixels = pygame.sprite.Group()
    clock = pygame.time.Clock()
    dt = 0
    while running is True:

        for event in pygame.event.get():
            if event == pygame.QUIT:
                running = False
                return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_q] and keys[pygame.KEYDOWN]:
            start_pos = pygame.mouse.get_pos
            if keys[pygame.KEYUP]:
                end_pos = pygame.mouse.get_pos
                

    SCREEN.fill("black")
    pixels.update(dt)
    for pxl in pixels:
        pxl.draw(SCREEN)
        pygame.display.flip()
        clock.tick(60)
        frame = clock.tick(60)
        dt = frame/1000




if __name__ == "__main__":
    main()