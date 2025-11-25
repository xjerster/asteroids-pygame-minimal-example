from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.color = 'white'

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius < ASTEROID_MIN_RADIUS:
            return
        else:
            log_event('asteroid_split')
            angle = random.uniform(20, 50)
            size = self.radius - ASTEROID_MIN_RADIUS
            neg_angle = 0-angle
            A_velocity = self.velocity.rotate(angle)
            B_velocity = self.velocity.rotate(neg_angle)
            B_velocity = B_velocity * 1.2
            A = Asteroid(self.position.x, self.position.y, size) #pyright:ignore
            B = Asteroid(self.position.x, self.position.y, size) #pyright:ignore
            A.velocity = A_velocity
            B.velocity = B_velocity

        
