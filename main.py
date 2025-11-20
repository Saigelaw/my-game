import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
from player import Player
from shot import Shot
from explosion import Explosion

clock = pygame.time.Clock()
dt = 0


def main():
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    Player.containers = (updatable, drawable)
    # Explosion sprites should be drawable and updatable
    Explosion.containers = (updatable, drawable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Scoring
    score = 0
    # Lives / respawn
    lives = 3
    font = pygame.font.Font(None, 36)

    clock = pygame.time.Clock()
    dt = 0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for sprite in drawable:
            sprite.draw(screen)
        # Draw score HUD
        score_surf = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_surf, (10, 10))
        # Draw lives HUD
        lives_surf = font.render(f"Lives: {lives}", True, (255, 255, 255))
        screen.blit(lives_surf, (10, 44))
        updatable.update(dt)
        player_respawned = False
        for sprite in asteroids:
            # skip collision while player is invulnerable
            if getattr(player, "invulnerable_timer", 0) <= 0 and player.collides_with(
                sprite
            ):
                lives -= 1
                log_event("player_hit", score=score, lives=lives)
                if lives > 0:
                    player.respawn(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
                    player_respawned = True
                    break
                else:
                    print("Game over!")
                    sys.exit()

            for shot in shots:
                if shot.collides_with(sprite):
                    # Award points based on asteroid size
                    points = int(getattr(sprite, "radius", 1))
                    score += points
                    log_event("asteroid_shot", score=score, points=points)
                    sprite.split()
                    shot.kill()

        if player_respawned:
            # skip remaining processing for this frame to let respawn take effect
            pygame.display.flip()
            clock.tick(60)
            dt = clock.tick(60) / 1000
            continue
        pygame.display.flip()

        clock.tick(60)
        dt = clock.tick(60) / 1000
    print("Starting Asteroids with pygame version: VERSION")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")


if __name__ == "__main__":
    main()
