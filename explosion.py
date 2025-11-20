import pygame
from circleshape import CircleShape


class Explosion(CircleShape):
    def __init__(self, x, y, max_radius=40, lifetime=0.6):
        # start with a small radius; CircleShape will add to containers if set
        super().__init__(x, y, 2)
        self.age = 0.0
        self.lifetime = lifetime
        self.start_radius = 2
        self.max_radius = max_radius

    def update(self, dt):
        self.age += dt
        progress = min(self.age / self.lifetime, 1.0)
        self.radius = int(
            self.start_radius + progress * (self.max_radius - self.start_radius)
        )
        if self.age >= self.lifetime:
            self.kill()

    def draw(self, screen):
        r = max(1, int(self.radius))
        # create a temporary surface with per-pixel alpha so we can fade
        surf = pygame.Surface((r * 2 + 2, r * 2 + 2), pygame.SRCALPHA)
        alpha = int(255 * (1 - min(self.age / self.lifetime, 1.0)))
        color = (255, 160, 0, alpha)
        pygame.draw.circle(surf, color, (r + 1, r + 1), r)
        screen.blit(surf, (self.position.x - r - 1, self.position.y - r - 1))
