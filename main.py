import pygame
import sys
import random
import time

# Initialize Pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Memory & Reflex Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 200, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
HIGHLIGHT = (255, 255, 255)

# Tile setup
tile_size = 250
tiles = {
    "red": pygame.Rect(50, 50, tile_size, tile_size),
    "green": pygame.Rect(300, 50, tile_size, tile_size),
    "blue": pygame.Rect(50, 300, tile_size, tile_size),
    "yellow": pygame.Rect(300, 300, tile_size, tile_size)
}
colors = {"red": RED, "green": GREEN, "blue": BLUE, "yellow": YELLOW}

# Font
font = pygame.font.SysFont(None, 36)

# Game variables
sequence = []
player_sequence = []
level = 1
flash_time = 500  # milliseconds

clock = pygame.time.Clock()
FPS = 60

def draw_tiles(highlight_tile=None):
    for name, rect in tiles.items():
        color = colors[name]
        if name == highlight_tile:
            pygame.draw.rect(screen, HIGHLIGHT, rect)
        else:
            pygame.draw.rect(screen, color, rect)
        pygame.draw.rect(screen, BLACK, rect, 5)  # border

def show_sequence(seq):
    for tile in seq:
        screen.fill(WHITE)
        draw_tiles(tile)
        pygame.display.update()
        pygame.time.delay(flash_time)
        screen.fill(WHITE)
        draw_tiles()
        pygame.display.update()
        pygame.time.delay(200)  # pause between tiles

def draw_text(text, x, y, color=BLACK):
    img = font.render(text, True, color)
    screen.blit(img, (x, y))

def get_tile_clicked(pos):
    for name, rect in tiles.items():
        if rect.collidepoint(pos):
            return name
    return None

# Main Game Loop
running = True
game_over = False

while running:
    screen.fill(WHITE)
    draw_tiles()
    draw_text(f"Level: {level}", 10, 10)
    pygame.display.update()

    pygame.time.delay(1000)

    # Add random tile to sequence
    sequence.append(random.choice(list(tiles.keys())))
    show_sequence(sequence)
    player_sequence = []

    # Player input
    input_index = 0
    while input_index < len(sequence) and not game_over:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                game_over = True
            elif event.type == pygame.MOUSEBUTTONDOWN:
                clicked_tile = get_tile_clicked(event.pos)
                if clicked_tile:
                    # flash clicked tile
                    screen.fill(WHITE)
                    draw_tiles(clicked_tile)
                    pygame.display.update()
                    pygame.time.delay(200)
                    screen.fill(WHITE)
                    draw_tiles()
                    pygame.display.update()
                    if clicked_tile == sequence[input_index]:
                        input_index += 1
                    else:
                        game_over = True
                        break
        clock.tick(FPS)

    if not game_over:
        level += 1
        flash_time = max(100, flash_time - 20)  # faster sequence every level

# Game Over Screen
screen.fill(WHITE)
draw_text("Game Over!", WIDTH//2 - 100, HEIGHT//2 - 50, RED)
draw_text(f"Your Level: {level}", WIDTH//2 - 100, HEIGHT//2, BLACK)
pygame.display.update()
pygame.time.delay(3000)

pygame.quit()
sys.exit()
