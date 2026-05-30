import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player
from asteroidfield import AsteroidField
from asteroid import Asteroid
from shot import Shot
from logger import log_event

def main():
	updatable = pygame.sprite.Group()
	drawable = pygame.sprite.Group()
	asteroids = pygame.sprite.Group()
	shots = pygame.sprite.Group()

	Asteroid.containers = (asteroids, updatable, drawable)
	Player.containers = (updatable, drawable)
	AsteroidField.containers = updatable
	asteroid_field = AsteroidField()
	Shot.containers = (shots, drawable, updatable)

	pygame.init()

	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	clock = pygame.time.Clock()
	player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2, 0)
	dt = 0


	print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
	print(f"Screen width: {SCREEN_WIDTH}")
	print(f"Screen height: {SCREEN_HEIGHT}")

	while True:
		log_state()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				return

		screen.fill("black")
		for drawing in drawable:
			drawing.draw(screen)

		pygame.display.flip()

		dt = clock.tick(60) / 1000
		updatable.update(dt)
		for item in asteroids:
			if item.collides_with(player):
				log_event("player_hit")
				print("Game Over!")
				sys.exit()
			for shot in shots:
				if item.collides_with(shot):
					log_event("asteroid_shot")
					shot.kill()
					item.split()

if __name__ == "__main__":
    main()
