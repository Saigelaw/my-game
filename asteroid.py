import random
import pygame
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event

# Explosion is created when an asteroid is destroyed
from explosion import Explosion


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(
            screen,
            "white",
            (self.position.x, self.position.y),
            self.radius,
            LINE_WIDTH,
        )

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        # If the asteroid is small enough, it is destroyed — spawn an explosion.
        if self.radius <= ASTEROID_MIN_RADIUS:
            log_event("asteroid_destroyed", radius=self.radius)
            try:
                explosion = Explosion(
                    self.position.x, self.position.y, max_radius=int(self.radius * 4)
                )
            except Exception:
                # If Explosion containers aren't set yet, silently continue
                pass
            return

        log_event("asteroid_split", radius=self.radius)
        angle = random.uniform(20, 50)
        velocity1 = self.velocity.rotate(angle)
        velocity2 = self.velocity.rotate(-angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS

        asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid1.velocity = velocity1 * 1.2

        asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid2.velocity = velocity2 * 1.2
