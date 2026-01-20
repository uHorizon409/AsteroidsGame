import pygame
from logger import log_state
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
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)



    while running:
        log_state()
        dt = fps.tick(60) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        updatable.update(dt)        # <- add this
        screen.fill("black")     # <- clear before drawing
        for obj in drawable:
            obj.draw(screen)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()