import pygame
import sys
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from logger import log_state
from logger import log_event
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from player import Player


def main():
    pygame.init()
    print("Starting Asteroids with pygame version:", pygame.version.ver)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    fps = pygame.time.Clock()
    dt = 0
    running = True  # create the flag
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()


    while running:
        log_state()
        dt = fps.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        updatable.update(dt)        # <- add this

        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
            if asteroid.collides_with(player):
                log_event("player_hit")

                font = pygame.font.SysFont(None, 72)
                text = font.render("GAME OVER", True, "white")
                rect = text.get_rect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))

                screen.fill("black")
                screen.blit(text, rect)
                pygame.display.flip()

                pygame.time.wait(2000)  # wait 2 seconds

                sys.exit()

        screen.fill("black")     # <- clear before drawing
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()