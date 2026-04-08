import pygame
import os

# --- Seaded ---
SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
FPS = 60

BALL_SIZE = 20
PADDLE_WIDTH = 120
PADDLE_HEIGHT = 20

BALL_SPEED_X = 4
BALL_SPEED_Y = 4
PADDLE_SPEED = 3

BG_COLOR = (150, 200, 245)
TEXT_COLOR = (20, 20, 20)

pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("PingPong")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 32)

# --- Piltide laadimine ---
def load_image(filename, size):
    if os.path.exists(filename):
        image = pygame.image.load(filename).convert_alpha()
        image = pygame.transform.scale(image, size)
        return image
    return None

ball_img = load_image("ball-1.png", (BALL_SIZE, BALL_SIZE))
paddle_img = load_image("pad.png", (PADDLE_WIDTH, PADDLE_HEIGHT))

# --- Objektide algasendid ---
ball = pygame.Rect(
    SCREEN_WIDTH // 2 - BALL_SIZE // 2,
    SCREEN_HEIGHT // 2 - BALL_SIZE // 2,
    BALL_SIZE,
    BALL_SIZE
)

paddle = pygame.Rect(
    SCREEN_WIDTH // 2 - PADDLE_WIDTH // 2,
    int(SCREEN_HEIGHT / 1.5),
    PADDLE_WIDTH,
    PADDLE_HEIGHT
)

ball_speed_x = BALL_SPEED_X
ball_speed_y = BALL_SPEED_Y
paddle_speed = PADDLE_SPEED
score = 0

running = True
while running:
    clock.tick(FPS)

    # --- Sündmused ---
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Aluse liikumine automaatselt ---
    paddle.x += paddle_speed

    if paddle.left <= 0 or paddle.right >= SCREEN_WIDTH:
        paddle_speed *= -1

    # --- Palli liikumine ---
    ball.x += ball_speed_x
    ball.y += ball_speed_y

    # --- Põrge vasaku ja parema seinaga ---
    if ball.left <= 0 or ball.right >= SCREEN_WIDTH:
        ball_speed_x *= -1

    # --- Põrge ülemise seinaga ---
    if ball.top <= 0:
        ball_speed_y *= -1

    # --- Põrge alusega ---
    # ainult siis, kui pall liigub alla
    if ball.colliderect(paddle) and ball_speed_y > 0:
        ball.bottom = paddle.top
        ball_speed_y *= -1
        score += 1

    # --- Kui pall läheb alumisest servast välja ---
    if ball.top >= SCREEN_HEIGHT:
        score -= 1
        ball.x = SCREEN_WIDTH // 2 - BALL_SIZE // 2
        ball.y = SCREEN_HEIGHT // 2 - BALL_SIZE // 2
        ball_speed_y = -BALL_SPEED_Y

        # säilitame x-suuna või taastame vaikimisi
        if ball_speed_x == 0:
            ball_speed_x = BALL_SPEED_X

    # --- Joonistamine ---
    screen.fill(BG_COLOR)

    if paddle_img:
        screen.blit(paddle_img, paddle)
    else:
        pygame.draw.rect(screen, (139, 69, 19), paddle)

    if ball_img:
        screen.blit(ball_img, ball)
    else:
        pygame.draw.ellipse(screen, (255, 170, 50), ball)

    score_text = font.render(f"Skoor: {score}", True, TEXT_COLOR)
    screen.blit(score_text, (10, 10))

    pygame.display.flip()

pygame.quit()
