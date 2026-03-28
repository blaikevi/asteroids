import pygame
import random
from circleshape import CircleShape
from constants import *
from logger import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
    def split(self):
        self.kill()
        if ASTEROID_MIN_RADIUS >= self.radius:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1_angle = self.velocity.rotate(new_angle)
        asteroid2_angle = self.velocity.rotate(-new_angle)
        asteroid1.radius = new_radius
        asteroid2.radius = new_radius
        asteroid1.velocity = asteroid1_angle * 1.2
        asteroid2.velocity = asteroid2_angle * 1.2
            
