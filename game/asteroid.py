import random
from utils.logger import log_event
from utils.constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from game.circleshape import CircleShape
import pygame


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self, asteroid):
        asteroid.kill()

        if asteroid.radius <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        
        angle = random.uniform(20, 50)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        
        asteroid1 = Asteroid(self.position[0], self.position[1], new_radius)
        new_direction1 = self.velocity.rotate(angle)
        asteroid1.velocity = new_direction1 * 1.2
        
        asteroid2 = Asteroid(self.position[0], self.position[1], new_radius)
        new_direction2 = self.velocity.rotate(-angle)
        asteroid2.velocity = new_direction2 * 1.2
        