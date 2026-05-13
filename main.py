from game.asteroidfield import AsteroidField
from game.asteroid import Asteroid
from game.player import Player
from game.shot import Shot
import pygame
from utils.constants import SCREEN_HEIGHT, SCREEN_WIDTH
from utils.logger import log_state, log_event
import sys


def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.time.Clock()

    updatable = pygame.sprite.Group() # This group will hold all the sprites that need to be updated each frame
    drawable = pygame.sprite.Group() # This group will hold all the sprites that need to be drawn each frame
    asteroids = pygame.sprite.Group() # This group will hold all the asteroid sprites, which can be useful for collision detection and other group-specific operations
    shots = pygame.sprite.Group() # This group will hold all the shot sprites
    
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
    asteroid_field = AsteroidField()
    
    dt = 0
    
    while True:
        log_state()
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
                
        updatable.update(dt)

        for asteroid in asteroids:
            if player.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split(asteroid)
                    shot.kill()
        
        screen.fill("black")
        
        for obj in drawable:
            obj.draw(screen)
            
        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = pygame.time.Clock().tick(60)/1000

if __name__ == "__main__":
    main()
