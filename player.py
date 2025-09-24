import pygame
import score
from constants import *
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_timer = 0
        self.invuln_time = 0.0

    def draw(self, screen):        
        if self.invuln_time > 0 and int(self.invuln_time * 10) % 2 == 0:
                return
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def update(self, dt):
        if self.invuln_time > 0:
            self.invuln_time = max(0.0, self.invuln_time - dt)
        self.shoot_timer -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self):
        if self.shoot_timer > 0:
            return
        self.shoot_timer = PLAYER_SHOOT_COOLDOWN

        current_score = score.get()

        if current_score >= 200:
        # Tier III: 3 spread shots with 1.5x speed
            for i in range(3):
                shot = Shot(self.position.x, self.position.y)
                if i == 0:
                    angle_offset = 0
                elif i == 1:
                    angle_offset = -20
                else:  # i == 2
                    angle_offset = 20
            
                shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation + angle_offset) * (PLAYER_SHOOT_SPEED * 1.5)
                 
        
        elif current_score >= 100:
            # Tier II: 3 straight shots, normal speed
            for i in range(3):
                perpendicular = pygame.Vector2(0, 1).rotate(self.rotation + 90)
                if i == 0:
                    position_offset = perpendicular * 0      # center bullet
                elif i == 1:
                    position_offset = perpendicular * -10    # left bullet
                else:  # i == 2
                    position_offset = perpendicular * 10     # right bullet

                shot = Shot(self.position.x + position_offset.x, self.position.y + position_offset.y)
                shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED
        
        elif current_score >= 50:
            # Tier I: 1 shot with 1.5x speed
            shot = Shot(self.position.x, self.position.y)
            shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * (PLAYER_SHOOT_SPEED * 1.5)       
        
        else:
            # Basic: 1 shot, normal speed
            shot = Shot(self.position.x, self.position.y)
            shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt



