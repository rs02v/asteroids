import pygame
import random
import score
from constants import *
from circleshape import CircleShape


class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0
        self.rotation_speed = random.uniform(30, 60)  # degrees per second

        num_points = random.randint(6, 8)
        self.points = []
        for i in range(num_points):
            angle = (360 / num_points) * i
    
            distance = radius * random.uniform(0.75, 1.25)
            point = pygame.Vector2(distance, 0).rotate(angle)
            self.points.append(point)

    def draw(self, screen):
        rotated_points = []
        for point in self.points:
            rotated_point = point.rotate(self.rotation) + self.position
            rotated_points.append(rotated_point)
    
        pygame.draw.polygon(screen, "white", rotated_points, 2)

    def update(self, dt):
        self.position += self.velocity * dt
        self.rotation += self.rotation_speed * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            score.add(1) 
            return 

        random_angle = random.uniform(20, 50)
        a = self.velocity.rotate(random_angle)
        b = self.velocity.rotate(-random_angle)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = a * 1.2
        asteroid = Asteroid(self.position.x, self.position.y, new_radius)
        asteroid.velocity = b * 1.2
    


