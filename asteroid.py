import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_state, log_event


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    
    def update(self, dt):
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
           log_event("asteroid_split")
           rand = random.uniform(20, 50)
           positive_velocity = self.velocity.rotate(rand)
           negitive_velocity = self.velocity.rotate(-rand)
           print("split")
           new_radius = self.radius - ASTEROID_MIN_RADIUS
           new_asteroid_one = Asteroid(self.position.x, self.position.y, new_radius)
           new_asteroid_two = Asteroid(self.position.x, self.position.y, new_radius)
           new_asteroid_one.velocity = positive_velocity * 1.2
           new_asteroid_two.velocity = negitive_velocity * 1.2

        
