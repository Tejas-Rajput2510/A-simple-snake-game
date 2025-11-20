import pygame
import sys
import random

# Initialize Pygame
pygame.init()

# Constants
WIDTH, HEIGHT = 600, 600
CELL_SIZE = 20
GRID_COLOR = (40, 40, 40)
BG_COLOR = (0, 0, 0)
SNAKE_COLOR = (144, 238, 144)
APPLE_COLOR = (255, 0, 0)
TEXT_COLOR = (255, 255, 255)
FPS = 6  # Slowed down for smoother control

# Setup screen
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake game")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 32)

def draw_text_centered(text, y_offset=0):
    surface = font.render(text, True, TEXT_COLOR)
    rect = surface.get_rect(center=(WIDTH // 2, HEIGHT // 2 + y_offset))
    screen.blit(surface, rect)

def draw_score(score):
    score_surface = font.render(f"Score: {score}", True, TEXT_COLOR)
    screen.blit(score_surface, (WIDTH - 150, 10))

def intro_screen():
    while True:
        screen.fill(BG_COLOR)
        draw_text_centered("Press R to restart.", -40)
        draw_text_centered("Press Q to quit.", 0)
        draw_text_centered("Press S to start now.", 40)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                elif event.key in [pygame.K_s, pygame.K_r]:
                    get_ready()
                    return

def get_ready():
    screen.fill(BG_COLOR)
    draw_text_centered("Get ready!")
    pygame.display.flip()
    pygame.time.delay(2000)

def game_over_screen(score):
    while True:
        screen.fill(BG_COLOR)
        draw_text_centered(f"Score: {score}", -80)
        draw_text_centered("Game Over!", -40)
        draw_text_centered("Press R to restart.", 0)
        draw_text_centered("Press Q to quit.", 40)
        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()
                elif event.key == pygame.K_r:
                    get_ready()
                    main_game_loop()
                    return

def draw_grid():
    for x in range(0, WIDTH, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, CELL_SIZE):
        pygame.draw.line(screen, GRID_COLOR, (0, y), (WIDTH, y))

def spawn_apple(snake):
    while True:
        x = random.randint(0, (WIDTH // CELL_SIZE) - 1)
        y = random.randint(0, (HEIGHT // CELL_SIZE) - 1)
        if (x, y) not in snake:
            return (x, y)

def main_game_loop():
    direction = (1, 0)  # Start moving right
    snake = [(5, 5)]
    apple = spawn_apple(snake)
    score = 0
    running = True

    while running:
        screen.fill(BG_COLOR)
        draw_grid()

        # Draw apple
        apple_rect = pygame.Rect(apple[0]*CELL_SIZE, apple[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(screen, APPLE_COLOR, apple_rect)

        # Move snake
        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        snake.insert(0, new_head)

        # Check apple collision
        if new_head == apple:
            apple = spawn_apple(snake)
            score += 1
        else:
            snake.pop()  # Remove tail

        # Check collisions
        if (new_head[0] < 0 or new_head[0] >= WIDTH // CELL_SIZE or
            new_head[1] < 0 or new_head[1] >= HEIGHT // CELL_SIZE or
            new_head in snake[1:]):
            game_over_screen(score)
            return

        # Draw snake
        for segment in snake:
            rect = pygame.Rect(segment[0]*CELL_SIZE, segment[1]*CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(screen, SNAKE_COLOR, rect)

        draw_score(score)
        pygame.display.flip()
        clock.tick(FPS)

        # Handle input
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and direction != (0, 1):
                    direction = (0, -1)
                elif event.key == pygame.K_DOWN and direction != (0, -1):
                    direction = (0, 1)
                elif event.key == pygame.K_LEFT and direction != (1, 0):
                    direction = (-1, 0)
                elif event.key == pygame.K_RIGHT and direction != (-1, 0):
                    direction = (1, 0)

# Run the game
intro_screen()
main_game_loop()
pygame.quit()