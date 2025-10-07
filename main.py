import pygame
import random
import time
import colorsys

# Initialize pygame and font
pygame.init()
pygame.font.init()

# Window setup
WIDTH, HEIGHT = 800, 600
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Falling Stars - Dodge Game")

# Player properties
PLAYER_WIDTH, PLAYER_HEIGHT = 50, 60
PLAYER_VEL = 6

# Star properties
STAR_WIDTH, STAR_HEIGHT = 10, 20
STAR_VEL = 5

# Font
FONT = pygame.font.SysFont("Arial", 28)

# Star color
STAR_COLOR = (255, 255, 255)

def hsv_to_rgb(h, s, v):
    """Convert HSV values (0-1 range) to RGB (0-255)"""
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return int(r * 255), int(g * 255), int(b * 255)


def draw_scene(player, stars, elapsed_time, player_color, bg_color):
    WIN.fill(bg_color)

    # Draw timer
    time_text = FONT.render(f"Time: {round(elapsed_time)}s", True, (255, 255, 255))
    WIN.blit(time_text, (10, 10))

    # Draw player
    pygame.draw.rect(WIN, player_color, player)

    # Draw stars
    for star in stars:
        pygame.draw.rect(WIN, STAR_COLOR, star)

    pygame.display.update()


def move_player(player):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player.x - PLAYER_VEL > 0:
        player.x -= PLAYER_VEL
    if keys[pygame.K_RIGHT] and player.x + PLAYER_VEL + PLAYER_WIDTH < WIDTH:
        player.x += PLAYER_VEL


def move_stars(stars, player):
    for star in stars[:]:
        star.y += STAR_VEL
        if star.y > HEIGHT:
            stars.remove(star)
        elif star.colliderect(player):
            return True  # Collision
    return False


def game_loop():
    run = True
    clock = pygame.time.Clock()

    player = pygame.Rect(WIDTH // 2 - PLAYER_WIDTH // 2, HEIGHT - PLAYER_HEIGHT - 10, PLAYER_WIDTH, PLAYER_HEIGHT)
    player_color = (255, 0, 0)
    change_color_ready = True

    stars = []
    star_timer = 0
    star_spawn_rate = 1000  # milliseconds

    start_time = time.time()

    # For background color shift
    color_shift_start = 30  # seconds
    shifting = False
    hue = 0  # hue value for HSV

    global STAR_VEL

    while run:
        dt = clock.tick(60)
        star_timer += dt
        elapsed_time = time.time() - start_time

        # Start shifting background after 30 seconds
        if elapsed_time >= color_shift_start:
            shifting = True
            hue = (hue + 0.0015) % 1  # Slow hue shift

        # Increase difficulty
        if elapsed_time > 40:
            STAR_VEL = 9
            star_spawn_rate = 600
        elif elapsed_time > 25:
            STAR_VEL = 7
            star_spawn_rate = 750
        elif elapsed_time > 10:
            STAR_VEL = 6
            star_spawn_rate = 850

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_c:
                    change_color_ready = True

        # Player color change
        keys = pygame.key.get_pressed()
        if keys[pygame.K_c] and change_color_ready:
            player_color = (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255))
            change_color_ready = False

        # Spawn stars
        if star_timer > star_spawn_rate:
            for _ in range(random.randint(1, 3)):
                x = random.randint(0, WIDTH - STAR_WIDTH)
                stars.append(pygame.Rect(x, -STAR_HEIGHT, STAR_WIDTH, STAR_HEIGHT))
            star_timer = 0

        move_player(player)
        collision = move_stars(stars, player)

        # Background color calculation
        bg_color = hsv_to_rgb(hue, 0.6, 0.2) if shifting else (10, 10, 30)

        draw_scene(player, stars, elapsed_time, player_color, bg_color)

        if collision:
            game_over_screen(elapsed_time)
            break


def game_over_screen(score):
    text = FONT.render(f"Game Over! You survived {round(score)}s", True, (255, 255, 255))
    retry_text = FONT.render("Press R to Restart or Q to Quit", True, (200, 200, 200))

    WIN.fill((0, 0, 0))
    WIN.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - 50))
    WIN.blit(retry_text, (WIDTH // 2 - retry_text.get_width() // 2, HEIGHT // 2 + 10))
    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    waiting = False
                    game_loop()
                if event.key == pygame.K_q:
                    pygame.quit()
                    exit()


def main():
    game_loop()


if __name__ == "__main__":
    main()
