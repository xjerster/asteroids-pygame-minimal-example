from circleshape import CircleShape
from constants import LINE_WIDTH 
import pygame

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius) #pyright: ignore
        self.color = 'white'
        self.velocity = 0
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

