import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("🐍 Neon Snake Game")

# Colors
BLACK = (10, 10, 20)
GREEN = (57, 255, 20)
RED = (255, 50, 50)
GOLD = (255, 215, 0)
WHITE = (255, 255, 255)

# Fonts
score_font = pygame.font.SysFont("Arial", 30)
game_over_font = pygame.font.SysFont("Arial", 50)

# Clock
clock = pygame.time.Clock()

# Snake block size
snake_block = 20

# High score
high_score = 0


def draw_text(text, color, x, y, font):
    msg = font.render(text, True, color)
    screen.blit(msg, (x, y))


def game():

    global high_score

    snake_speed = 10

    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    length = 1

    food_x = random.randrange(0, WIDTH - snake_block, snake_block)
    food_y = random.randrange(0, HEIGHT - snake_block, snake_block)

    score = 0

    game_over = False

    while not game_over:

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -snake_block
                    y_change = 0

                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = snake_block
                    y_change = 0

                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -snake_block
                    x_change = 0

                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = snake_block
                    x_change = 0

        # Move snake
        x += x_change
        y += y_change

        # Wall collision
        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            game_over = True

        screen.fill(BLACK)

        # Draw food
        pygame.draw.circle(
            screen,
            RED,
            (food_x + snake_block // 2,
             food_y + snake_block // 2),
            snake_block // 2
        )

        # Snake body
        snake_head = [x, y]
        snake.append(snake_head)

        if len(snake) > length:
            del snake[0]

        # Self collision
        for segment in snake[:-1]:
            if segment == snake_head:
                game_over = True

        # Draw snake
        for segment in snake:
            pygame.draw.rect(
                screen,
                GREEN,
                [segment[0], segment[1],
                 snake_block, snake_block]
            )

        # Food collision
        if x == food_x and y == food_y:

            food_x = random.randrange(
                0,
                WIDTH - snake_block,
                snake_block
            )

            food_y = random.randrange(
                0,
                HEIGHT - snake_block,
                snake_block
            )

            length += 1
            score += 10

            if score > high_score:
                high_score = score

            # Increase speed
            snake_speed = min(25, 10 + score // 20)

        # Score display
        draw_text(
            f"Score: {score}",
            GOLD,
            10,
            10,
            score_font
        )

        draw_text(
            f"High Score: {high_score}",
            GOLD,
            600,
            10,
            score_font
        )

        pygame.display.update()
        clock.tick(snake_speed)

    # Game Over Screen
    while True:

        screen.fill(BLACK)

        draw_text(
            "GAME OVER",
            RED,
            WIDTH // 2 - 150,
            HEIGHT // 2 - 80,
            game_over_font
        )

        draw_text(
            f"Final Score: {score}",
            WHITE,
            WIDTH // 2 - 90,
            HEIGHT // 2,
            score_font
        )

        draw_text(
            "Press R to Restart",
            GREEN,
            WIDTH // 2 - 120,
            HEIGHT // 2 + 60,
            score_font
        )

        draw_text(
            "Press Q to Quit",
            GOLD,
            WIDTH // 2 - 100,
            HEIGHT // 2 + 100,
            score_font
        )

        pygame.display.update()

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                return

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_r:
                    game()
                    return

                if event.key == pygame.K_q:
                    pygame.quit()
                    return


# Start game
game()
pygame.quit()