import pygame
class Pixels(pygame.sprite.Sprite):
    def __init__(self, state, x,y):
        #on or off
        self.state = state
        self.position = pygame.Vector2(x,y)
    
    def draw(self, screen):
        if self.state is True:
            pygame.draw.circle(screen)

    def update(self, dt):
        x = self.position.x
        y = self.position.y
        #neighbours
        
        nw = pygame.Vector2(x-1,y+1)
        nn = pygame.Vector2(x,y+1)
        ne = pygame.Vector2(x+1,y+1)
        ee = pygame.Vector2(x+1,y)
        se = pygame.Vector2(x+1,y-1)
        ss = pygame.Vector2(x,y-1)
        sw = pygame.Vector2(x-1,y-1)
        ww = pygame.Vector2(x-1,y)
        neighbours = [nw,nn,ne,ee,se,ss,sw,ww]
        active_neighbours = list(filter(lambda x: x.state is True, neighbours))


        if self.state is True:
            if len(active_neighbours) >2:
                self.state = False
            elif len(active_neighbours) <2:
                self.state = True