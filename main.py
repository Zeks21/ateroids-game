import sys
import pygame
from constants import *
from logger import log_event
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt = 0

    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    
    # Set containers
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable,)
    Shot.containers = (shots, updatable, drawable)

    # Create objects
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    print("Game started - try crashing into an asteroid!")
   
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # Update all updatable objects
        updatable.update(dt)

        # Check for collisions between player and asteroids
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                print("Game over!")
                log_event("player_hit")
                sys.exit()

        # Check for collisions between shots and asteroids
        for asteroid in asteroids.copy():  # Use copy to avoid modification during iteration
            for shot in shots:
                if asteroid.collides_with(shot):
                    print(f"Asteroid shot!")  # Debug print
                    log_event("asteroid_shot")
                    shot.kill()  # Kill the shot
                    asteroid.split()  # Split the asteroid (this kills it and spawns new ones)
                    break  # Break out of the inner loop since this asteroid is now gone

        screen.fill("black")

        # Draw all drawable objects
        for obj in drawable:
            obj.draw(screen)

        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()