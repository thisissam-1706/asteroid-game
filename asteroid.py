from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
import pygame
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        rad = self.radius
        self.kill()

        if rad <= ASTEROID_MIN_RADIUS:
            return

        log_event("asteroid_split")
        ang = random.uniform(20, 50)
        vel = self.velocity.rotate(ang)
        vel2 = self.velocity.rotate(-1*ang)
        nr = self.radius - ASTEROID_MIN_RADIUS

        ast1 = Asteroid(self.position.x, self.position.y, nr)
        ast2 = Asteroid(self.position.x, self.position.y, nr)

        ast1.velocity = vel*1.2
        ast2.velocity = vel2*1.2

        

