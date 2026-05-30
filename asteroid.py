import constants
import circleshape
import pygame
from logger import log_event
import random

class Asteroid(circleshape.CircleShape):
	def __init__(self, x, y, radius):
		super().__init__(x, y, radius)
	def draw(self, screen):
		pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)
	def update(self, dt):
		self.position += (self.velocity * dt)
	def split(self):
		self.kill()
		
		if (self.radius <= constants.ASTEROID_MIN_RADIUS):
			return
		log_event("asteroid_split")
		
		angle = random.uniform(20, 50)
		new_radius = self.radius - constants.ASTEROID_MIN_RADIUS

		first_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
		first_asteroid.velocity = pygame.math.Vector2.rotate(self.velocity, angle) * 1.2
		
		second_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
		second_asteroid.velocity = pygame.math.Vector2.rotate(self.velocity, -angle) * 1.2
