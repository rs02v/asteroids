import sys
import os
import pygame
import score
import lives
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 36)
    font_big = pygame.font.Font(None, 125)
    game_over = False

    # load heart image
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    heart_path = os.path.join(BASE_DIR, "heart.png")
    heart_img = pygame.image.load(heart_path).convert_alpha()
    # optional scaling:
    # heart_img = pygame.transform.smoothscale(heart_img, (24, 24))

    # groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Shot.containers = (shots, updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    asteroid_field = AsteroidField()

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    dt = 0

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # GAME OVER SCREEN
        if game_over:
            screen.fill("black")

            title = font_big.render("GAME OVER", True, (255, 0, 0))
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
            screen.blit(title, title_rect)
            
            msg = font.render("T'es le genre de joueur qui fait regretter au jeu d'exister?", True, (255, 255, 255))
            prompt = font.render("R: Relance ton échec en boucle. Q: Quitte, commme tu le fais toujours.", True, (200, 200, 200))

            screen.blit(msg, msg.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
            screen.blit(prompt, prompt.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 40)))

            pygame.display.flip()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit(); sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit(); sys.exit()
                    if event.key == pygame.K_r:
                        score.reset()
                        lives.reset()                        

                        # clear groups
                        for s in list(shots):
                            s.kill()
                        for a in list(asteroids):
                            a.kill()                            

                        # respawn player
                        player.position.update(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
                        player.velocity.update(0, 0)
                        player.invuln_time = 2.0

                        game_over = False
            continue  # skip gameplay while game over

        # NORMAL GAMEPLAY
        updatable.update(dt)

        for asteroid in asteroids:
            if player.invuln_time <= 0 and asteroid.collides_with(player):
                lives.dec()
                if lives.get() > 0:
                    player.position.update(SCREEN_WIDTH/2, SCREEN_HEIGHT/2)
                    player.velocity.update(0, 0)
                    player.invuln_time = 2.0
                else:
                    game_over = True

            for shot in shots:
                if shot.collides_with(asteroid):
                    shot.kill()
                    asteroid.split()

        screen.fill("orange")

        for obj in drawable:
            obj.draw(screen)

        # HUD: Score (top-center)
        score_surf = font.render(f"Score: {score.get()}", True, (255, 255, 255))
        score_rect = score_surf.get_rect(midtop=(screen.get_width() // 2, 10))
        screen.blit(score_surf, score_rect)

        # HUD: Hearts (top-left)
        x, y = 10, 10
        spacing = heart_img.get_width() + 6
        for i in range(int(lives.get())):
            screen.blit(heart_img, (x + i * spacing, y))

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()