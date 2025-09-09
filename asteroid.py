import pygame
import random

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 255, 255), self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        # speed, angle and size of new asteroids
        random_vector = random.uniform(20, 50)
        acceleration = 1.2
        asteroid_radius = self.radius - ASTEROID_MIN_RADIUS
        # Place them in the game
        asteroid_a = Asteroid(self.position.x, self.position.y, asteroid_radius)
        asteroid_a.velocity = self.velocity.rotate(random_vector) * acceleration
        asteroid_b = Asteroid(self.position.x, self.position.y, asteroid_radius)
        asteroid_b.velocity = self.velocity.rotate(-random_vector) * acceleration