import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
import player
import asteroid as ast
import asteroidfield
import sys
import shot

def main():
    # print("Starting Asteroids with pygame version:" + pygame.version.ver)
    # print(f"Screen width: {SCREEN_WIDTH}")
    # print(f"Screen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    player.Player.containers = (updatable, drawable)
    ast.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = updatable
    shot.Shot.containers = (shots, updatable, drawable)

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2

    p = player.Player(x,y)
    af = asteroidfield.AsteroidField()

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")
        # p.update(dt)
        updatable.update(dt)
        for asteroid in asteroids:
            if asteroid.collides_with(p):
                log_event("player_hit")
                print("Game over")
                sys.exit()
            
            for s in shots:
                if asteroid.collides_with(s):
                    log_event("asteroid_shot")
                    asteroid.split()
                    s.kill()
                    
        # p.draw(screen)
        for object in drawable:
            object.draw(screen)
        pygame.display.flip()
        
        dt = clock.tick(60) / 1000
        
        


if __name__ == "__main__":
    main()
