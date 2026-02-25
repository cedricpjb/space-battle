import pygame 
import os
import random

pygame.init()
pygame.font.init()
pygame.mixer.init()

# Window setup
WIDTH, HEIGHT = 700, 300
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Battle!")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fonts
HEALTH_FONT = pygame.font.SysFont('comicsans', 30)
WINNER_FONT = pygame.font.SysFont('comicsans', 50)

# Constants
FPS = 60
VEL = 5
BULLET_VEL = 7
MAX_BULLETS = 3
MAX_HEALTH = 5
SPACESHIP_WIDTH, SPACESHIP_HEIGHT = 55, 40
SABER_WIDTH = 30

# Load images
YELLOW_SPACESHIP_IMAGE = pygame.image.load(os.path.join('assets', 'spaceship_yellow.png'))
RED_SPACESHIP_IMAGE = pygame.image.load(os.path.join('assets', 'spaceship_red.png'))
SABER_IMAGE = pygame.image.load(os.path.join('assets', 'saber.png'))
SPACE_IMAGE = pygame.image.load(os.path.join('assets', 'space.jpg'))

YELLOW_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(YELLOW_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 90)
RED_SPACESHIP = pygame.transform.rotate(pygame.transform.scale(RED_SPACESHIP_IMAGE, (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 270)
SPACE_BACKGROUND = pygame.transform.scale(SPACE_IMAGE, (WIDTH, HEIGHT))

# Load sounds
BULLET_SOUND = pygame.mixer.Sound(os.path.join('assets', 'gun.mp3'))
HIT_SOUND = pygame.mixer.Sound(os.path.join('assets', 'explode.mp3'))

def draw_window(yellow, red, yellow_bullets, red_bullets, yellow_health, red_health):
    WIN.blit(SPACE_BACKGROUND, (0, 0))
    saber_scaled = pygame.transform.scale(SABER_IMAGE, (SABER_WIDTH, HEIGHT))
    saber_x = WIDTH // 2 - saber_scaled.get_width() // 2
    WIN.blit(saber_scaled, (saber_x, 0))

    WIN.blit(YELLOW_SPACESHIP, (yellow.x, yellow.y))
    WIN.blit(RED_SPACESHIP, (red.x, red.y))

    yellow_text = HEALTH_FONT.render("Health: " + str(yellow_health), 1, WHITE)
    red_text = HEALTH_FONT.render("Health: " + str(red_health), 1, WHITE)
    WIN.blit(yellow_text, (10, 10))
    WIN.blit(red_text, (WIDTH - red_text.get_width() - 10, 10))

    for bullet in yellow_bullets:
        pygame.draw.rect(WIN, (255, 255, 0), bullet)
    for bullet in red_bullets:
        pygame.draw.rect(WIN, (255, 0, 0), bullet)

    pygame.display.update()

def handle_movement(keys, ship, is_red):
    if is_red:
        if keys[pygame.K_LEFT] and ship.x - VEL > WIDTH // 2 + SABER_WIDTH // 2:
            ship.x -= VEL
        if keys[pygame.K_RIGHT] and ship.x + VEL + ship.width < WIDTH:
            ship.x += VEL
        if keys[pygame.K_UP] and ship.y - VEL > 0:
            ship.y -= VEL
        if keys[pygame.K_DOWN] and ship.y + VEL + ship.height < HEIGHT:
            ship.y += VEL
    else:
        if keys[pygame.K_a] and ship.x - VEL > 0:
            ship.x -= VEL
        if keys[pygame.K_d] and ship.x + VEL + ship.width < WIDTH // 2 - SABER_WIDTH // 2:
            ship.x += VEL
        if keys[pygame.K_w] and ship.y - VEL > 0:
            ship.y -= VEL
        if keys[pygame.K_s] and ship.y + VEL + ship.height < HEIGHT:
            ship.y += VEL


def handle_bullets(y_bullets, r_bullets, yellow, red, health):
    for bullet in y_bullets:
        bullet.x += BULLET_VEL
        if red.colliderect(bullet):
            HIT_SOUND.play()
            health["red"] -= 1
            y_bullets.remove(bullet)
        elif bullet.x > WIDTH:
            y_bullets.remove(bullet)
    for bullet in r_bullets:
        bullet.x -= BULLET_VEL
        if yellow.colliderect(bullet):
            HIT_SOUND.play()
            health["yellow"] -= 1
            r_bullets.remove(bullet)
        elif bullet.x < 0:
            r_bullets.remove(bullet)

def handle_saber_collision(yellow, red):
    saber_left = WIDTH // 2 - SABER_WIDTH // 2
    saber_right = WIDTH // 2 + SABER_WIDTH // 2

    if yellow.x + yellow.width >= saber_left:
        yellow.x = 10
        yellow.y = random.randint(0, HEIGHT - SPACESHIP_HEIGHT)

    if red.x <= saber_right:
        red.x = WIDTH - SPACESHIP_WIDTH - 10
        red.y = random.randint(0, HEIGHT - SPACESHIP_HEIGHT)

def draw_winner(text):
    win_text = WINNER_FONT.render(text, 1, WHITE)
    WIN.blit(win_text, (WIDTH // 2 - win_text.get_width() // 2, HEIGHT // 2 - win_text.get_height() // 2))
    pygame.display.update()
    pygame.time.delay(2000)

def main():
    yellow = pygame.Rect(10, HEIGHT // 2 - SPACESHIP_HEIGHT // 2, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
    red = pygame.Rect(WIDTH - SPACESHIP_WIDTH - 10, HEIGHT // 2 - SPACESHIP_HEIGHT // 2, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
    yellow_bullets = []
    red_bullets = []
    health = {"yellow": MAX_HEALTH, "red": MAX_HEALTH}

    clock = pygame.time.Clock()
    run = True

    while run:
        clock.tick(FPS)
        keys = pygame.key.get_pressed()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LCTRL and len(yellow_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(yellow.x + yellow.width, yellow.y + yellow.height // 2 - 2, 10, 5)
                    yellow_bullets.append(bullet)
                    BULLET_SOUND.play()

                if event.key == pygame.K_RCTRL and len(red_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(red.x, red.y + red.height // 2 - 2, 10, 5)
                    red_bullets.append(bullet)
                    BULLET_SOUND.play()

        handle_movement(keys, yellow, is_red=False)
        handle_movement(keys, red, is_red=True)
        handle_saber_collision(yellow, red)
        handle_bullets(yellow_bullets, red_bullets, yellow, red, health)

        winner_text = ""
        if health["yellow"] <= 0:
            winner_text = "RED WINS!"
        if health["red"] <= 0:
            winner_text = "YELLOW WINS!"

        if winner_text != "":
            draw_winner(winner_text)

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.KEYDOWN:
                        # Restart game
                        main()
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return

        draw_window(yellow, red, yellow_bullets, red_bullets, health["yellow"], health["red"])

    pygame.quit()

if __name__ == "__main__":
    main()
