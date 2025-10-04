import pygame
from constants import *
from player import *
from asteroid import *
from asteroidfield import *
from circleshape import *
from shot import *
pygame.init()
pygame.display.init()
clock = pygame.time.Clock()
dt = clock.tick(60) / 1000
updatable = pygame.sprite.Group()
drawable = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
shots = pygame.sprite.Group()
Player.containers = (updatable, drawable)
me = Player(SCREEN_WIDTH /2, SCREEN_HEIGHT /2)
Asteroid.containers = (asteroids, updatable, drawable)
AsteroidField.containers = (updatable)
test = AsteroidField()
Shot.containers = (shots, updatable, drawable)

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        pygame.Surface.fill(screen, (0,0,0))
        for entry in drawable:
            entry.draw(screen)
        updatable.update(dt)
        for object in asteroids:
            for bullet in shots:
                bullet.check_collision(object)
                if bullet.check_collision(object) == True:
                    bullet.kill()
                    object.split()
        for object in asteroids:
            me.check_collision(object)
            if me.check_collision(object) == True:
                raise SystemExit("Game Over!")
        pygame.display.flip()
        clock.tick(60)
        
        
    #print("Starting Asteroids!")
    #print(f"Screen width: {SCREEN_WIDTH}")
    #print(f"Screen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()